# \SpeakersAPI

All URIs are relative to *https://faqieh.com/api/v1*

Method | HTTP request | Description
------------- | ------------- | -------------
[**GetSpeaker**](SpeakersAPI.md#GetSpeaker) | **Get** /speakers/{id} | Get a speaker
[**ListSpeakers**](SpeakersAPI.md#ListSpeakers) | **Get** /speakers | List speakers



## GetSpeaker

> GetSpeaker200Response GetSpeaker(ctx, id).Fields(fields).Embed(embed).Locale(locale).Execute()

Get a speaker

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
	id := int64(789) // int64 | 
	fields := "fields_example" // string | Comma-separated attribute whitelist (e.g. `id,url`); id is always included. (optional)
	embed := "embed_example" // string | Comma-separated associations to inline, such as `speakers,channels`. Add `download` on media and playlist details or on position-sorted playlist media pages for download metadata. In this mode, excluded media and playlist details return 404. Image URLs can point to the original file while a resized image is unavailable. (optional)
	locale := "locale_example" // string | Response locale (ar or en) for localized labels and webpage URLs. Defaults to ar. (optional)

	configuration := openapiclient.NewConfiguration()
	apiClient := openapiclient.NewAPIClient(configuration)
	resp, r, err := apiClient.SpeakersAPI.GetSpeaker(context.Background(), id).Fields(fields).Embed(embed).Locale(locale).Execute()
	if err != nil {
		fmt.Fprintf(os.Stderr, "Error when calling `SpeakersAPI.GetSpeaker``: %v\n", err)
		fmt.Fprintf(os.Stderr, "Full HTTP response: %v\n", r)
	}
	// response from `GetSpeaker`: GetSpeaker200Response
	fmt.Fprintf(os.Stdout, "Response from `SpeakersAPI.GetSpeaker`: %v\n", resp)
}
```

### Path Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
**ctx** | **context.Context** | context for authentication, logging, cancellation, deadlines, tracing, etc.
**id** | **int64** |  | 

### Other Parameters

Other parameters are passed through a pointer to a apiGetSpeakerRequest struct via the builder pattern


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------

 **fields** | **string** | Comma-separated attribute whitelist (e.g. &#x60;id,url&#x60;); id is always included. | 
 **embed** | **string** | Comma-separated associations to inline, such as &#x60;speakers,channels&#x60;. Add &#x60;download&#x60; on media and playlist details or on position-sorted playlist media pages for download metadata. In this mode, excluded media and playlist details return 404. Image URLs can point to the original file while a resized image is unavailable. | 
 **locale** | **string** | Response locale (ar or en) for localized labels and webpage URLs. Defaults to ar. | 

### Return type

[**GetSpeaker200Response**](GetSpeaker200Response.md)

### Authorization

No authorization required

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints)
[[Back to Model list]](../README.md#documentation-for-models)
[[Back to README]](../README.md)


## ListSpeakers

> ListSpeakers200Response ListSpeakers(ctx).Q(q).Page(page).PerPage(perPage).Fields(fields).Embed(embed).Locale(locale).IncludeEmpty(includeEmpty).Execute()

List speakers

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
	q := "q_example" // string | Full-text query (minimum 3 searchable characters, maximum 500 characters including whitespace). (optional)
	page := int64(789) // int64 | Page number. Search-mode requests (with q) are clamped to page 100; current_page in the response reflects the served page. (optional)
	perPage := int64(789) // int64 |  (optional) (default to 10)
	fields := "fields_example" // string | Comma-separated attribute whitelist (e.g. `id,url`); id is always included. (optional)
	embed := "embed_example" // string | Comma-separated associations to inline, such as `speakers,channels`. Add `download` on media and playlist details or on position-sorted playlist media pages for download metadata. In this mode, excluded media and playlist details return 404. Image URLs can point to the original file while a resized image is unavailable. (optional)
	locale := "locale_example" // string | Response locale (ar or en) for localized labels and webpage URLs. Defaults to ar. (optional)
	includeEmpty := true // bool | Include speakers, channels, and playlists with no linked media. By default only records with media_count greater than zero are listed. (optional)

	configuration := openapiclient.NewConfiguration()
	apiClient := openapiclient.NewAPIClient(configuration)
	resp, r, err := apiClient.SpeakersAPI.ListSpeakers(context.Background()).Q(q).Page(page).PerPage(perPage).Fields(fields).Embed(embed).Locale(locale).IncludeEmpty(includeEmpty).Execute()
	if err != nil {
		fmt.Fprintf(os.Stderr, "Error when calling `SpeakersAPI.ListSpeakers``: %v\n", err)
		fmt.Fprintf(os.Stderr, "Full HTTP response: %v\n", r)
	}
	// response from `ListSpeakers`: ListSpeakers200Response
	fmt.Fprintf(os.Stdout, "Response from `SpeakersAPI.ListSpeakers`: %v\n", resp)
}
```

### Path Parameters



### Other Parameters

Other parameters are passed through a pointer to a apiListSpeakersRequest struct via the builder pattern


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **q** | **string** | Full-text query (minimum 3 searchable characters, maximum 500 characters including whitespace). | 
 **page** | **int64** | Page number. Search-mode requests (with q) are clamped to page 100; current_page in the response reflects the served page. | 
 **perPage** | **int64** |  | [default to 10]
 **fields** | **string** | Comma-separated attribute whitelist (e.g. &#x60;id,url&#x60;); id is always included. | 
 **embed** | **string** | Comma-separated associations to inline, such as &#x60;speakers,channels&#x60;. Add &#x60;download&#x60; on media and playlist details or on position-sorted playlist media pages for download metadata. In this mode, excluded media and playlist details return 404. Image URLs can point to the original file while a resized image is unavailable. | 
 **locale** | **string** | Response locale (ar or en) for localized labels and webpage URLs. Defaults to ar. | 
 **includeEmpty** | **bool** | Include speakers, channels, and playlists with no linked media. By default only records with media_count greater than zero are listed. | 

### Return type

[**ListSpeakers200Response**](ListSpeakers200Response.md)

### Authorization

No authorization required

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints)
[[Back to Model list]](../README.md#documentation-for-models)
[[Back to README]](../README.md)

