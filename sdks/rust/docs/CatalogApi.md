# \CatalogApi

All URIs are relative to *https://faqieh.com/api/v1*

Method | HTTP request | Description
------------- | ------------- | -------------
[**list_catalog_changes**](CatalogApi.md#list_catalog_changes) | **GET** /catalog/changes | Synchronize saved media and playlists



## list_catalog_changes

> models::ListCatalogChanges200Response list_catalog_changes(since, cursor)
Synchronize saved media and playlists

Initialize a new library from meta.checkpoint on the first download. Use since=0 for a full snapshot after the catalog has been published. Otherwise send the last completed checkpoint. Repeat the same since value and pass each opaque next_cursor until it is null. Apply changes in order, including same-day edits at an unchanged checkpoint. Save the new checkpoint only after the final page. An expired or unknown checkpoint returns a snapshot. A complete snapshot can replace a higher checkpoint after a server restore. Only an explicit excluded revision denotes an exclusion. A missing ID does not. On 409 discard the cursor and restart from the saved checkpoint.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**since** | **i64** |  | [required] |
**cursor** | Option<**String**> |  |  |

### Return type

[**models::ListCatalogChanges200Response**](listCatalogChanges_200_response.md)

### Authorization

No authorization required

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

