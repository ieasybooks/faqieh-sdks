# \MediaAPI

All URIs are relative to *https://faqieh.com/api/v1*

Method | HTTP request | Description
------------- | ------------- | -------------
[**GetMedium**](MediaAPI.md#GetMedium) | **Get** /media/{id} | Get a medium
[**ListMedia**](MediaAPI.md#ListMedia) | **Get** /media | List media



## GetMedium

> GetMedium200Response GetMedium(ctx, id).Fields(fields).Embed(embed).Locale(locale).Execute()

Get a medium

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
	fields := "fields_example" // string | Comma-separated attribute whitelist; `id` is always included. (optional)
	embed := "embed_example" // string | Comma-separated associations to inline (e.g. `speakers,channels`). (optional)
	locale := "locale_example" // string |  (optional)

	configuration := openapiclient.NewConfiguration()
	apiClient := openapiclient.NewAPIClient(configuration)
	resp, r, err := apiClient.MediaAPI.GetMedium(context.Background(), id).Fields(fields).Embed(embed).Locale(locale).Execute()
	if err != nil {
		fmt.Fprintf(os.Stderr, "Error when calling `MediaAPI.GetMedium``: %v\n", err)
		fmt.Fprintf(os.Stderr, "Full HTTP response: %v\n", r)
	}
	// response from `GetMedium`: GetMedium200Response
	fmt.Fprintf(os.Stdout, "Response from `MediaAPI.GetMedium`: %v\n", resp)
}
```

### Path Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
**ctx** | **context.Context** | context for authentication, logging, cancellation, deadlines, tracing, etc.
**id** | **int64** |  | 

### Other Parameters

Other parameters are passed through a pointer to a apiGetMediumRequest struct via the builder pattern


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------

 **fields** | **string** | Comma-separated attribute whitelist; &#x60;id&#x60; is always included. | 
 **embed** | **string** | Comma-separated associations to inline (e.g. &#x60;speakers,channels&#x60;). | 
 **locale** | **string** |  | 

### Return type

[**GetMedium200Response**](GetMedium200Response.md)

### Authorization

No authorization required

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints)
[[Back to Model list]](../README.md#documentation-for-models)
[[Back to README]](../README.md)


## ListMedia

> ListMedia200Response ListMedia(ctx).Q(q).Page(page).PerPage(perPage).Fields(fields).Embed(embed).Locale(locale).SpeakerId(speakerId).ChannelId(channelId).PlaylistId(playlistId).Execute()

List media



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
	page := int64(789) // int64 | Page number. Search-mode requests (with `q`) are clamped to page 100; `current_page` in the response reflects the served page. (optional)
	perPage := int64(789) // int64 |  (optional) (default to 10)
	fields := "fields_example" // string | Comma-separated attribute whitelist; `id` is always included. (optional)
	embed := "embed_example" // string | Comma-separated associations to inline (e.g. `speakers,channels`). (optional)
	locale := "locale_example" // string |  (optional)
	speakerId := int64(789) // int64 | Filter to media linked to this speaker. Takes precedence over `channel_id` and `playlist_id`. The selected (highest-priority) filter 404s on an unknown id; ignored lower-priority params are not validated. (optional)
	channelId := int64(789) // int64 | Filter to media linked to this channel. Takes precedence over `playlist_id`; ignored when `speaker_id` is present. (optional)
	playlistId := int64(789) // int64 | Filter to media linked to this playlist. Ignored when `speaker_id` or `channel_id` is present. (optional)

	configuration := openapiclient.NewConfiguration()
	apiClient := openapiclient.NewAPIClient(configuration)
	resp, r, err := apiClient.MediaAPI.ListMedia(context.Background()).Q(q).Page(page).PerPage(perPage).Fields(fields).Embed(embed).Locale(locale).SpeakerId(speakerId).ChannelId(channelId).PlaylistId(playlistId).Execute()
	if err != nil {
		fmt.Fprintf(os.Stderr, "Error when calling `MediaAPI.ListMedia``: %v\n", err)
		fmt.Fprintf(os.Stderr, "Full HTTP response: %v\n", r)
	}
	// response from `ListMedia`: ListMedia200Response
	fmt.Fprintf(os.Stdout, "Response from `MediaAPI.ListMedia`: %v\n", resp)
}
```

### Path Parameters



### Other Parameters

Other parameters are passed through a pointer to a apiListMediaRequest struct via the builder pattern


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **q** | **string** | Full-text query (minimum 3 searchable characters, maximum 500 characters including whitespace). | 
 **page** | **int64** | Page number. Search-mode requests (with &#x60;q&#x60;) are clamped to page 100; &#x60;current_page&#x60; in the response reflects the served page. | 
 **perPage** | **int64** |  | [default to 10]
 **fields** | **string** | Comma-separated attribute whitelist; &#x60;id&#x60; is always included. | 
 **embed** | **string** | Comma-separated associations to inline (e.g. &#x60;speakers,channels&#x60;). | 
 **locale** | **string** |  | 
 **speakerId** | **int64** | Filter to media linked to this speaker. Takes precedence over &#x60;channel_id&#x60; and &#x60;playlist_id&#x60;. The selected (highest-priority) filter 404s on an unknown id; ignored lower-priority params are not validated. | 
 **channelId** | **int64** | Filter to media linked to this channel. Takes precedence over &#x60;playlist_id&#x60;; ignored when &#x60;speaker_id&#x60; is present. | 
 **playlistId** | **int64** | Filter to media linked to this playlist. Ignored when &#x60;speaker_id&#x60; or &#x60;channel_id&#x60; is present. | 

### Return type

[**ListMedia200Response**](ListMedia200Response.md)

### Authorization

No authorization required

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints)
[[Back to Model list]](../README.md#documentation-for-models)
[[Back to README]](../README.md)

