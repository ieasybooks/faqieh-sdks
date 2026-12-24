import importlib.util
from pathlib import Path
import sys
import json
import hashlib
import subprocess
import tempfile
import unittest
from unittest.mock import patch
import urllib.error

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from generate import array_query_params, prepare_spec
from release import select_version
import release

spec = importlib.util.spec_from_file_location("publisher", ROOT / "scripts/publish.py")
publisher = importlib.util.module_from_spec(spec)
spec.loader.exec_module(publisher)


class ReleaseTests(unittest.TestCase):
    def test_first_version(self):
        self.assertEqual(select_version([], None, "new"), "0.0.1")

    def test_retry_keeps_version(self):
        self.assertEqual(select_version(["v0.0.1", "sdks/go/v0.0.99"], "same", "same"), "0.0.1")

    def test_patch_order_is_numeric(self):
        self.assertEqual(select_version(["v0.0.9", "v0.0.10", "irrelevant"], "old", "new"), "0.0.11")

    def test_api_adaptations(self):
        source = (ROOT / "spec/openapi.yml").read_text()
        result = prepare_spec(source)
        self.assertEqual(result["servers"][0]["url"], "https://faqieh.com/api/v1")
        self.assertEqual(result["components"]["schemas"]["Speaker"]["properties"]["id"]["format"], "int64")
        self.assertEqual(result["components"]["schemas"]["TranscriptSegment"]["properties"]["start_time"]["type"], "number")
        responses = result["paths"]["/media/{medium_id}/transcripts/{language}/download.{format}"]["get"]["responses"]
        for media in responses["200"]["content"].values():
            self.assertEqual(media["schema"]["format"], "binary")
        self.assertIn("application/json", responses["202"]["content"])
        playlist = result["components"]["schemas"]["Playlist"]["properties"]
        for field in ("kind", "category"):
            self.assertTrue(playlist[field]["nullable"])
            self.assertNotIn("enum", playlist[field])
        self.assertIn("enum", result["components"]["schemas"]["PlaylistKind"])
        self.assertIn("enum", result["components"]["schemas"]["PlaylistCategory"])
        self.assertNotIn('"additionalProperties": false', json.dumps(result))
        self.assertEqual(
            sorted(array_query_params(result)),
            ["categories[]", "channel_ids[]", "kinds[]", "playlist_ids[]", "speaker_ids[]"],
        )

    def test_existing_versions_are_not_published_again(self):
        for language in ["ruby", "typescript", "rust"]:
            with self.subTest(language=language), patch.object(publisher, "exists", return_value=True), patch.object(publisher.subprocess, "run") as run:
                publisher.publish(language, "0.0.1", Path("does-not-exist"))
                run.assert_not_called()

    def test_registry_outages_are_not_treated_as_missing_versions(self):
        for code in [401, 403, 429, 500]:
            with self.subTest(code=code), patch.object(publisher.urllib.request, "urlopen", side_effect=urllib.error.HTTPError("https://example.com",code,"error",{},None)):
                with self.assertRaises(urllib.error.HTTPError):
                    publisher.exists("https://example.com")

    def test_release_tags_contain_generated_go_module_and_retry_is_idempotent(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory) / "source"
            remote = Path(directory) / "remote.git"
            subprocess.run(["git", "init", "--bare", "-q", str(remote)], check=True)
            subprocess.run(["git", "init", "-q", "-b", "main", str(root)], check=True)
            with patch.object(release, "ROOT", root):
                release.git("config", "user.name", "SDK test")
                release.git("config", "user.email", "sdk-test@example.invalid")
                release.git("remote", "add", "origin", str(remote))
                (root / "README.md").write_text("source")
                release.git("add", "README.md")
                release.git("commit", "-qm", "Source")
                (root / "sdks/go").mkdir(parents=True)
                (root / "sdks/go/go.mod").write_text("module github.com/ieasybooks/faqieh-sdks/sdks/go\n\ngo 1.23\n")
                (root / ".cache").mkdir()
                (root / ".cache/generated-files.json").write_text(json.dumps({"sdks/go/go.mod": hashlib.sha256((root / "sdks/go/go.mod").read_bytes()).hexdigest()}))
                (root / "sdks/go/unwanted-build-file").write_text("must not be released")
                (root / "VERSION").write_text("0.0.1\n")
                (root / ".sdk-release.json").write_text(json.dumps({"version": "0.0.1", "fingerprint": "same", "source": release.git("rev-parse", "HEAD")}))
                actual_run = subprocess.run
                releases = set()

                def run(command, *args, **kwargs):
                    if command[0] != "gh":
                        return actual_run(command, *args, **kwargs)
                    if command[1:3] == ["release", "create"]:
                        releases.add(command[3])
                    return subprocess.CompletedProcess(command, 0 if command[3] in releases else 1)

                with patch.object(release.subprocess, "run", side_effect=run):
                    release.stage()
                    first = release.git("rev-parse", "v0.0.1")
                    release.stage()
                self.assertEqual(first, release.git("rev-parse", "sdks/go/v0.0.1"))
                self.assertEqual(first, release.git("rev-parse", "v0.0.1"))
                self.assertIn("module github.com/ieasybooks/faqieh-sdks/sdks/go", release.git("show", "sdks/go/v0.0.1:sdks/go/go.mod"))
                self.assertEqual(releases, {"v0.0.1"})
                self.assertNotIn("unwanted-build-file", release.git("ls-tree", "--name-only", "-r", "v0.0.1"))

    def test_latest_reference_advances_only_after_publication_and_can_be_retried(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory) / "source"
            remote = Path(directory) / "remote.git"
            subprocess.run(["git", "init", "--bare", "-q", str(remote)], check=True)
            subprocess.run(["git", "init", "-q", "-b", "main", str(root)], check=True)
            with patch.object(release, "ROOT", root):
                release.git("config", "user.name", "SDK test")
                release.git("config", "user.email", "sdk-test@example.invalid")
                release.git("remote", "add", "origin", str(remote))
                release.git("commit", "--allow-empty", "-qm", "Source")
                previous = ""
                for version in ["0.0.1", "0.0.2"]:
                    # Each generated release is based on main, not its predecessor.
                    release.git("checkout", "--detach", "main")
                    (root / "VERSION").write_text(version + "\n")
                    release.git("add", "VERSION")
                    release.git("commit", "-qm", f"Release {version}")
                    release.git("tag", f"v{version}")
                    for info in [None, {"draft": True, "prerelease": False}, {"draft": False, "prerelease": True}]:
                        with patch.object(release, "release_info", return_value=info), self.assertRaises(SystemExit):
                            release.update_latest()
                        self.assertEqual(previous, release.git("ls-remote", "origin", "refs/heads/latest"))
                    with patch.object(release, "release_info", return_value={"draft": False, "prerelease": False}):
                        release.update_latest()
                        release.update_latest()
                    previous = f"{release.git('rev-parse', f'v{version}')}\trefs/heads/latest"
                    self.assertEqual(previous, release.git("ls-remote", "origin", "refs/heads/latest"))


if __name__ == "__main__":
    unittest.main()
