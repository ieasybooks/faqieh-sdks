# Faqieh::CatalogChanges

## Properties

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **checkpoint** | **Integer** |  |  |
| **mode** | **String** |  |  |
| **next_cursor** | **String** |  |  |
| **changes** | [**Array&lt;CatalogChangesChangesInner&gt;**](CatalogChangesChangesInner.md) |  |  |

## Example

```ruby
require 'faqieh'

instance = Faqieh::CatalogChanges.new(
  checkpoint: null,
  mode: null,
  next_cursor: null,
  changes: null
)
```

