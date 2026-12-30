# \CatalogAPI

All URIs are relative to *https://faqieh.com/api/v1*

Method | HTTP request | Description
------------- | ------------- | -------------
[**ListCatalogChanges**](CatalogAPI.md#ListCatalogChanges) | **Get** /catalog/changes | Synchronize saved media and playlists



## ListCatalogChanges

> ListCatalogChanges200Response ListCatalogChanges(ctx).Since(since).Cursor(cursor).Execute()

Synchronize saved media and playlists



### Example

```go
package main

import (
	"context"
	"fmt"
	"os"
	openapiclient "github.com/ieasybooks/faqieh-sdks"
)

func main() {
	since := int64(789) // int64 | 
	cursor := "cursor_example" // string |  (optional)

	configuration := openapiclient.NewConfiguration()
	apiClient := openapiclient.NewAPIClient(configuration)
	resp, r, err := apiClient.CatalogAPI.ListCatalogChanges(context.Background()).Since(since).Cursor(cursor).Execute()
	if err != nil {
		fmt.Fprintf(os.Stderr, "Error when calling `CatalogAPI.ListCatalogChanges``: %v\n", err)
		fmt.Fprintf(os.Stderr, "Full HTTP response: %v\n", r)
	}
	// response from `ListCatalogChanges`: ListCatalogChanges200Response
	fmt.Fprintf(os.Stdout, "Response from `CatalogAPI.ListCatalogChanges`: %v\n", resp)
}
```

### Path Parameters



### Other Parameters

Other parameters are passed through a pointer to a apiListCatalogChangesRequest struct via the builder pattern


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **since** | **int64** |  | 
 **cursor** | **string** |  | 

### Return type

[**ListCatalogChanges200Response**](ListCatalogChanges200Response.md)

### Authorization

No authorization required

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints)
[[Back to Model list]](../README.md#documentation-for-models)
[[Back to README]](../README.md)

