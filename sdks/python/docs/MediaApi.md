# faqieh.MediaApi

All URIs are relative to *https://faqieh.com/api/v1*

Method | HTTP request | Description
------------- | ------------- | -------------
[**get_medium**](MediaApi.md#get_medium) | **GET** /media/{id} | Get a medium
[**list_media**](MediaApi.md#list_media) | **GET** /media | List media


# **get_medium**
> GetMedium200Response get_medium(id, refresh=refresh, fields=fields, embed=embed, locale=locale)

Get a medium

Use embed=speakers,channels,download to include hosted audio details, the published revision and only Arabic and English transcripts with text. The response includes a catalog checkpoint.

### Example


```python
import faqieh
from faqieh.models.get_medium200_response import GetMedium200Response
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
    api_instance = faqieh.MediaApi(api_client)
    id = 56 # int | 
    refresh = 56 # int | Set to 1 with embed=download for background synchronization to use a separate rate limit. (optional)
    fields = 'fields_example' # str | Comma-separated attribute whitelist (e.g. `id,url`); id is always included. (optional)
    embed = 'embed_example' # str | Comma-separated associations to inline, such as `speakers,channels`. Add `download` on media and playlist details or on position-sorted playlist media pages for download metadata. In this mode, excluded media and playlist details return 404. Image URLs can point to the original file while a resized image is unavailable. (optional)
    locale = 'locale_example' # str | Response locale (ar or en) for localized labels and webpage URLs. Defaults to ar. (optional)

    try:
        # Get a medium
        api_response = api_instance.get_medium(id, refresh=refresh, fields=fields, embed=embed, locale=locale)
        print("The response of MediaApi->get_medium:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling MediaApi->get_medium: %s\n" % e)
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

[**GetMedium200Response**](GetMedium200Response.md)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | A medium (transcript summaries include segments_count) |  -  |
**404** | Resource not found |  -  |
**429** | Rate limit exceeded |  * Retry-After - Seconds to wait before retrying. <br>  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_media**
> ListMedia200Response list_media(refresh=refresh, sort=sort, q=q, page=page, per_page=per_page, fields=fields, embed=embed, locale=locale, speaker_id=speaker_id, channel_id=channel_id, playlist_id=playlist_id, kind=kind, category=category)

List media

Browse media by publication date, or search by relevance using q. Optionally filter by speaker, channel, playlist, playlist kind, or playlist category (matching media linked to any playlist with the requested public classification).
For downloads use playlist_id, sort=position and embed=download without q, speaker_id, channel_id, kind or category. Request only title,playlist_position,revision,download in fields for a lightweight preview. Excluded media are omitted before paging. Media without hosted audio remain in the list. Check that meta.playlist_version stays identical across all pages before replacing a saved playlist.

### Example


```python
import faqieh
from faqieh.models.list_media200_response import ListMedia200Response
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
    api_instance = faqieh.MediaApi(api_client)
    refresh = 56 # int | Set to 1 with embed=download for background synchronization to use a separate rate limit. (optional)
    sort = 'sort_example' # str | With embed=download, order by playlist position, nulls last, then media ID. (optional)
    q = 'q_example' # str | Full-text query (minimum 3 searchable characters, maximum 500 characters including whitespace). (optional)
    page = 56 # int | Page number. Search-mode requests (with q) are clamped to page 100; current_page in the response reflects the served page. (optional)
    per_page = 10 # int |  (optional) (default to 10)
    fields = 'fields_example' # str | Comma-separated attribute whitelist (e.g. `id,url`); id is always included. (optional)
    embed = 'embed_example' # str | Comma-separated associations to inline, such as `speakers,channels`. Add `download` on media and playlist details or on position-sorted playlist media pages for download metadata. In this mode, excluded media and playlist details return 404. Image URLs can point to the original file while a resized image is unavailable. (optional)
    locale = 'locale_example' # str | Response locale (ar or en) for localized labels and webpage URLs. Defaults to ar. (optional)
    speaker_id = 56 # int | Filter to media linked to this speaker. Takes precedence over channel_id and playlist_id. The selected (highest-priority) filter 404s on an unknown id; ignored lower-priority params are not validated. (optional)
    channel_id = 56 # int | Filter to media linked to this channel. Takes precedence over playlist_id; ignored when speaker_id is present. (optional)
    playlist_id = 56 # int | Filter to media linked to this playlist. Ignored when speaker_id or channel_id is present. (optional)
    kind = faqieh.PlaylistKind() # PlaylistKind | Filter to media belonging to at least one playlist with this public kind (e.g. `course`). Can be combined with category and an owner filter. (optional)
    category = faqieh.PlaylistCategory() # PlaylistCategory | Filter to media belonging to at least one playlist with this public subject category (e.g. `fiqh_general`). Can be combined with kind and an owner filter. (optional)

    try:
        # List media
        api_response = api_instance.list_media(refresh=refresh, sort=sort, q=q, page=page, per_page=per_page, fields=fields, embed=embed, locale=locale, speaker_id=speaker_id, channel_id=channel_id, playlist_id=playlist_id, kind=kind, category=category)
        print("The response of MediaApi->list_media:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling MediaApi->list_media: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **refresh** | **int**| Set to 1 with embed&#x3D;download for background synchronization to use a separate rate limit. | [optional] 
 **sort** | **str**| With embed&#x3D;download, order by playlist position, nulls last, then media ID. | [optional] 
 **q** | **str**| Full-text query (minimum 3 searchable characters, maximum 500 characters including whitespace). | [optional] 
 **page** | **int**| Page number. Search-mode requests (with q) are clamped to page 100; current_page in the response reflects the served page. | [optional] 
 **per_page** | **int**|  | [optional] [default to 10]
 **fields** | **str**| Comma-separated attribute whitelist (e.g. &#x60;id,url&#x60;); id is always included. | [optional] 
 **embed** | **str**| Comma-separated associations to inline, such as &#x60;speakers,channels&#x60;. Add &#x60;download&#x60; on media and playlist details or on position-sorted playlist media pages for download metadata. In this mode, excluded media and playlist details return 404. Image URLs can point to the original file while a resized image is unavailable. | [optional] 
 **locale** | **str**| Response locale (ar or en) for localized labels and webpage URLs. Defaults to ar. | [optional] 
 **speaker_id** | **int**| Filter to media linked to this speaker. Takes precedence over channel_id and playlist_id. The selected (highest-priority) filter 404s on an unknown id; ignored lower-priority params are not validated. | [optional] 
 **channel_id** | **int**| Filter to media linked to this channel. Takes precedence over playlist_id; ignored when speaker_id is present. | [optional] 
 **playlist_id** | **int**| Filter to media linked to this playlist. Ignored when speaker_id or channel_id is present. | [optional] 
 **kind** | [**PlaylistKind**](.md)| Filter to media belonging to at least one playlist with this public kind (e.g. &#x60;course&#x60;). Can be combined with category and an owner filter. | [optional] 
 **category** | [**PlaylistCategory**](.md)| Filter to media belonging to at least one playlist with this public subject category (e.g. &#x60;fiqh_general&#x60;). Can be combined with kind and an owner filter. | [optional] 

### Return type

[**ListMedia200Response**](ListMedia200Response.md)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | A page of media |  -  |
**400** | Invalid request |  -  |
**404** | Resource not found |  -  |
**429** | Rate limit exceeded |  * Retry-After - Seconds to wait before retrying. <br>  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

