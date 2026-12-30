# Faqieh::Medium

## Properties

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **revision** | **String** | Last published catalog revision, null until publication. | [optional] |
| **playlist_position** | **Integer** |  | [optional] |
| **download** | [**AudioDownload**](AudioDownload.md) |  | [optional] |
| **id** | **Integer** |  |  |
| **title** | **String** |  | [optional] |
| **description** | **String** |  | [optional] |
| **platform** | [**Platform**](Platform.md) |  | [optional] |
| **platform_id** | **String** |  | [optional] |
| **audio_url** | **String** |  | [optional] |
| **audio_version** | **String** | Opaque recording identity on media detail with embed&#x3D;download. Stable across URL changes. | [optional] |
| **duration** | **Integer** |  | [optional] |
| **published_at** | **Time** |  | [optional] |
| **source_available** | **Boolean** |  | [optional] |
| **source_unavailable_at** | **Time** |  | [optional] |
| **speakers_count** | **Integer** |  | [optional] |
| **channels_count** | **Integer** |  | [optional] |
| **playlists_count** | **Integer** | Catalog count including pending exclusions. With embed&#x3D;playlists,download use the playlists array for visible memberships. | [optional] |
| **platform_label** | **String** |  | [optional] |
| **url** | **String** | Localized Faqieh webpage URL for this recording. | [optional] |
| **source_url** | **String** | Original source URL; equals url when platform is faqieh. | [optional] |
| **duration_label** | **String** |  | [optional] |
| **has_audio** | **Boolean** |  | [optional] |
| **has_transcript** | **Boolean** |  | [optional] |
| **thumbnail_urls** | **Hash&lt;String, String&gt;** |  | [optional] |
| **transcripts** | [**Array&lt;TranscriptSummary&gt;**](TranscriptSummary.md) |  | [optional] |
| **speakers** | [**Array&lt;Speaker&gt;**](Speaker.md) |  | [optional] |
| **channels** | [**Array&lt;Channel&gt;**](Channel.md) |  | [optional] |
| **playlists** | [**Array&lt;Playlist&gt;**](Playlist.md) |  | [optional] |

## Example

```ruby
require 'faqieh'

instance = Faqieh::Medium.new(
  revision: null,
  playlist_position: null,
  download: null,
  id: null,
  title: null,
  description: null,
  platform: null,
  platform_id: null,
  audio_url: null,
  audio_version: null,
  duration: null,
  published_at: null,
  source_available: null,
  source_unavailable_at: null,
  speakers_count: null,
  channels_count: null,
  playlists_count: null,
  platform_label: null,
  url: null,
  source_url: null,
  duration_label: null,
  has_audio: null,
  has_transcript: null,
  thumbnail_urls: null,
  transcripts: null,
  speakers: null,
  channels: null,
  playlists: null
)
```

