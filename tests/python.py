import os
from datetime import date
import faqieh
from faqieh.exceptions import ApiException

BIG = 9007199254740993
client = faqieh.ApiClient(faqieh.Configuration(host=os.environ["FAQIEH_TEST_URL"]))
speakers = faqieh.SpeakersApi(client)
first = speakers.list_speakers()
assert first.data[0].id == BIG
assert first.data[0].name == "العلم" and first.data[0].bio is None
second = speakers.list_speakers(page=first.pagination.next_page)
assert second.data[0].id == BIG + 1 and second.pagination.next_page is None
assert speakers.get_speaker(BIG).data.id == BIG
for api, collection, single in [(faqieh.ChannelsApi(client), "list_channels", "get_channel"), (faqieh.PlaylistsApi(client), "list_playlists", "get_playlist"), (faqieh.MediaApi(client), "list_media", "get_medium")]:
    assert getattr(api, collection)().data[0].id == BIG
    assert getattr(api, single)(BIG).data.id == BIG
for status in [404, 429]:
    try:
        speakers.get_speaker(status)
        raise AssertionError("HTTP error ignored")
    except ApiException as error:
        assert error.status == status
faqieh.SearchApi(client).search("العلم", speaker_ids=[42, 43], published_from=date(2026, 1, 2))
transcripts = faqieh.TranscriptsApi(client)
assert transcripts.list_transcripts(42).data[0].language == "ar"
first = transcripts.get_transcript(42, "ar")
assert first.data.segments[0].id == BIG and first.data.segments[0].start_time == 1.5
second = transcripts.get_transcript(42, "ar", page=first.pagination.next_page)
assert second.data.segments[0].id == BIG + 1 and second.pagination.next_page is None
for kind in ["txt", "srt", "pdf"]:
    response = transcripts.download_transcript_with_http_info(42, "ar", kind)
    assert response.status_code == 200
    assert response.data == (b"%PDF-1.7\n\x80\xff\x00\n%%EOF\n" if kind == "pdf" else "العلم\n".encode())
pending = transcripts.download_transcript_with_http_info(202, "ar", "pdf")
assert pending.status_code == 202 and pending.data.status == "preparing"
