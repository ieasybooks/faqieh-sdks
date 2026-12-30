# CatalogApi

All URIs are relative to *https://faqieh.com/api/v1*

| Method | HTTP request | Description |
|------------- | ------------- | -------------|
| [**listCatalogChanges**](CatalogApi.md#listcatalogchanges) | **GET** /catalog/changes | Synchronize saved media and playlists |



## listCatalogChanges

> ListCatalogChanges200Response listCatalogChanges(since, cursor)

Synchronize saved media and playlists

Initialize a new library from meta.checkpoint on the first download. Use since&#x3D;0 for a full snapshot after the catalog has been published. Otherwise send the last completed checkpoint. Repeat the same since value and pass each opaque next_cursor until it is null. Apply changes in order, including same-day edits at an unchanged checkpoint. Save the new checkpoint only after the final page. An expired or unknown checkpoint returns a snapshot. A complete snapshot can replace a higher checkpoint after a server restore. Only an explicit excluded revision denotes an exclusion. A missing ID does not. On 409 discard the cursor and restart from the saved checkpoint.

### Example

```ts
import {
  Configuration,
  CatalogApi,
} from '@ieasybooks/faqieh';
import type { ListCatalogChangesRequest } from '@ieasybooks/faqieh';

async function example() {
  console.log("🚀 Testing @ieasybooks/faqieh SDK...");
  const api = new CatalogApi();

  const body = {
    // Int64
    since: 789,
    // string (optional)
    cursor: cursor_example,
  } satisfies ListCatalogChangesRequest;

  try {
    const data = await api.listCatalogChanges(body);
    console.log(data);
  } catch (error) {
    console.error(error);
  }
}

// Run the test
example().catch(console.error);
```

### Parameters


| Name | Type | Description  | Notes |
|------------- | ------------- | ------------- | -------------|
| **since** | `Int64` |  | [Defaults to `undefined`] |
| **cursor** | `string` |  | [Optional] [Defaults to `undefined`] |

### Return type

[**ListCatalogChanges200Response**](ListCatalogChanges200Response.md)

### Authorization

No authorization required

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: `application/json`


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **200** | A page of catalog changes |  -  |
| **400** | Invalid request |  -  |
| **409** | The catalog changed during pagination |  -  |
| **429** | Rate limit exceeded |  * Retry-After - Seconds to wait before retrying. <br>  |

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)

