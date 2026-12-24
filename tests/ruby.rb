require 'faqieh'

BIG = 9_007_199_254_740_993
def check(value)
  raise 'Contract assertion failed' unless value
end
config = Faqieh::Configuration.new
config.scheme = 'http'
config.host = URI(ENV.fetch('FAQIEH_TEST_URL')).host + ':' + URI(ENV.fetch('FAQIEH_TEST_URL')).port.to_s
config.base_path = '/api/v1'
client = Faqieh::ApiClient.new(config)
speakers = Faqieh::SpeakersApi.new(client)
first = speakers.list_speakers
check first.data[0].id == BIG && first.data[0].name == 'العلم' && first.data[0].bio.nil?
second = speakers.list_speakers(page: first.pagination.next_page)
check second.data[0].id == BIG + 1 && second.pagination.next_page.nil?
check speakers.get_speaker(BIG).data.id == BIG
channels = Faqieh::ChannelsApi.new(client)
check channels.list_channels.data[0].id == BIG
check channels.get_channel(BIG).data.id == BIG
playlists = Faqieh::PlaylistsApi.new(client)
unfiltered = playlists.list_playlists
check unfiltered.data[0].id == BIG && unfiltered.data[0].kind.nil? && unfiltered.data[0].category.nil?
check unfiltered.data[1].kind == 'future_kind' && unfiltered.data[1].category == 'future_category'
check playlists.get_playlist(BIG).data.kind.nil?
filtered_playlists = playlists.list_playlists(kind: Faqieh::PlaylistKind::COURSE, category: Faqieh::PlaylistCategory::FIQH_GENERAL, locale: 'en')
check filtered_playlists.data[0].kind == 'course' && filtered_playlists.data[0].kind_label == 'Courses & explanations'
check filtered_playlists.data[0].category == 'fiqh_general' && filtered_playlists.data[0].category_label == 'General & Comparative Fiqh'
media = Faqieh::MediaApi.new(client)
check media.list_media.data[0].id == BIG
check media.list_media(kind: Faqieh::PlaylistKind::COURSE, category: Faqieh::PlaylistCategory::FIQH_GENERAL).data[0].id == BIG
check media.get_medium(BIG).data.id == BIG
[404, 429].each do |status|
  begin
    speakers.get_speaker(status)
    raise 'HTTP error ignored'
  rescue Faqieh::ApiError => error
    check error.code == status
  end
end
search = Faqieh::SearchApi.new(client).search(
  'العلم',
  speaker_ids: [42, 43],
  kinds: [Faqieh::PlaylistKind::COURSE, Faqieh::PlaylistKind::QA],
  categories: [Faqieh::PlaylistCategory::FIQH_GENERAL, Faqieh::PlaylistCategory::AQEEDAH],
  published_from: Date.new(2026, 1, 2),
  facets: true,
  locale: 'en'
)
facets = search.data['playlists'].facets
check facets.kinds[0].value == 'course' && facets.kinds[0].label == 'Courses & explanations' && facets.kinds[0].count == 4
check facets.categories[0].value == 'fiqh_general' && facets.categories[0].label == 'General & Comparative Fiqh' && facets.categories[0].count == 2
transcripts = Faqieh::TranscriptsApi.new(client)
check transcripts.list_transcripts(42).data[0].language == 'ar'
first = transcripts.get_transcript(42, 'ar')
check first.data.segments[0].id == BIG && first.data.segments[0].start_time == 1.5
second = transcripts.get_transcript(42, 'ar', page: first.pagination.next_page)
check second.data.segments[0].id == BIG + 1 && second.pagination.next_page.nil?
%w[txt srt pdf].each do |kind|
  file, status, = transcripts.download_transcript_with_http_info(42, 'ar', kind)
  check status == 200
  check File.binread(file.path) == (kind == 'pdf' ? "%PDF-1.7\n\x80\xff\x00\n%%EOF\n".b : "العلم\n".b)
  file.close
  File.unlink(file.path)
end
file, status, = transcripts.download_transcript_with_http_info(202, 'ar', 'pdf')
check status == 202
check JSON.parse(File.read(file.path)).fetch('status') == 'preparing'
file.close
File.unlink(file.path)
