# Faqieh::DownloadMeta

## Properties

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **checkpoint** | **Integer** | Initialize an empty library from the first response. Advance an existing checkpoint only through catalog changes. |  |
| **playlist_version** | **String** | Live version of ordered membership, positions and hosted audio on playlist media pages. | [optional] |

## Example

```ruby
require 'faqieh'

instance = Faqieh::DownloadMeta.new(
  checkpoint: null,
  playlist_version: null
)
```

