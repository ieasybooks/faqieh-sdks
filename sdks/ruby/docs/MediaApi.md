# Faqieh::MediaApi

All URIs are relative to *https://faqieh.com/api/v1*

| Method | HTTP request | Description |
| ------ | ------------ | ----------- |
| [**get_medium**](MediaApi.md#get_medium) | **GET** /media/{id} | Get a medium |
| [**list_media**](MediaApi.md#list_media) | **GET** /media | List media |


## get_medium

> <GetMedium200Response> get_medium(id, opts)

Get a medium

Use embed=speakers,channels,download to include hosted audio details, the published revision and only Arabic and English transcripts with text. The response includes a catalog checkpoint.

### Examples

```ruby
require 'time'
require 'faqieh'

api_instance = Faqieh::MediaApi.new
id = 789 # Integer | 
opts = {
  refresh: 1, # Integer | Set to 1 with embed=download for background synchronization to use a separate rate limit.
  fields: 'fields_example', # String | Comma-separated attribute whitelist (e.g. `id,url`); id is always included.
  embed: 'embed_example', # String | Comma-separated associations to inline, such as `speakers,channels`. Add `download` on media and playlist details or on position-sorted playlist media pages for download metadata. In this mode, excluded media and playlist details return 404. Image URLs can point to the original file while a resized image is unavailable.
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
| **refresh** | **Integer** | Set to 1 with embed&#x3D;download for background synchronization to use a separate rate limit. | [optional] |
| **fields** | **String** | Comma-separated attribute whitelist (e.g. &#x60;id,url&#x60;); id is always included. | [optional] |
| **embed** | **String** | Comma-separated associations to inline, such as &#x60;speakers,channels&#x60;. Add &#x60;download&#x60; on media and playlist details or on position-sorted playlist media pages for download metadata. In this mode, excluded media and playlist details return 404. Image URLs can point to the original file while a resized image is unavailable. | [optional] |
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

Browse media by publication date, or search by relevance using q. Optionally filter by speaker, channel, playlist, playlist kind, or playlist category (matching media linked to any playlist with the requested public classification). For downloads use playlist_id, sort=position and embed=download without q, speaker_id, channel_id, kind or category. Request only title,playlist_position,revision,download in fields for a lightweight preview. Excluded media are omitted before paging. Media without hosted audio remain in the list. Check that meta.playlist_version stays identical across all pages before replacing a saved playlist.

### Examples

```ruby
require 'time'
require 'faqieh'

api_instance = Faqieh::MediaApi.new
opts = {
  refresh: 1, # Integer | Set to 1 with embed=download for background synchronization to use a separate rate limit.
  sort: 'position', # String | With embed=download, order by playlist position, nulls last, then media ID.
  q: 'q_example', # String | Full-text query (minimum 3 searchable characters, maximum 500 characters including whitespace).
  page: 789, # Integer | Page number. Search-mode requests (with q) are clamped to page 100; current_page in the response reflects the served page.
  per_page: 789, # Integer | 
  fields: 'fields_example', # String | Comma-separated attribute whitelist (e.g. `id,url`); id is always included.
  embed: 'embed_example', # String | Comma-separated associations to inline, such as `speakers,channels`. Add `download` on media and playlist details or on position-sorted playlist media pages for download metadata. In this mode, excluded media and playlist details return 404. Image URLs can point to the original file while a resized image is unavailable.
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
| **refresh** | **Integer** | Set to 1 with embed&#x3D;download for background synchronization to use a separate rate limit. | [optional] |
| **sort** | **String** | With embed&#x3D;download, order by playlist position, nulls last, then media ID. | [optional] |
| **q** | **String** | Full-text query (minimum 3 searchable characters, maximum 500 characters including whitespace). | [optional] |
| **page** | **Integer** | Page number. Search-mode requests (with q) are clamped to page 100; current_page in the response reflects the served page. | [optional] |
| **per_page** | **Integer** |  | [optional][default to 10] |
| **fields** | **String** | Comma-separated attribute whitelist (e.g. &#x60;id,url&#x60;); id is always included. | [optional] |
| **embed** | **String** | Comma-separated associations to inline, such as &#x60;speakers,channels&#x60;. Add &#x60;download&#x60; on media and playlist details or on position-sorted playlist media pages for download metadata. In this mode, excluded media and playlist details return 404. Image URLs can point to the original file while a resized image is unavailable. | [optional] |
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

