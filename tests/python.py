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
channels = faqieh.ChannelsApi(client)
assert channels.list_channels().data[0].id == BIG
assert channels.get_channel(BIG).data.id == BIG
playlists = faqieh.PlaylistsApi(client)
unfiltered = playlists.list_playlists()
assert unfiltered.data[0].id == BIG and unfiltered.data[0].kind is None and unfiltered.data[0].category is None
assert unfiltered.data[1].kind == "future_kind" and unfiltered.data[1].category == "future_category"
assert playlists.get_playlist(BIG).data.kind is None
filtered_playlists = playlists.list_playlists(kind=faqieh.PlaylistKind.COURSE, category=faqieh.PlaylistCategory.FIQH_GENERAL, locale="en")
assert filtered_playlists.data[0].kind == "course" and filtered_playlists.data[0].kind_label == "Courses & explanations"
assert filtered_playlists.data[0].category == "fiqh_general" and filtered_playlists.data[0].category_label == "General & Comparative Fiqh"
media = faqieh.MediaApi(client)
assert media.list_media().data[0].id == BIG
assert media.list_media(kind=faqieh.PlaylistKind.COURSE, category=faqieh.PlaylistCategory.FIQH_GENERAL).data[0].id == BIG
assert media.get_medium(BIG).data.id == BIG
for status in [404, 429]:
    try:
        speakers.get_speaker(status)
        raise AssertionError("HTTP error ignored")
    except ApiException as error:
        assert error.status == status
search = faqieh.SearchApi(client).search(
    "العلم",
    speaker_ids=[42, 43],
    kinds=[faqieh.PlaylistKind.COURSE, faqieh.PlaylistKind.QA],
    categories=[faqieh.PlaylistCategory.FIQH_GENERAL, faqieh.PlaylistCategory.AQEEDAH],
    published_from=date(2026, 1, 2),
    facets=True,
    locale="en",
)
facets = search.data["playlists"].facets
assert facets.kinds[0].value == "course" and facets.kinds[0].label == "Courses & explanations" and facets.kinds[0].count == 4
assert facets.categories[0].value == "fiqh_general" and facets.categories[0].label == "General & Comparative Fiqh" and facets.categories[0].count == 2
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
