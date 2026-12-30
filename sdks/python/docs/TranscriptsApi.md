# faqieh.TranscriptsApi

All URIs are relative to *https://faqieh.com/api/v1*

Method | HTTP request | Description
------------- | ------------- | -------------
[**download_transcript**](TranscriptsApi.md#download_transcript) | **GET** /media/{medium_id}/transcripts/{language}/download.{format} | Download a transcript as text, SRT, or PDF
[**get_transcript**](TranscriptsApi.md#get_transcript) | **GET** /media/{medium_id}/transcripts/{language} | Get a transcript with its segments
[**list_transcripts**](TranscriptsApi.md#list_transcripts) | **GET** /media/{medium_id}/transcripts | List a medium&#39;s transcripts


# **download_transcript**
> bytes download_transcript(medium_id, language, format)

Download a transcript as text, SRT, or PDF

Text and SRT are generated on the fly. The PDF is rendered
asynchronously and cached: when it is not yet ready the endpoint
returns `202 Accepted` with a `preparing` status and `Retry-After: 15`.
Wait at least 15 seconds before polling. All formats share the 10/minute
export allowance with full transcript JSON responses.


### Example


```python
import faqieh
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
    api_instance = faqieh.TranscriptsApi(api_client)
    medium_id = 56 # int | 
    language = 'language_example' # str | Two-letter language code (e.g. `ar`, `en`).
    format = 'format_example' # str | File format.

    try:
        # Download a transcript as text, SRT, or PDF
        api_response = api_instance.download_transcript(medium_id, language, format)
        print("The response of TranscriptsApi->download_transcript:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TranscriptsApi->download_transcript: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **medium_id** | **int**|  | 
 **language** | **str**| Two-letter language code (e.g. &#x60;ar&#x60;, &#x60;en&#x60;). | 
 **format** | **str**| File format. | 

### Return type

**bytes**

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: text/plain, application/pdf, application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The transcript file |  -  |
**202** | The PDF is being generated; retry after 15 seconds. |  * Retry-After - Seconds to wait before polling again. <br>  |
**404** | Resource not found |  -  |
**429** | Rate limit exceeded |  * Retry-After - Seconds to wait before retrying. <br>  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_transcript**
> GetTranscript200Response get_transcript(medium_id, language, q=q, page=page, per_page=per_page, fields=fields, full=full, embed=embed)

Get a transcript with its segments

Segments are paginated by default. Pass `?full=true` to return every
segment inline (no `pagination`), or `?q=` to search within the
transcript (returns a cursor-style `pagination.next_page`).
With `full=true&embed=download`, compare both values in `meta` with the
downloaded media detail before replacing timed text. A search takes precedence.


### Example


```python
import faqieh
from faqieh.models.get_transcript200_response import GetTranscript200Response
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
    api_instance = faqieh.TranscriptsApi(api_client)
    medium_id = 56 # int | 
    language = 'language_example' # str | Two-letter language code (e.g. `ar`, `en`).
    q = 'q_example' # str | Full-text query (minimum 3 searchable characters, maximum 500 characters including whitespace). (optional)
    page = 56 # int | Page number. Search-mode requests (with q) are clamped to page 100; current_page in the response reflects the served page. (optional)
    per_page = 10 # int |  (optional) (default to 10)
    fields = 'fields_example' # str | Comma-separated attribute whitelist (e.g. `id,url`); id is always included. (optional)
    full = True # bool | Return all segments inline without pagination. (optional)
    embed = 'embed_example' # str | Include recording and transcript versions with a full transcript. (optional)

    try:
        # Get a transcript with its segments
        api_response = api_instance.get_transcript(medium_id, language, q=q, page=page, per_page=per_page, fields=fields, full=full, embed=embed)
        print("The response of TranscriptsApi->get_transcript:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TranscriptsApi->get_transcript: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **medium_id** | **int**|  | 
 **language** | **str**| Two-letter language code (e.g. &#x60;ar&#x60;, &#x60;en&#x60;). | 
 **q** | **str**| Full-text query (minimum 3 searchable characters, maximum 500 characters including whitespace). | [optional] 
 **page** | **int**| Page number. Search-mode requests (with q) are clamped to page 100; current_page in the response reflects the served page. | [optional] 
 **per_page** | **int**|  | [optional] [default to 10]
 **fields** | **str**| Comma-separated attribute whitelist (e.g. &#x60;id,url&#x60;); id is always included. | [optional] 
 **full** | **bool**| Return all segments inline without pagination. | [optional] 
 **embed** | **str**| Include recording and transcript versions with a full transcript. | [optional] 

### Return type

[**GetTranscript200Response**](GetTranscript200Response.md)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | A transcript with segments |  -  |
**400** | Invalid request |  -  |
**404** | Resource not found |  -  |
**429** | Rate limit exceeded |  * Retry-After - Seconds to wait before retrying. <br>  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_transcripts**
> ListTranscripts200Response list_transcripts(medium_id, locale=locale)

List a medium's transcripts

### Example


```python
import faqieh
from faqieh.models.list_transcripts200_response import ListTranscripts200Response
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
    api_instance = faqieh.TranscriptsApi(api_client)
    medium_id = 56 # int | 
    locale = 'locale_example' # str | Response locale (ar or en) for localized labels and webpage URLs. Defaults to ar. (optional)

    try:
        # List a medium's transcripts
        api_response = api_instance.list_transcripts(medium_id, locale=locale)
        print("The response of TranscriptsApi->list_transcripts:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TranscriptsApi->list_transcripts: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **medium_id** | **int**|  | 
 **locale** | **str**| Response locale (ar or en) for localized labels and webpage URLs. Defaults to ar. | [optional] 

### Return type

[**ListTranscripts200Response**](ListTranscripts200Response.md)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Available transcripts for the medium |  -  |
**404** | Resource not found |  -  |
**429** | Rate limit exceeded |  * Retry-After - Seconds to wait before retrying. <br>  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

