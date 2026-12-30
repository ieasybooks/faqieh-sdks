# Faqieh::Speaker

## Properties

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **id** | **Integer** |  |  |
| **name** | **String** |  | [optional] |
| **bio** | **String** |  | [optional] |
| **url** | **String** | Localized Faqieh webpage URL for this speaker. | [optional] |
| **countries** | [**Array&lt;SpeakerCountriesInner&gt;**](SpeakerCountriesInner.md) | Country codes and localized names, ordered by ISO code. Names follow the response locale. An empty array means unassigned. | [optional] |
| **channels_count** | **Integer** |  | [optional] |
| **media_count** | **Integer** |  | [optional] |
| **playlists_count** | **Integer** |  | [optional] |
| **hours_count** | **Integer** |  | [optional] |
| **social_links** | **Hash&lt;String, String&gt;** |  | [optional] |
| **image_urls** | **Hash&lt;String, String&gt;** |  | [optional] |
| **channels** | [**Array&lt;Channel&gt;**](Channel.md) |  | [optional] |

## Example

```ruby
require 'faqieh'

instance = Faqieh::Speaker.new(
  id: null,
  name: null,
  bio: null,
  url: null,
  countries: null,
  channels_count: null,
  media_count: null,
  playlists_count: null,
  hours_count: null,
  social_links: null,
  image_urls: null,
  channels: null
)
```

