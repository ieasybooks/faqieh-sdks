# faqieh.ChannelsApi

All URIs are relative to *https://faqieh.com/api/v1*

Method | HTTP request | Description
------------- | ------------- | -------------
[**get_channel**](ChannelsApi.md#get_channel) | **GET** /channels/{id} | Get a channel
[**list_channels**](ChannelsApi.md#list_channels) | **GET** /channels | List channels


# **get_channel**
> GetChannel200Response get_channel(id, fields=fields, embed=embed, locale=locale)

Get a channel

### Example


```python
import faqieh
from faqieh.models.get_channel200_response import GetChannel200Response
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
    api_instance = faqieh.ChannelsApi(api_client)
    id = 56 # int | 
    fields = 'fields_example' # str | Comma-separated attribute whitelist (e.g. `id,url`); id is always included. (optional)
    embed = 'embed_example' # str | Comma-separated associations to inline, such as `speakers,channels`. Add `download` on media and playlist details or on position-sorted playlist media pages for download metadata. In this mode, excluded media and playlist details return 404. Image URLs can point to the original file while a resized image is unavailable. (optional)
    locale = 'locale_example' # str | Response locale (ar or en) for localized labels and webpage URLs. Defaults to ar. (optional)

    try:
        # Get a channel
        api_response = api_instance.get_channel(id, fields=fields, embed=embed, locale=locale)
        print("The response of ChannelsApi->get_channel:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ChannelsApi->get_channel: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**|  | 
 **fields** | **str**| Comma-separated attribute whitelist (e.g. &#x60;id,url&#x60;); id is always included. | [optional] 
 **embed** | **str**| Comma-separated associations to inline, such as &#x60;speakers,channels&#x60;. Add &#x60;download&#x60; on media and playlist details or on position-sorted playlist media pages for download metadata. In this mode, excluded media and playlist details return 404. Image URLs can point to the original file while a resized image is unavailable. | [optional] 
 **locale** | **str**| Response locale (ar or en) for localized labels and webpage URLs. Defaults to ar. | [optional] 

### Return type

[**GetChannel200Response**](GetChannel200Response.md)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | A channel |  -  |
**404** | Resource not found |  -  |
**429** | Rate limit exceeded |  * Retry-After - Seconds to wait before retrying. <br>  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_channels**
> ListChannels200Response list_channels(q=q, page=page, per_page=per_page, fields=fields, embed=embed, locale=locale, include_empty=include_empty)

List channels

### Example


```python
import faqieh
from faqieh.models.list_channels200_response import ListChannels200Response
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
    api_instance = faqieh.ChannelsApi(api_client)
    q = 'q_example' # str | Full-text query (minimum 3 searchable characters, maximum 500 characters including whitespace). (optional)
    page = 56 # int | Page number. Search-mode requests (with q) are clamped to page 100; current_page in the response reflects the served page. (optional)
    per_page = 10 # int |  (optional) (default to 10)
    fields = 'fields_example' # str | Comma-separated attribute whitelist (e.g. `id,url`); id is always included. (optional)
    embed = 'embed_example' # str | Comma-separated associations to inline, such as `speakers,channels`. Add `download` on media and playlist details or on position-sorted playlist media pages for download metadata. In this mode, excluded media and playlist details return 404. Image URLs can point to the original file while a resized image is unavailable. (optional)
    locale = 'locale_example' # str | Response locale (ar or en) for localized labels and webpage URLs. Defaults to ar. (optional)
    include_empty = True # bool | Include speakers, channels, and playlists with no linked media. By default only records with media_count greater than zero are listed. (optional)

    try:
        # List channels
        api_response = api_instance.list_channels(q=q, page=page, per_page=per_page, fields=fields, embed=embed, locale=locale, include_empty=include_empty)
        print("The response of ChannelsApi->list_channels:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ChannelsApi->list_channels: %s\n" % e)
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

### Return type

[**ListChannels200Response**](ListChannels200Response.md)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | A page of channels |  -  |
**400** | Invalid request |  -  |
**429** | Rate limit exceeded |  * Retry-After - Seconds to wait before retrying. <br>  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

