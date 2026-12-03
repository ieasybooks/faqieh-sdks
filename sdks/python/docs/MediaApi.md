# faqieh.MediaApi

All URIs are relative to *https://faqieh.com/api/v1*

Method | HTTP request | Description
------------- | ------------- | -------------
[**get_medium**](MediaApi.md#get_medium) | **GET** /media/{id} | Get a medium
[**list_media**](MediaApi.md#list_media) | **GET** /media | List media


# **get_medium**
> GetMedium200Response get_medium(id, fields=fields, embed=embed, locale=locale)

Get a medium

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
    fields = 'fields_example' # str | Comma-separated attribute whitelist; `id` is always included. (optional)
    embed = 'embed_example' # str | Comma-separated associations to inline (e.g. `speakers,channels`). (optional)
    locale = 'locale_example' # str |  (optional)

    try:
        # Get a medium
        api_response = api_instance.get_medium(id, fields=fields, embed=embed, locale=locale)
        print("The response of MediaApi->get_medium:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling MediaApi->get_medium: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**|  | 
 **fields** | **str**| Comma-separated attribute whitelist; &#x60;id&#x60; is always included. | [optional] 
 **embed** | **str**| Comma-separated associations to inline (e.g. &#x60;speakers,channels&#x60;). | [optional] 
 **locale** | **str**|  | [optional] 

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
> ListMedia200Response list_media(q=q, page=page, per_page=per_page, fields=fields, embed=embed, locale=locale, speaker_id=speaker_id, channel_id=channel_id, playlist_id=playlist_id)

List media

Browse media by publication date, or search by relevance using q.

### Example


```python
import faqieh
from faqieh.models.list_media200_response import ListMedia200Response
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
    q = 'q_example' # str | Full-text query (minimum 3 searchable characters, maximum 500 characters including whitespace). (optional)
    page = 56 # int | Page number. Search-mode requests (with `q`) are clamped to page 100; `current_page` in the response reflects the served page. (optional)
    per_page = 10 # int |  (optional) (default to 10)
    fields = 'fields_example' # str | Comma-separated attribute whitelist; `id` is always included. (optional)
    embed = 'embed_example' # str | Comma-separated associations to inline (e.g. `speakers,channels`). (optional)
    locale = 'locale_example' # str |  (optional)
    speaker_id = 56 # int | Filter to media linked to this speaker. Takes precedence over `channel_id` and `playlist_id`. The selected (highest-priority) filter 404s on an unknown id; ignored lower-priority params are not validated. (optional)
    channel_id = 56 # int | Filter to media linked to this channel. Takes precedence over `playlist_id`; ignored when `speaker_id` is present. (optional)
    playlist_id = 56 # int | Filter to media linked to this playlist. Ignored when `speaker_id` or `channel_id` is present. (optional)

    try:
        # List media
        api_response = api_instance.list_media(q=q, page=page, per_page=per_page, fields=fields, embed=embed, locale=locale, speaker_id=speaker_id, channel_id=channel_id, playlist_id=playlist_id)
        print("The response of MediaApi->list_media:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling MediaApi->list_media: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **q** | **str**| Full-text query (minimum 3 searchable characters, maximum 500 characters including whitespace). | [optional] 
 **page** | **int**| Page number. Search-mode requests (with &#x60;q&#x60;) are clamped to page 100; &#x60;current_page&#x60; in the response reflects the served page. | [optional] 
 **per_page** | **int**|  | [optional] [default to 10]
 **fields** | **str**| Comma-separated attribute whitelist; &#x60;id&#x60; is always included. | [optional] 
 **embed** | **str**| Comma-separated associations to inline (e.g. &#x60;speakers,channels&#x60;). | [optional] 
 **locale** | **str**|  | [optional] 
 **speaker_id** | **int**| Filter to media linked to this speaker. Takes precedence over &#x60;channel_id&#x60; and &#x60;playlist_id&#x60;. The selected (highest-priority) filter 404s on an unknown id; ignored lower-priority params are not validated. | [optional] 
 **channel_id** | **int**| Filter to media linked to this channel. Takes precedence over &#x60;playlist_id&#x60;; ignored when &#x60;speaker_id&#x60; is present. | [optional] 
 **playlist_id** | **int**| Filter to media linked to this playlist. Ignored when &#x60;speaker_id&#x60; or &#x60;channel_id&#x60; is present. | [optional] 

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

