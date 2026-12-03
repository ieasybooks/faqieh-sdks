# Faqieh::PlaylistsApi

All URIs are relative to *https://faqieh.com/api/v1*

| Method | HTTP request | Description |
| ------ | ------------ | ----------- |
| [**get_playlist**](PlaylistsApi.md#get_playlist) | **GET** /playlists/{id} | Get a playlist |
| [**list_playlists**](PlaylistsApi.md#list_playlists) | **GET** /playlists | List playlists |


## get_playlist

> <GetPlaylist200Response> get_playlist(id, opts)

Get a playlist

### Examples

```ruby
require 'time'
require 'faqieh'

api_instance = Faqieh::PlaylistsApi.new
id = 789 # Integer | 
opts = {
  fields: 'fields_example', # String | Comma-separated attribute whitelist; `id` is always included.
  embed: 'embed_example', # String | Comma-separated associations to inline (e.g. `speakers,channels`).
  locale: 'ar' # String | 
}

begin
  # Get a playlist
  result = api_instance.get_playlist(id, opts)
  p result
rescue Faqieh::ApiError => e
  puts "Error when calling PlaylistsApi->get_playlist: #{e}"
end
```

#### Using the get_playlist_with_http_info variant

This returns an Array which contains the response data, status code and headers.

> <Array(<GetPlaylist200Response>, Integer, Hash)> get_playlist_with_http_info(id, opts)

```ruby
begin
  # Get a playlist
  data, status_code, headers = api_instance.get_playlist_with_http_info(id, opts)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => <GetPlaylist200Response>
rescue Faqieh::ApiError => e
  puts "Error when calling PlaylistsApi->get_playlist_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **id** | **Integer** |  |  |
| **fields** | **String** | Comma-separated attribute whitelist; &#x60;id&#x60; is always included. | [optional] |
| **embed** | **String** | Comma-separated associations to inline (e.g. &#x60;speakers,channels&#x60;). | [optional] |
| **locale** | **String** |  | [optional] |

### Return type

[**GetPlaylist200Response**](GetPlaylist200Response.md)

### Authorization

No authorization required

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json


## list_playlists

> <ListPlaylists200Response> list_playlists(opts)

List playlists

### Examples

```ruby
require 'time'
require 'faqieh'

api_instance = Faqieh::PlaylistsApi.new
opts = {
  q: 'q_example', # String | Full-text query (minimum 3 searchable characters, maximum 500 characters including whitespace).
  page: 789, # Integer | Page number. Search-mode requests (with `q`) are clamped to page 100; `current_page` in the response reflects the served page.
  per_page: 789, # Integer | 
  fields: 'fields_example', # String | Comma-separated attribute whitelist; `id` is always included.
  embed: 'embed_example', # String | Comma-separated associations to inline (e.g. `speakers,channels`).
  locale: 'ar', # String | 
  include_empty: true, # Boolean | Include speakers, channels, and playlists with no linked media. By default only records with media_count greater than zero are listed.
  speaker_id: 789, # Integer | Filter to playlists linked to this speaker. Takes precedence over `channel_id`; an unknown id returns 404.
  channel_id: 789 # Integer | Filter to playlists linked to this channel. Ignored when `speaker_id` is present; an unknown id returns 404.
}

begin
  # List playlists
  result = api_instance.list_playlists(opts)
  p result
rescue Faqieh::ApiError => e
  puts "Error when calling PlaylistsApi->list_playlists: #{e}"
end
```

#### Using the list_playlists_with_http_info variant

This returns an Array which contains the response data, status code and headers.

> <Array(<ListPlaylists200Response>, Integer, Hash)> list_playlists_with_http_info(opts)

```ruby
begin
  # List playlists
  data, status_code, headers = api_instance.list_playlists_with_http_info(opts)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => <ListPlaylists200Response>
rescue Faqieh::ApiError => e
  puts "Error when calling PlaylistsApi->list_playlists_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **q** | **String** | Full-text query (minimum 3 searchable characters, maximum 500 characters including whitespace). | [optional] |
| **page** | **Integer** | Page number. Search-mode requests (with &#x60;q&#x60;) are clamped to page 100; &#x60;current_page&#x60; in the response reflects the served page. | [optional] |
| **per_page** | **Integer** |  | [optional][default to 10] |
| **fields** | **String** | Comma-separated attribute whitelist; &#x60;id&#x60; is always included. | [optional] |
| **embed** | **String** | Comma-separated associations to inline (e.g. &#x60;speakers,channels&#x60;). | [optional] |
| **locale** | **String** |  | [optional] |
| **include_empty** | **Boolean** | Include speakers, channels, and playlists with no linked media. By default only records with media_count greater than zero are listed. | [optional] |
| **speaker_id** | **Integer** | Filter to playlists linked to this speaker. Takes precedence over &#x60;channel_id&#x60;; an unknown id returns 404. | [optional] |
| **channel_id** | **Integer** | Filter to playlists linked to this channel. Ignored when &#x60;speaker_id&#x60; is present; an unknown id returns 404. | [optional] |

### Return type

[**ListPlaylists200Response**](ListPlaylists200Response.md)

### Authorization

No authorization required

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

