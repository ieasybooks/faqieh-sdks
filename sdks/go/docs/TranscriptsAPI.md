# \TranscriptsAPI

All URIs are relative to *https://faqieh.com/api/v1*

Method | HTTP request | Description
------------- | ------------- | -------------
[**DownloadTranscript**](TranscriptsAPI.md#DownloadTranscript) | **Get** /media/{medium_id}/transcripts/{language}/download.{format} | Download a transcript as text, SRT, or PDF
[**GetTranscript**](TranscriptsAPI.md#GetTranscript) | **Get** /media/{medium_id}/transcripts/{language} | Get a transcript with its segments
[**ListTranscripts**](TranscriptsAPI.md#ListTranscripts) | **Get** /media/{medium_id}/transcripts | List a medium&#39;s transcripts



## DownloadTranscript

> *os.File DownloadTranscript(ctx, mediumId, language, format).Execute()

Download a transcript as text, SRT, or PDF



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
	mediumId := int64(789) // int64 | 
	language := "language_example" // string | Two-letter language code (e.g. `ar`, `en`).
	format := "format_example" // string | File format.

	configuration := openapiclient.NewConfiguration()
	apiClient := openapiclient.NewAPIClient(configuration)
	resp, r, err := apiClient.TranscriptsAPI.DownloadTranscript(context.Background(), mediumId, language, format).Execute()
	if err != nil {
		fmt.Fprintf(os.Stderr, "Error when calling `TranscriptsAPI.DownloadTranscript``: %v\n", err)
		fmt.Fprintf(os.Stderr, "Full HTTP response: %v\n", r)
	}
	// response from `DownloadTranscript`: *os.File
	fmt.Fprintf(os.Stdout, "Response from `TranscriptsAPI.DownloadTranscript`: %v\n", resp)
}
```

### Path Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
**ctx** | **context.Context** | context for authentication, logging, cancellation, deadlines, tracing, etc.
**mediumId** | **int64** |  | 
**language** | **string** | Two-letter language code (e.g. &#x60;ar&#x60;, &#x60;en&#x60;). | 
**format** | **string** | File format. | 

### Other Parameters

Other parameters are passed through a pointer to a apiDownloadTranscriptRequest struct via the builder pattern


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------




### Return type

[***os.File**](*os.File.md)

### Authorization

No authorization required

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: text/plain, application/pdf, application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints)
[[Back to Model list]](../README.md#documentation-for-models)
[[Back to README]](../README.md)


## GetTranscript

> GetTranscript200Response GetTranscript(ctx, mediumId, language).Q(q).Page(page).PerPage(perPage).Fields(fields).Full(full).Embed(embed).Execute()

Get a transcript with its segments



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
	mediumId := int64(789) // int64 | 
	language := "language_example" // string | Two-letter language code (e.g. `ar`, `en`).
	q := "q_example" // string | Full-text query (minimum 3 searchable characters, maximum 500 characters including whitespace). (optional)
	page := int64(789) // int64 | Page number. Search-mode requests (with q) are clamped to page 100; current_page in the response reflects the served page. (optional)
	perPage := int64(789) // int64 |  (optional) (default to 10)
	fields := "fields_example" // string | Comma-separated attribute whitelist (e.g. `id,url`); id is always included. (optional)
	full := true // bool | Return all segments inline without pagination. (optional)
	embed := "embed_example" // string | Include recording and transcript versions with a full transcript. (optional)

	configuration := openapiclient.NewConfiguration()
	apiClient := openapiclient.NewAPIClient(configuration)
	resp, r, err := apiClient.TranscriptsAPI.GetTranscript(context.Background(), mediumId, language).Q(q).Page(page).PerPage(perPage).Fields(fields).Full(full).Embed(embed).Execute()
	if err != nil {
		fmt.Fprintf(os.Stderr, "Error when calling `TranscriptsAPI.GetTranscript``: %v\n", err)
		fmt.Fprintf(os.Stderr, "Full HTTP response: %v\n", r)
	}
	// response from `GetTranscript`: GetTranscript200Response
	fmt.Fprintf(os.Stdout, "Response from `TranscriptsAPI.GetTranscript`: %v\n", resp)
}
```

### Path Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
**ctx** | **context.Context** | context for authentication, logging, cancellation, deadlines, tracing, etc.
**mediumId** | **int64** |  | 
**language** | **string** | Two-letter language code (e.g. &#x60;ar&#x60;, &#x60;en&#x60;). | 

### Other Parameters

Other parameters are passed through a pointer to a apiGetTranscriptRequest struct via the builder pattern


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------


 **q** | **string** | Full-text query (minimum 3 searchable characters, maximum 500 characters including whitespace). | 
 **page** | **int64** | Page number. Search-mode requests (with q) are clamped to page 100; current_page in the response reflects the served page. | 
 **perPage** | **int64** |  | [default to 10]
 **fields** | **string** | Comma-separated attribute whitelist (e.g. &#x60;id,url&#x60;); id is always included. | 
 **full** | **bool** | Return all segments inline without pagination. | 
 **embed** | **string** | Include recording and transcript versions with a full transcript. | 

### Return type

[**GetTranscript200Response**](GetTranscript200Response.md)

### Authorization

No authorization required

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints)
[[Back to Model list]](../README.md#documentation-for-models)
[[Back to README]](../README.md)


## ListTranscripts

> ListTranscripts200Response ListTranscripts(ctx, mediumId).Locale(locale).Execute()

List a medium's transcripts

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
	mediumId := int64(789) // int64 | 
	locale := "locale_example" // string | Response locale (ar or en) for localized labels and webpage URLs. Defaults to ar. (optional)

	configuration := openapiclient.NewConfiguration()
	apiClient := openapiclient.NewAPIClient(configuration)
	resp, r, err := apiClient.TranscriptsAPI.ListTranscripts(context.Background(), mediumId).Locale(locale).Execute()
	if err != nil {
		fmt.Fprintf(os.Stderr, "Error when calling `TranscriptsAPI.ListTranscripts``: %v\n", err)
		fmt.Fprintf(os.Stderr, "Full HTTP response: %v\n", r)
	}
	// response from `ListTranscripts`: ListTranscripts200Response
	fmt.Fprintf(os.Stdout, "Response from `TranscriptsAPI.ListTranscripts`: %v\n", resp)
}
```

### Path Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
**ctx** | **context.Context** | context for authentication, logging, cancellation, deadlines, tracing, etc.
**mediumId** | **int64** |  | 

### Other Parameters

Other parameters are passed through a pointer to a apiListTranscriptsRequest struct via the builder pattern


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------

 **locale** | **string** | Response locale (ar or en) for localized labels and webpage URLs. Defaults to ar. | 

### Return type

[**ListTranscripts200Response**](ListTranscripts200Response.md)

### Authorization

No authorization required

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints)
[[Back to Model list]](../README.md#documentation-for-models)
[[Back to README]](../README.md)

