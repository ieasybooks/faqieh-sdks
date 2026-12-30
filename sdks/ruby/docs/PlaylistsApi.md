# Faqieh::PlaylistsApi

All URIs are relative to *https://faqieh.com/api/v1*

| Method | HTTP request | Description |
| ------ | ------------ | ----------- |
| [**get_playlist**](PlaylistsApi.md#get_playlist) | **GET** /playlists/{id} | Get a playlist |
| [**list_playlists**](PlaylistsApi.md#list_playlists) | **GET** /playlists | List playlists |


## get_playlist

> <GetPlaylist200Response> get_playlist(id, opts)

Get a playlist

Use embed=download for the published revision and a catalog checkpoint.

### Examples

```ruby
require 'time'
require 'faqieh'

api_instance = Faqieh::PlaylistsApi.new
id = 789 # Integer | 
opts = {
  refresh: 1, # Integer | Set to 1 with embed=download for background synchronization to use a separate rate limit.
  fields: 'fields_example', # String | Comma-separated attribute whitelist (e.g. `id,url`); id is always included.
  embed: 'embed_example', # String | Comma-separated associations to inline, such as `speakers,channels`. Add `download` on media and playlist details or on position-sorted playlist media pages for download metadata. In this mode, excluded media and playlist details return 404. Image URLs can point to the original file while a resized image is unavailable.
  locale: 'ar' # String | Response locale (ar or en) for localized labels and webpage URLs. Defaults to ar.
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
| **refresh** | **Integer** | Set to 1 with embed&#x3D;download for background synchronization to use a separate rate limit. | [optional] |
| **fields** | **String** | Comma-separated attribute whitelist (e.g. &#x60;id,url&#x60;); id is always included. | [optional] |
| **embed** | **String** | Comma-separated associations to inline, such as &#x60;speakers,channels&#x60;. Add &#x60;download&#x60; on media and playlist details or on position-sorted playlist media pages for download metadata. In this mode, excluded media and playlist details return 404. Image URLs can point to the original file while a resized image is unavailable. | [optional] |
| **locale** | **String** | Response locale (ar or en) for localized labels and webpage URLs. Defaults to ar. | [optional] |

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
  page: 789, # Integer | Page number. Search-mode requests (with q) are clamped to page 100; current_page in the response reflects the served page.
  per_page: 789, # Integer | 
  fields: 'fields_example', # String | Comma-separated attribute whitelist (e.g. `id,url`); id is always included.
  embed: 'embed_example', # String | Comma-separated associations to inline, such as `speakers,channels`. Add `download` on media and playlist details or on position-sorted playlist media pages for download metadata. In this mode, excluded media and playlist details return 404. Image URLs can point to the original file while a resized image is unavailable.
  locale: 'ar', # String | Response locale (ar or en) for localized labels and webpage URLs. Defaults to ar.
  include_empty: true, # Boolean | Include speakers, channels, and playlists with no linked media. By default only records with media_count greater than zero are listed.
  speaker_id: 789, # Integer | Filter to playlists linked to this speaker. Takes precedence over channel_id; an unknown id returns 404.
  channel_id: 789, # Integer | Filter to playlists linked to this channel. Ignored when speaker_id is present; an unknown id returns 404.
  kind: Faqieh::PlaylistKind::COURSE, # PlaylistKind | Filter to playlists with this public kind (e.g. `course`). Unsupported values return 400.
  category: Faqieh::PlaylistCategory::AQEEDAH # PlaylistCategory | Filter to playlists in this public subject category (e.g. `fiqh_general`). Unsupported values return 400.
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
| **page** | **Integer** | Page number. Search-mode requests (with q) are clamped to page 100; current_page in the response reflects the served page. | [optional] |
| **per_page** | **Integer** |  | [optional][default to 10] |
| **fields** | **String** | Comma-separated attribute whitelist (e.g. &#x60;id,url&#x60;); id is always included. | [optional] |
| **embed** | **String** | Comma-separated associations to inline, such as &#x60;speakers,channels&#x60;. Add &#x60;download&#x60; on media and playlist details or on position-sorted playlist media pages for download metadata. In this mode, excluded media and playlist details return 404. Image URLs can point to the original file while a resized image is unavailable. | [optional] |
| **locale** | **String** | Response locale (ar or en) for localized labels and webpage URLs. Defaults to ar. | [optional] |
| **include_empty** | **Boolean** | Include speakers, channels, and playlists with no linked media. By default only records with media_count greater than zero are listed. | [optional] |
| **speaker_id** | **Integer** | Filter to playlists linked to this speaker. Takes precedence over channel_id; an unknown id returns 404. | [optional] |
| **channel_id** | **Integer** | Filter to playlists linked to this channel. Ignored when speaker_id is present; an unknown id returns 404. | [optional] |
| **kind** | [**PlaylistKind**](.md) | Filter to playlists with this public kind (e.g. &#x60;course&#x60;). Unsupported values return 400. | [optional] |
| **category** | [**PlaylistCategory**](.md) | Filter to playlists in this public subject category (e.g. &#x60;fiqh_general&#x60;). Unsupported values return 400. | [optional] |

### Return type

[**ListPlaylists200Response**](ListPlaylists200Response.md)

### Authorization

No authorization required

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

