# Faqieh.Api.CatalogApi

All URIs are relative to *https://faqieh.com/api/v1*

| Method | HTTP request | Description |
|--------|--------------|-------------|
| [**ListCatalogChanges**](CatalogApi.md#listcatalogchanges) | **GET** /catalog/changes | Synchronize saved media and playlists |

<a id="listcatalogchanges"></a>
# **ListCatalogChanges**
> ListCatalogChanges200Response ListCatalogChanges (long since, string cursor = null)

Synchronize saved media and playlists

Initialize a new library from meta.checkpoint on the first download. Use since=0 for a full snapshot after the catalog has been published. Otherwise send the last completed checkpoint. Repeat the same since value and pass each opaque next_cursor until it is null. Apply changes in order, including same-day edits at an unchanged checkpoint. Save the new checkpoint only after the final page. An expired or unknown checkpoint returns a snapshot. A complete snapshot can replace a higher checkpoint after a server restore. Only an explicit excluded revision denotes an exclusion. A missing ID does not. On 409 discard the cursor and restart from the saved checkpoint.


### Parameters

| Name | Type | Description | Notes |
|------|------|-------------|-------|
| **since** | **long** |  |  |
| **cursor** | **string** |  | [optional]  |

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
| **200** | A page of catalog changes |  -  |
| **400** | Invalid request |  -  |
| **409** | The catalog changed during pagination |  -  |
| **429** | Rate limit exceeded |  * Retry-After - Seconds to wait before retrying. <br>  |

[[Back to top]](#) [[Back to API list]](../../README.md#documentation-for-api-endpoints) [[Back to Model list]](../../README.md#documentation-for-models) [[Back to README]](../../README.md)

