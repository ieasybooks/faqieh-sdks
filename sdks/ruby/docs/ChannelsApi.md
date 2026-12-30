# Faqieh::ChannelsApi

All URIs are relative to *https://faqieh.com/api/v1*

| Method | HTTP request | Description |
| ------ | ------------ | ----------- |
| [**get_channel**](ChannelsApi.md#get_channel) | **GET** /channels/{id} | Get a channel |
| [**list_channels**](ChannelsApi.md#list_channels) | **GET** /channels | List channels |


## get_channel

> <GetChannel200Response> get_channel(id, opts)

Get a channel

### Examples

```ruby
require 'time'
require 'faqieh'

api_instance = Faqieh::ChannelsApi.new
id = 789 # Integer | 
opts = {
  fields: 'fields_example', # String | Comma-separated attribute whitelist (e.g. `id,url`); id is always included.
  embed: 'embed_example', # String | Comma-separated associations to inline, such as `speakers,channels`. Add `download` on media and playlist details or on position-sorted playlist media pages for download metadata. In this mode, excluded media and playlist details return 404. Image URLs can point to the original file while a resized image is unavailable.
  locale: 'ar' # String | Response locale (ar or en) for localized labels and webpage URLs. Defaults to ar.
}

begin
  # Get a channel
  result = api_instance.get_channel(id, opts)
  p result
rescue Faqieh::ApiError => e
  puts "Error when calling ChannelsApi->get_channel: #{e}"
end
```

#### Using the get_channel_with_http_info variant

This returns an Array which contains the response data, status code and headers.

> <Array(<GetChannel200Response>, Integer, Hash)> get_channel_with_http_info(id, opts)

```ruby
begin
  # Get a channel
  data, status_code, headers = api_instance.get_channel_with_http_info(id, opts)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => <GetChannel200Response>
rescue Faqieh::ApiError => e
  puts "Error when calling ChannelsApi->get_channel_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **id** | **Integer** |  |  |
| **fields** | **String** | Comma-separated attribute whitelist (e.g. &#x60;id,url&#x60;); id is always included. | [optional] |
| **embed** | **String** | Comma-separated associations to inline, such as &#x60;speakers,channels&#x60;. Add &#x60;download&#x60; on media and playlist details or on position-sorted playlist media pages for download metadata. In this mode, excluded media and playlist details return 404. Image URLs can point to the original file while a resized image is unavailable. | [optional] |
| **locale** | **String** | Response locale (ar or en) for localized labels and webpage URLs. Defaults to ar. | [optional] |

### Return type

[**GetChannel200Response**](GetChannel200Response.md)

### Authorization

No authorization required

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json


## list_channels

> <ListChannels200Response> list_channels(opts)

List channels

### Examples

```ruby
require 'time'
require 'faqieh'

api_instance = Faqieh::ChannelsApi.new
opts = {
  q: 'q_example', # String | Full-text query (minimum 3 searchable characters, maximum 500 characters including whitespace).
  page: 789, # Integer | Page number. Search-mode requests (with q) are clamped to page 100; current_page in the response reflects the served page.
  per_page: 789, # Integer | 
  fields: 'fields_example', # String | Comma-separated attribute whitelist (e.g. `id,url`); id is always included.
  embed: 'embed_example', # String | Comma-separated associations to inline, such as `speakers,channels`. Add `download` on media and playlist details or on position-sorted playlist media pages for download metadata. In this mode, excluded media and playlist details return 404. Image URLs can point to the original file while a resized image is unavailable.
  locale: 'ar', # String | Response locale (ar or en) for localized labels and webpage URLs. Defaults to ar.
  include_empty: true # Boolean | Include speakers, channels, and playlists with no linked media. By default only records with media_count greater than zero are listed.
}

begin
  # List channels
  result = api_instance.list_channels(opts)
  p result
rescue Faqieh::ApiError => e
  puts "Error when calling ChannelsApi->list_channels: #{e}"
end
```

#### Using the list_channels_with_http_info variant

This returns an Array which contains the response data, status code and headers.

> <Array(<ListChannels200Response>, Integer, Hash)> list_channels_with_http_info(opts)

```ruby
begin
  # List channels
  data, status_code, headers = api_instance.list_channels_with_http_info(opts)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => <ListChannels200Response>
rescue Faqieh::ApiError => e
  puts "Error when calling ChannelsApi->list_channels_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **q** | **String** | Full-text query (minimum 3 searchable characters, maximum 500 characters including whitespace). | [optional] |
| **page** | **Integer** | Page number. Search-mode requests (with q) are clamped to page 100; current_page in the response reflects the served page. | [optional] |
| **per_page** | **Integer** |  | [optional][default to 10] |
| **fields** | **String** | Comma-separated attribute whitelist (e.g. &#x60;id,url&#x60;); id is always included. | [optional] |
| **embed** | **String** | Comma-separated associations to inline, such as &#x60;speakers,channels&#x60;. Add &#x60;download&#x60; on media and playlist details or on position-sorted playlist media pages for download metadata. In this mode, excluded media and playlist details return 404. Image URLs can point to the original file while a resized image is unavailable. | [optional] |
| **locale** | **String** | Response locale (ar or en) for localized labels and webpage URLs. Defaults to ar. | [optional] |
| **include_empty** | **Boolean** | Include speakers, channels, and playlists with no linked media. By default only records with media_count greater than zero are listed. | [optional] |

### Return type

[**ListChannels200Response**](ListChannels200Response.md)

### Authorization

No authorization required

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

