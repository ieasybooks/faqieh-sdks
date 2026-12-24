# Faqieh::TranscriptSearchResult

## Properties

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **id** | **Integer** |  |  |
| **url** | **String** | Localized Faqieh webpage URL with t set to the segment&#39;s start time in seconds. |  |
| **content** | **String** |  | [optional] |
| **highlighted_content** | **String** | Content with &#x60;&lt;mark&gt;&#x60; tags around query matches, as rendered by the web UI. Null when the segment is not part of a search result (for example plain transcript listings). | [optional] |
| **start_time** | **Float** |  | [optional] |
| **end_time** | **Float** |  | [optional] |
| **formatted_timestamp** | **String** |  | [optional] |
| **transcript_id** | **Integer** |  |  |
| **language** | **String** |  |  |
| **medium_id** | **Integer** |  |  |
| **medium_title** | **String** |  |  |
| **medium_url** | **String** |  |  |
| **transcript_url** | **String** |  |  |

## Example

```ruby
require 'faqieh'

instance = Faqieh::TranscriptSearchResult.new(
  id: null,
  url: null,
  content: null,
  highlighted_content: null,
  start_time: null,
  end_time: null,
  formatted_timestamp: null,
  transcript_id: null,
  language: null,
  medium_id: null,
  medium_title: null,
  medium_url: null,
  transcript_url: null
)
```

