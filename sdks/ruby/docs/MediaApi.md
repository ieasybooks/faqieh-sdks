# Faqieh::MediaApi

All URIs are relative to *https://faqieh.com/api/v1*

| Method | HTTP request | Description |
| ------ | ------------ | ----------- |
| [**get_medium**](MediaApi.md#get_medium) | **GET** /media/{id} | Get a medium |
| [**list_media**](MediaApi.md#list_media) | **GET** /media | List media |


## get_medium

> <GetMedium200Response> get_medium(id, opts)

Get a medium

### Examples

```ruby
require 'time'
require 'faqieh'

api_instance = Faqieh::MediaApi.new
id = 789 # Integer | 
opts = {
  fields: 'fields_example', # String | Comma-separated attribute whitelist (e.g. `id,url`); id is always included.
  embed: 'embed_example', # String | Comma-separated associations to inline (e.g. `speakers,channels`).
  locale: 'ar' # String | Response locale (ar or en) for localized labels and webpage URLs. Defaults to ar.
}

begin
  # Get a medium
  result = api_instance.get_medium(id, opts)
  p result
rescue Faqieh::ApiError => e
  puts "Error when calling MediaApi->get_medium: #{e}"
end
```

#### Using the get_medium_with_http_info variant

This returns an Array which contains the response data, status code and headers.

> <Array(<GetMedium200Response>, Integer, Hash)> get_medium_with_http_info(id, opts)

```ruby
begin
  # Get a medium
  data, status_code, headers = api_instance.get_medium_with_http_info(id, opts)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => <GetMedium200Response>
rescue Faqieh::ApiError => e
  puts "Error when calling MediaApi->get_medium_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **id** | **Integer** |  |  |
| **fields** | **String** | Comma-separated attribute whitelist (e.g. &#x60;id,url&#x60;); id is always included. | [optional] |
| **embed** | **String** | Comma-separated associations to inline (e.g. &#x60;speakers,channels&#x60;). | [optional] |
| **locale** | **String** | Response locale (ar or en) for localized labels and webpage URLs. Defaults to ar. | [optional] |

### Return type

[**GetMedium200Response**](GetMedium200Response.md)

### Authorization

No authorization required

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json


## list_media

> <ListMedia200Response> list_media(opts)

List media

Browse media by publication date, or search by relevance using q. Optionally filter by speaker, channel, playlist, playlist kind, or playlist category (matching media linked to any playlist with the requested public classification).

### Examples

```ruby
require 'time'
require 'faqieh'

api_instance = Faqieh::MediaApi.new
opts = {
  q: 'q_example', # String | Full-text query (minimum 3 searchable characters, maximum 500 characters including whitespace).
  page: 789, # Integer | Page number. Search-mode requests (with q) are clamped to page 100; current_page in the response reflects the served page.
  per_page: 789, # Integer | 
  fields: 'fields_example', # String | Comma-separated attribute whitelist (e.g. `id,url`); id is always included.
  embed: 'embed_example', # String | Comma-separated associations to inline (e.g. `speakers,channels`).
  locale: 'ar', # String | Response locale (ar or en) for localized labels and webpage URLs. Defaults to ar.
  speaker_id: 789, # Integer | Filter to media linked to this speaker. Takes precedence over channel_id and playlist_id. The selected (highest-priority) filter 404s on an unknown id; ignored lower-priority params are not validated.
  channel_id: 789, # Integer | Filter to media linked to this channel. Takes precedence over playlist_id; ignored when speaker_id is present.
  playlist_id: 789, # Integer | Filter to media linked to this playlist. Ignored when speaker_id or channel_id is present.
  kind: Faqieh::PlaylistKind::COURSE, # PlaylistKind | Filter to media belonging to at least one playlist with this public kind (e.g. `course`). Can be combined with category and an owner filter.
  category: Faqieh::PlaylistCategory::AQEEDAH # PlaylistCategory | Filter to media belonging to at least one playlist with this public subject category (e.g. `fiqh_general`). Can be combined with kind and an owner filter.
}

begin
  # List media
  result = api_instance.list_media(opts)
  p result
rescue Faqieh::ApiError => e
  puts "Error when calling MediaApi->list_media: #{e}"
end
```

#### Using the list_media_with_http_info variant

This returns an Array which contains the response data, status code and headers.

> <Array(<ListMedia200Response>, Integer, Hash)> list_media_with_http_info(opts)

```ruby
begin
  # List media
  data, status_code, headers = api_instance.list_media_with_http_info(opts)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => <ListMedia200Response>
rescue Faqieh::ApiError => e
  puts "Error when calling MediaApi->list_media_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **q** | **String** | Full-text query (minimum 3 searchable characters, maximum 500 characters including whitespace). | [optional] |
| **page** | **Integer** | Page number. Search-mode requests (with q) are clamped to page 100; current_page in the response reflects the served page. | [optional] |
| **per_page** | **Integer** |  | [optional][default to 10] |
| **fields** | **String** | Comma-separated attribute whitelist (e.g. &#x60;id,url&#x60;); id is always included. | [optional] |
| **embed** | **String** | Comma-separated associations to inline (e.g. &#x60;speakers,channels&#x60;). | [optional] |
| **locale** | **String** | Response locale (ar or en) for localized labels and webpage URLs. Defaults to ar. | [optional] |
| **speaker_id** | **Integer** | Filter to media linked to this speaker. Takes precedence over channel_id and playlist_id. The selected (highest-priority) filter 404s on an unknown id; ignored lower-priority params are not validated. | [optional] |
| **channel_id** | **Integer** | Filter to media linked to this channel. Takes precedence over playlist_id; ignored when speaker_id is present. | [optional] |
| **playlist_id** | **Integer** | Filter to media linked to this playlist. Ignored when speaker_id or channel_id is present. | [optional] |
| **kind** | [**PlaylistKind**](.md) | Filter to media belonging to at least one playlist with this public kind (e.g. &#x60;course&#x60;). Can be combined with category and an owner filter. | [optional] |
| **category** | [**PlaylistCategory**](.md) | Filter to media belonging to at least one playlist with this public subject category (e.g. &#x60;fiqh_general&#x60;). Can be combined with kind and an owner filter. | [optional] |

### Return type

[**ListMedia200Response**](ListMedia200Response.md)

### Authorization

No authorization required

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

