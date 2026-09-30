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
[[Faqieh::ChannelsApi, :list_channels, :get_channel], [Faqieh::PlaylistsApi, :list_playlists, :get_playlist], [Faqieh::MediaApi, :list_media, :get_medium]].each do |klass, collection, single|
  api = klass.new(client)
  check api.public_send(collection).data[0].id == BIG
  check api.public_send(single, BIG).data.id == BIG
end
[404, 429].each do |status|
  begin
    speakers.get_speaker(status)
    raise 'HTTP error ignored'
  rescue Faqieh::ApiError => error
    check error.code == status
  end
end
Faqieh::SearchApi.new(client).search('العلم', speaker_ids: [42, 43], published_from: Date.new(2026, 1, 2))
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
