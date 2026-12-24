# Faqieh::Channel

## Properties

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **id** | **Integer** |  |  |
| **name** | **String** |  | [optional] |
| **description** | **String** |  | [optional] |
| **platform** | [**Platform**](Platform.md) |  | [optional] |
| **platform_id** | **String** |  | [optional] |
| **source_available** | **Boolean** |  | [optional] |
| **source_unavailable_at** | **Time** |  | [optional] |
| **media_count** | **Integer** |  | [optional] |
| **hours_count** | **Integer** |  | [optional] |
| **playlists_count** | **Integer** |  | [optional] |
| **speakers_count** | **Integer** |  | [optional] |
| **platform_label** | **String** |  | [optional] |
| **url** | **String** | Localized Faqieh webpage URL for this channel. | [optional] |
| **source_url** | **String** | Original source URL; equals url when platform is faqieh. | [optional] |
| **profile_urls** | **Hash&lt;String, String&gt;** |  | [optional] |
| **cover_url** | **String** |  | [optional] |
| **speakers** | [**Array&lt;Speaker&gt;**](Speaker.md) |  | [optional] |

## Example

```ruby
require 'faqieh'

instance = Faqieh::Channel.new(
  id: null,
  name: null,
  description: null,
  platform: null,
  platform_id: null,
  source_available: null,
  source_unavailable_at: null,
  media_count: null,
  hours_count: null,
  playlists_count: null,
  speakers_count: null,
  platform_label: null,
  url: null,
  source_url: null,
  profile_urls: null,
  cover_url: null,
  speakers: null
)
```

