# Faqieh::TranscriptDetail

## Properties

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **language** | **String** |  |  |
| **medium_id** | **Integer** |  |  |
| **url** | **String** | Localized Faqieh webpage URL for the recording containing this transcript. |  |
| **segments_count** | **Integer** |  |  |
| **download_urls** | [**DownloadUrls**](DownloadUrls.md) |  |  |
| **segments** | [**Array&lt;TranscriptSegment&gt;**](TranscriptSegment.md) |  |  |

## Example

```ruby
require 'faqieh'

instance = Faqieh::TranscriptDetail.new(
  language: null,
  medium_id: null,
  url: null,
  segments_count: null,
  download_urls: null,
  segments: null
)
```

