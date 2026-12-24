# Faqieh::TranscriptSummary

## Properties

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **language** | **String** |  |  |
| **url** | **String** | Localized Faqieh webpage URL for the recording containing this transcript. |  |
| **segments_count** | **Integer** |  | [optional] |
| **download_urls** | [**DownloadUrls**](DownloadUrls.md) |  |  |

## Example

```ruby
require 'faqieh'

instance = Faqieh::TranscriptSummary.new(
  language: null,
  url: null,
  segments_count: null,
  download_urls: null
)
```

