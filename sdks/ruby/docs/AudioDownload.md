# Faqieh::AudioDownload

## Properties

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **bytes** | **Integer** |  |  |
| **checksum** | **String** | Active Storage Base64-encoded MD5 when available. |  |
| **content_type** | **String** | Audio MIME type, possibly with parameters. |  |

## Example

```ruby
require 'faqieh'

instance = Faqieh::AudioDownload.new(
  bytes: null,
  checksum: null,
  content_type: null
)
```

