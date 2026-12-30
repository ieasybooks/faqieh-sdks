# Faqieh::CatalogApi

All URIs are relative to *https://faqieh.com/api/v1*

| Method | HTTP request | Description |
| ------ | ------------ | ----------- |
| [**list_catalog_changes**](CatalogApi.md#list_catalog_changes) | **GET** /catalog/changes | Synchronize saved media and playlists |


## list_catalog_changes

> <ListCatalogChanges200Response> list_catalog_changes(since, opts)

Synchronize saved media and playlists

Initialize a new library from meta.checkpoint on the first download. Use since=0 for a full snapshot after the catalog has been published. Otherwise send the last completed checkpoint. Repeat the same since value and pass each opaque next_cursor until it is null. Apply changes in order, including same-day edits at an unchanged checkpoint. Save the new checkpoint only after the final page. An expired or unknown checkpoint returns a snapshot. A complete snapshot can replace a higher checkpoint after a server restore. Only an explicit excluded revision denotes an exclusion. A missing ID does not. On 409 discard the cursor and restart from the saved checkpoint.

### Examples

```ruby
require 'time'
require 'faqieh'

api_instance = Faqieh::CatalogApi.new
since = 789 # Integer | 
opts = {
  cursor: 'cursor_example' # String | 
}

begin
  # Synchronize saved media and playlists
  result = api_instance.list_catalog_changes(since, opts)
  p result
rescue Faqieh::ApiError => e
  puts "Error when calling CatalogApi->list_catalog_changes: #{e}"
end
```

#### Using the list_catalog_changes_with_http_info variant

This returns an Array which contains the response data, status code and headers.

> <Array(<ListCatalogChanges200Response>, Integer, Hash)> list_catalog_changes_with_http_info(since, opts)

```ruby
begin
  # Synchronize saved media and playlists
  data, status_code, headers = api_instance.list_catalog_changes_with_http_info(since, opts)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => <ListCatalogChanges200Response>
rescue Faqieh::ApiError => e
  puts "Error when calling CatalogApi->list_catalog_changes_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **since** | **Integer** |  |  |
| **cursor** | **String** |  | [optional] |

### Return type

[**ListCatalogChanges200Response**](ListCatalogChanges200Response.md)

### Authorization

No authorization required

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

