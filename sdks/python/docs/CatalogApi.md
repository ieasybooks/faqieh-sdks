# faqieh.CatalogApi

All URIs are relative to *https://faqieh.com/api/v1*

Method | HTTP request | Description
------------- | ------------- | -------------
[**list_catalog_changes**](CatalogApi.md#list_catalog_changes) | **GET** /catalog/changes | Synchronize saved media and playlists


# **list_catalog_changes**
> ListCatalogChanges200Response list_catalog_changes(since, cursor=cursor)

Synchronize saved media and playlists

Initialize a new library from meta.checkpoint on the first download. Use since=0 for a full snapshot after the catalog has been published. Otherwise send the last completed checkpoint. Repeat the same since value and pass each opaque next_cursor until it is null. Apply changes in order, including same-day edits at an unchanged checkpoint. Save the new checkpoint only after the final page. An expired or unknown checkpoint returns a snapshot. A complete snapshot can replace a higher checkpoint after a server restore. Only an explicit excluded revision denotes an exclusion. A missing ID does not. On 409 discard the cursor and restart from the saved checkpoint.

### Example


```python
import faqieh
from faqieh.models.list_catalog_changes200_response import ListCatalogChanges200Response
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
    api_instance = faqieh.CatalogApi(api_client)
    since = 56 # int | 
    cursor = 'cursor_example' # str |  (optional)

    try:
        # Synchronize saved media and playlists
        api_response = api_instance.list_catalog_changes(since, cursor=cursor)
        print("The response of CatalogApi->list_catalog_changes:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CatalogApi->list_catalog_changes: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **since** | **int**|  | 
 **cursor** | **str**|  | [optional] 

### Return type

[**ListCatalogChanges200Response**](ListCatalogChanges200Response.md)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | A page of catalog changes |  -  |
**400** | Invalid request |  -  |
**409** | The catalog changed during pagination |  -  |
**429** | Rate limit exceeded |  * Retry-After - Seconds to wait before retrying. <br>  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

