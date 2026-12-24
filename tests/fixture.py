"""Shared contract fixture: all public routes, exact IDs, errors, cursors and files."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
from threading import Thread
from urllib.parse import urlsplit, parse_qs

BIG = 9007199254740993
PDF = b"%PDF-1.7\n\x80\xff\x00\n%%EOF\n"
TEXT = "العلم\n".encode()
SUMMARY = {"language": "ar", "url": "https://faqieh.com/ar/media/42", "segments_count": 2,
           "download_urls": {kind: f"https://faqieh.com/api/v1/media/42/transcripts/ar/download.{kind}" for kind in ["txt", "srt", "pdf"]}}
CLASSIFIED_PLAYLIST = {
    "id": BIG,
    "kind": "course",
    "kind_label": "Courses & explanations",
    "category": "fiqh_general",
    "category_label": "General & Comparative Fiqh",
}
UNCLASSIFIED_PLAYLIST = {
    "id": BIG,
    "kind": None,
    "kind_label": None,
    "category": None,
    "category_label": None,
}
FUTURE_PLAYLIST = {
    "id": BIG + 2,
    "kind": "future_kind",
    "kind_label": "Future kind",
    "category": "future_category",
    "category_label": "Future category",
}
SEARCH_FACETS = {
    "speakers": [{"id": 42, "name": "العلم", "count": 5, "future_extra": True}],
    "channels": [{"id": 7, "name": "قناة", "count": 3}],
    "kinds": [{"value": "course", "label": "Courses & explanations", "count": 4}],
    "categories": [{"value": "fiqh_general", "label": "General & Comparative Fiqh", "count": 2}],
    "future_facet": [],
}


class Fixture:
    def __enter__(self):
        self.seen = set()
        self.errors = []
        fixture = self

        class Handler(BaseHTTPRequestHandler):
            def log_message(self, *_):
                pass

            def do_GET(self):
                try:
                    status, data, content_type, key = fixture.respond(self.path)
                    fixture.seen.add(key)
                except AssertionError as error:
                    fixture.errors.append(str(error))
                    status, data, content_type = 400, {"error": str(error)}, "application/json"
                body = data if isinstance(data, bytes) else json.dumps(data, ensure_ascii=False).encode()
                self.send_response(status)
                self.send_header("Content-Type", content_type)
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)

        self.server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        self.thread = Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()
        self.url = f"http://127.0.0.1:{self.server.server_port}/api/v1"
        return self

    def __exit__(self, *_):
        self.server.shutdown()
        self.server.server_close()
        self.thread.join()
        if self.errors:
            print("Fixture request errors:", self.errors, flush=True)

    def verify(self):
        required = {"/" + name for name in ["speakers", "channels", "playlists", "media"]}
        required |= {path + "/id" for path in required.copy()}
        required |= {"/playlists:filtered", "/media:filtered", "transcripts", "transcript:1", "transcript:100", "search", "page:2", "404", "429", "download:pdf", "download:txt", "download:srt", "pending"}
        assert not self.errors, self.errors
        assert not (required - self.seen), f"Untested contract cases: {required - self.seen}"

    def respond(self, url):
        parts = urlsplit(url)
        assert parts.path.startswith("/api/v1/"), f"Incorrect API base path: {url}"
        path = parts.path[len("/api/v1"):]
        query = parse_qs(parts.query)
        json_type = "application/json"
        for status in [404, 429]:
            if path == f"/speakers/{status}":
                return status, {"error": {"status": status, "code": "error", "message": "Test error", "documentation_url": "https://faqieh.com/api-docs"}}, json_type, str(status)
        if path == "/search":
            assert query.get("q") == ["العلم"], f"Arabic query lost: {url}"
            assert query.get("speaker_ids[]") == ["42", "43"], f"Array query lost: {url}"
            assert query.get("kinds[]") == ["course", "qa"], f"Kinds array query lost: {url}"
            assert query.get("categories[]") == ["fiqh_general", "aqeedah"], f"Categories array query lost: {url}"
            assert query.get("published_from") == ["2026-01-02"], f"Date query lost: {url}"
            assert query.get("facets") == ["true"], f"Facets query lost: {url}"
            assert query.get("locale") == ["en"], f"Locale query lost: {url}"
            return 200, {
                "query": "العلم",
                "data": {
                    "speakers": {"results": [{"id": BIG}], "next_page": None},
                    "playlists": {"results": [CLASSIFIED_PLAYLIST], "next_page": None, "facets": SEARCH_FACETS},
                },
            }, json_type, "search"
        if "/download." in path:
            kind = path.rsplit(".", 1)[1]
            if "/202/" in path:
                return 202, {"status": "preparing"}, json_type, "pending"
            return 200, PDF if kind == "pdf" else TEXT, "application/pdf" if kind == "pdf" else "text/plain; charset=utf-8", "download:" + kind
        if path.endswith("/transcripts"):
            return 200, {"data": [SUMMARY]}, json_type, "transcripts"
        if path.endswith("/transcripts/ar"):
            page = query.get("page", ["1"])[0]
            assert page in ["1", "100"], f"Incorrect transcript cursor: {url}"
            data = dict(SUMMARY, medium_id=42, segments=[{"id": BIG if page == "1" else BIG + 1, "content": "العلم", "start_time": 1.5}])
            return 200, {"data": data, "pagination": {"next_page": 100 if page == "1" else None}}, json_type, "transcript:" + page
        for resource in ["speakers", "channels", "playlists", "media"]:
            if resource == "speakers":
                record = {"id": BIG, "name": "العلم", "bio": None}
            elif resource == "playlists":
                record = dict(UNCLASSIFIED_PLAYLIST)
            else:
                record = {"id": BIG}
            if path == "/" + resource:
                page = query.get("page", ["1"])[0]
                if resource in ("playlists", "media") and ("kind" in query or "category" in query):
                    assert query.get("kind") == ["course"], f"Kind query lost: {url}"
                    assert query.get("category") == ["fiqh_general"], f"Category query lost: {url}"
                    if resource == "playlists":
                        assert query.get("locale") == ["en"], f"Locale query lost: {url}"
                    items = [dict(CLASSIFIED_PLAYLIST)] if resource == "playlists" else [{"id": BIG}]
                    pagination = {"current_page": 1, "per_page": 1, "total_count": 1, "total_pages": 1, "next_page": None, "prev_page": None}
                    return 200, {"data": items, "pagination": pagination}, json_type, f"/{resource}:filtered"
                record["id"] = BIG if page == "1" else BIG + 1
                items = [record, dict(FUTURE_PLAYLIST)] if resource == "playlists" and page == "1" else [record]
                pagination = {"current_page": int(page), "per_page": len(items), "total_count": 2, "total_pages": 2, "next_page": 2 if page == "1" else None, "prev_page": None}
                return 200, {"data": items, "pagination": pagination}, json_type, "page:2" if page == "2" else path
            if path.startswith("/" + resource + "/"):
                assert path.rsplit("/", 1)[1] == str(BIG), f"ID rounded in path: {url}"
                return 200, {"data": record}, json_type, "/" + resource + "/id"
        raise AssertionError("Unexpected request: " + url)
