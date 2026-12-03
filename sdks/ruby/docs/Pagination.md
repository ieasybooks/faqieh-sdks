# Faqieh::Pagination

## Properties

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **current_page** | **Integer** |  | [optional] |
| **per_page** | **Integer** |  | [optional] |
| **total_count** | **Integer** |  | [optional] |
| **total_pages** | **Integer** |  | [optional] |
| **next_page** | **Integer** |  | [optional] |
| **prev_page** | **Integer** |  | [optional] |

## Example

```ruby
require 'faqieh'

instance = Faqieh::Pagination.new(
  current_page: null,
  per_page: null,
  total_count: null,
  total_pages: null,
  next_page: null,
  prev_page: null
)
```

