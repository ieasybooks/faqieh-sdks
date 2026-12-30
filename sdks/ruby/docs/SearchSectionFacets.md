# Faqieh::SearchSectionFacets

## Properties

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **speakers** | [**Array&lt;FacetOption&gt;**](FacetOption.md) |  |  |
| **playlists** | [**Array&lt;FacetOption&gt;**](FacetOption.md) |  | [optional] |
| **channels** | [**Array&lt;FacetOption&gt;**](FacetOption.md) |  |  |
| **kinds** | [**Array&lt;EnumFacetOption&gt;**](EnumFacetOption.md) |  |  |
| **categories** | [**Array&lt;EnumFacetOption&gt;**](EnumFacetOption.md) |  |  |

## Example

```ruby
require 'faqieh'

instance = Faqieh::SearchSectionFacets.new(
  speakers: null,
  playlists: null,
  channels: null,
  kinds: null,
  categories: null
)
```

