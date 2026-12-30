# Faqieh::Playlist

## Properties

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **revision** | **String** | Last published catalog revision, null until publication. | [optional] |
| **id** | **Integer** |  |  |
| **title** | **String** |  | [optional] |
| **description** | **String** |  | [optional] |
| **platform** | [**Platform**](Platform.md) |  | [optional] |
| **platform_id** | **String** |  | [optional] |
| **dominant_color** | **String** |  | [optional] |
| **published_at** | **Time** |  | [optional] |
| **source_available** | **Boolean** |  | [optional] |
| **source_unavailable_at** | **Time** |  | [optional] |
| **media_count** | **Integer** | Catalog count including pending exclusions. Use pagination.total_count on download pages for visible membership. | [optional] |
| **hours_count** | **Integer** |  | [optional] |
| **channels_count** | **Integer** |  | [optional] |
| **speakers_count** | **Integer** |  | [optional] |
| **platform_label** | **String** |  | [optional] |
| **kind** | **String** | Public playlist format kind, or null when unclassified or not publicly categorized. | [optional] |
| **kind_label** | **String** | Localized display label for kind, or null when kind is null. | [optional] |
| **category** | **String** | Public subject category, or null when unclassified or not publicly categorized. | [optional] |
| **category_label** | **String** | Localized display label for category, or null when category is null. | [optional] |
| **url** | **String** | Localized Faqieh webpage URL for this playlist. | [optional] |
| **source_url** | **String** | Original source URL; equals url when platform is faqieh. | [optional] |
| **thumbnail_urls** | **Hash&lt;String, String&gt;** |  | [optional] |
| **speakers** | [**Array&lt;Speaker&gt;**](Speaker.md) |  | [optional] |
| **channels** | [**Array&lt;Channel&gt;**](Channel.md) |  | [optional] |

## Example

```ruby
require 'faqieh'

instance = Faqieh::Playlist.new(
  revision: null,
  id: null,
  title: null,
  description: null,
  platform: null,
  platform_id: null,
  dominant_color: null,
  published_at: null,
  source_available: null,
  source_unavailable_at: null,
  media_count: null,
  hours_count: null,
  channels_count: null,
  speakers_count: null,
  platform_label: null,
  kind: null,
  kind_label: null,
  category: null,
  category_label: null,
  url: null,
  source_url: null,
  thumbnail_urls: null,
  speakers: null,
  channels: null
)
```

