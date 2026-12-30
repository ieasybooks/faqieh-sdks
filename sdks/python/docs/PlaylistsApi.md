# faqieh.PlaylistsApi

All URIs are relative to *https://faqieh.com/api/v1*

Method | HTTP request | Description
------------- | ------------- | -------------
[**get_playlist**](PlaylistsApi.md#get_playlist) | **GET** /playlists/{id} | Get a playlist
[**list_playlists**](PlaylistsApi.md#list_playlists) | **GET** /playlists | List playlists


# **get_playlist**
> GetPlaylist200Response get_playlist(id, refresh=refresh, fields=fields, embed=embed, locale=locale)

Get a playlist

Use embed=download for the published revision and a catalog checkpoint.

### Example


```python
import faqieh
from faqieh.models.get_playlist200_response import GetPlaylist200Response
from faqieh.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://faqieh.com/api/v1
# See configuration.py for a list of all supported configuration parameters.
configuration = faqieh.Configuration(
    host = "https://faqieh.com/api/v1"
)


# Enter a context with an instance of the API client
with faqieh.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = faqieh.PlaylistsApi(api_client)
    id = 56 # int | 
    refresh = 56 # int | Set to 1 with embed=download for background synchronization to use a separate rate limit. (optional)
    fields = 'fields_example' # str | Comma-separated attribute whitelist (e.g. `id,url`); id is always included. (optional)
    embed = 'embed_example' # str | Comma-separated associations to inline, such as `speakers,channels`. Add `download` on media and playlist details or on position-sorted playlist media pages for download metadata. In this mode, excluded media and playlist details return 404. Image URLs can point to the original file while a resized image is unavailable. (optional)
    locale = 'locale_example' # str | Response locale (ar or en) for localized labels and webpage URLs. Defaults to ar. (optional)

    try:
        # Get a playlist
        api_response = api_instance.get_playlist(id, refresh=refresh, fields=fields, embed=embed, locale=locale)
        print("The response of PlaylistsApi->get_playlist:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling PlaylistsApi->get_playlist: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**|  | 
 **refresh** | **int**| Set to 1 with embed&#x3D;download for background synchronization to use a separate rate limit. | [optional] 
 **fields** | **str**| Comma-separated attribute whitelist (e.g. &#x60;id,url&#x60;); id is always included. | [optional] 
 **embed** | **str**| Comma-separated associations to inline, such as &#x60;speakers,channels&#x60;. Add &#x60;download&#x60; on media and playlist details or on position-sorted playlist media pages for download metadata. In this mode, excluded media and playlist details return 404. Image URLs can point to the original file while a resized image is unavailable. | [optional] 
 **locale** | **str**| Response locale (ar or en) for localized labels and webpage URLs. Defaults to ar. | [optional] 

### Return type

[**GetPlaylist200Response**](GetPlaylist200Response.md)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | A playlist |  -  |
**404** | Resource not found |  -  |
**429** | Rate limit exceeded |  * Retry-After - Seconds to wait before retrying. <br>  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_playlists**
> ListPlaylists200Response list_playlists(q=q, page=page, per_page=per_page, fields=fields, embed=embed, locale=locale, include_empty=include_empty, speaker_id=speaker_id, channel_id=channel_id, kind=kind, category=category)

List playlists

### Example


```python
import faqieh
from faqieh.models.list_playlists200_response import ListPlaylists200Response
from faqieh.models.playlist_category import PlaylistCategory
from faqieh.models.playlist_kind import PlaylistKind
from faqieh.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://faqieh.com/api/v1
# See configuration.py for a list of all supported configuration parameters.
configuration = faqieh.Configuration(
    host = "https://faqieh.com/api/v1"
)


# Enter a context with an instance of the API client
with faqieh.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = faqieh.PlaylistsApi(api_client)
    q = 'q_example' # str | Full-text query (minimum 3 searchable characters, maximum 500 characters including whitespace). (optional)
    page = 56 # int | Page number. Search-mode requests (with q) are clamped to page 100; current_page in the response reflects the served page. (optional)
    per_page = 10 # int |  (optional) (default to 10)
    fields = 'fields_example' # str | Comma-separated attribute whitelist (e.g. `id,url`); id is always included. (optional)
    embed = 'embed_example' # str | Comma-separated associations to inline, such as `speakers,channels`. Add `download` on media and playlist details or on position-sorted playlist media pages for download metadata. In this mode, excluded media and playlist details return 404. Image URLs can point to the original file while a resized image is unavailable. (optional)
    locale = 'locale_example' # str | Response locale (ar or en) for localized labels and webpage URLs. Defaults to ar. (optional)
    include_empty = True # bool | Include speakers, channels, and playlists with no linked media. By default only records with media_count greater than zero are listed. (optional)
    speaker_id = 56 # int | Filter to playlists linked to this speaker. Takes precedence over channel_id; an unknown id returns 404. (optional)
    channel_id = 56 # int | Filter to playlists linked to this channel. Ignored when speaker_id is present; an unknown id returns 404. (optional)
    kind = faqieh.PlaylistKind() # PlaylistKind | Filter to playlists with this public kind (e.g. `course`). Unsupported values return 400. (optional)
    category = faqieh.PlaylistCategory() # PlaylistCategory | Filter to playlists in this public subject category (e.g. `fiqh_general`). Unsupported values return 400. (optional)

    try:
        # List playlists
        api_response = api_instance.list_playlists(q=q, page=page, per_page=per_page, fields=fields, embed=embed, locale=locale, include_empty=include_empty, speaker_id=speaker_id, channel_id=channel_id, kind=kind, category=category)
        print("The response of PlaylistsApi->list_playlists:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling PlaylistsApi->list_playlists: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **q** | **str**| Full-text query (minimum 3 searchable characters, maximum 500 characters including whitespace). | [optional] 
 **page** | **int**| Page number. Search-mode requests (with q) are clamped to page 100; current_page in the response reflects the served page. | [optional] 
 **per_page** | **int**|  | [optional] [default to 10]
 **fields** | **str**| Comma-separated attribute whitelist (e.g. &#x60;id,url&#x60;); id is always included. | [optional] 
 **embed** | **str**| Comma-separated associations to inline, such as &#x60;speakers,channels&#x60;. Add &#x60;download&#x60; on media and playlist details or on position-sorted playlist media pages for download metadata. In this mode, excluded media and playlist details return 404. Image URLs can point to the original file while a resized image is unavailable. | [optional] 
 **locale** | **str**| Response locale (ar or en) for localized labels and webpage URLs. Defaults to ar. | [optional] 
 **include_empty** | **bool**| Include speakers, channels, and playlists with no linked media. By default only records with media_count greater than zero are listed. | [optional] 
 **speaker_id** | **int**| Filter to playlists linked to this speaker. Takes precedence over channel_id; an unknown id returns 404. | [optional] 
 **channel_id** | **int**| Filter to playlists linked to this channel. Ignored when speaker_id is present; an unknown id returns 404. | [optional] 
 **kind** | [**PlaylistKind**](.md)| Filter to playlists with this public kind (e.g. &#x60;course&#x60;). Unsupported values return 400. | [optional] 
 **category** | [**PlaylistCategory**](.md)| Filter to playlists in this public subject category (e.g. &#x60;fiqh_general&#x60;). Unsupported values return 400. | [optional] 

### Return type

[**ListPlaylists200Response**](ListPlaylists200Response.md)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | A page of playlists |  -  |
**400** | Invalid request |  -  |
**404** | Resource not found |  -  |
**429** | Rate limit exceeded |  * Retry-After - Seconds to wait before retrying. <br>  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

