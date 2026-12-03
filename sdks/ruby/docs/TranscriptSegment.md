# Faqieh::TranscriptSegment

## Properties

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **id** | **Integer** |  |  |
| **url** | **String** | Localized Faqieh webpage URL with t set to the segment&#39;s start time in seconds. | [optional] |
| **content** | **String** |  | [optional] |
| **highlighted_content** | **String** | Content with &#x60;&lt;mark&gt;&#x60; tags around query matches, as rendered by the web UI. Null when the segment is not part of a search result (for example plain transcript listings). | [optional] |
| **start_time** | **Float** |  | [optional] |
| **end_time** | **Float** |  | [optional] |
| **formatted_timestamp** | **String** |  | [optional] |

## Example

```ruby
require 'faqieh'

instance = Faqieh::TranscriptSegment.new(
  id: null,
  url: null,
  content: null,
  highlighted_content: null,
  start_time: null,
  end_time: null,
  formatted_timestamp: null
)
```

