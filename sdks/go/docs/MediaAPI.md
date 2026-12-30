# \MediaAPI

All URIs are relative to *https://faqieh.com/api/v1*

Method | HTTP request | Description
------------- | ------------- | -------------
[**GetMedium**](MediaAPI.md#GetMedium) | **Get** /media/{id} | Get a medium
[**ListMedia**](MediaAPI.md#ListMedia) | **Get** /media | List media



## GetMedium

> GetMedium200Response GetMedium(ctx, id).Refresh(refresh).Fields(fields).Embed(embed).Locale(locale).Execute()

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
	refresh := int64(789) // int64 | Set to 1 with embed=download for background synchronization to use a separate rate limit. (optional)
	fields := "fields_example" // string | Comma-separated attribute whitelist (e.g. `id,url`); id is always included. (optional)
	embed := "embed_example" // string | Comma-separated associations to inline, such as `speakers,channels`. Add `download` on media and playlist details or on position-sorted playlist media pages for download metadata. In this mode, excluded media and playlist details return 404. Image URLs can point to the original file while a resized image is unavailable. (optional)
	locale := "locale_example" // string | Response locale (ar or en) for localized labels and webpage URLs. Defaults to ar. (optional)

	configuration := openapiclient.NewConfiguration()
	apiClient := openapiclient.NewAPIClient(configuration)
	resp, r, err := apiClient.MediaAPI.GetMedium(context.Background(), id).Refresh(refresh).Fields(fields).Embed(embed).Locale(locale).Execute()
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

 **refresh** | **int64** | Set to 1 with embed&#x3D;download for background synchronization to use a separate rate limit. | 
 **fields** | **string** | Comma-separated attribute whitelist (e.g. &#x60;id,url&#x60;); id is always included. | 
 **embed** | **string** | Comma-separated associations to inline, such as &#x60;speakers,channels&#x60;. Add &#x60;download&#x60; on media and playlist details or on position-sorted playlist media pages for download metadata. In this mode, excluded media and playlist details return 404. Image URLs can point to the original file while a resized image is unavailable. | 
 **locale** | **string** | Response locale (ar or en) for localized labels and webpage URLs. Defaults to ar. | 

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

> ListMedia200Response ListMedia(ctx).Refresh(refresh).Sort(sort).Q(q).Page(page).PerPage(perPage).Fields(fields).Embed(embed).Locale(locale).SpeakerId(speakerId).ChannelId(channelId).PlaylistId(playlistId).Kind(kind).Category(category).Execute()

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
	refresh := int64(789) // int64 | Set to 1 with embed=download for background synchronization to use a separate rate limit. (optional)
	sort := "sort_example" // string | With embed=download, order by playlist position, nulls last, then media ID. (optional)
	q := "q_example" // string | Full-text query (minimum 3 searchable characters, maximum 500 characters including whitespace). (optional)
	page := int64(789) // int64 | Page number. Search-mode requests (with q) are clamped to page 100; current_page in the response reflects the served page. (optional)
	perPage := int64(789) // int64 |  (optional) (default to 10)
	fields := "fields_example" // string | Comma-separated attribute whitelist (e.g. `id,url`); id is always included. (optional)
	embed := "embed_example" // string | Comma-separated associations to inline, such as `speakers,channels`. Add `download` on media and playlist details or on position-sorted playlist media pages for download metadata. In this mode, excluded media and playlist details return 404. Image URLs can point to the original file while a resized image is unavailable. (optional)
	locale := "locale_example" // string | Response locale (ar or en) for localized labels and webpage URLs. Defaults to ar. (optional)
	speakerId := int64(789) // int64 | Filter to media linked to this speaker. Takes precedence over channel_id and playlist_id. The selected (highest-priority) filter 404s on an unknown id; ignored lower-priority params are not validated. (optional)
	channelId := int64(789) // int64 | Filter to media linked to this channel. Takes precedence over playlist_id; ignored when speaker_id is present. (optional)
	playlistId := int64(789) // int64 | Filter to media linked to this playlist. Ignored when speaker_id or channel_id is present. (optional)
	kind := openapiclient.PlaylistKind("course") // PlaylistKind | Filter to media belonging to at least one playlist with this public kind (e.g. `course`). Can be combined with category and an owner filter. (optional)
	category := openapiclient.PlaylistCategory("aqeedah") // PlaylistCategory | Filter to media belonging to at least one playlist with this public subject category (e.g. `fiqh_general`). Can be combined with kind and an owner filter. (optional)

	configuration := openapiclient.NewConfiguration()
	apiClient := openapiclient.NewAPIClient(configuration)
	resp, r, err := apiClient.MediaAPI.ListMedia(context.Background()).Refresh(refresh).Sort(sort).Q(q).Page(page).PerPage(perPage).Fields(fields).Embed(embed).Locale(locale).SpeakerId(speakerId).ChannelId(channelId).PlaylistId(playlistId).Kind(kind).Category(category).Execute()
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
 **refresh** | **int64** | Set to 1 with embed&#x3D;download for background synchronization to use a separate rate limit. | 
 **sort** | **string** | With embed&#x3D;download, order by playlist position, nulls last, then media ID. | 
 **q** | **string** | Full-text query (minimum 3 searchable characters, maximum 500 characters including whitespace). | 
 **page** | **int64** | Page number. Search-mode requests (with q) are clamped to page 100; current_page in the response reflects the served page. | 
 **perPage** | **int64** |  | [default to 10]
 **fields** | **string** | Comma-separated attribute whitelist (e.g. &#x60;id,url&#x60;); id is always included. | 
 **embed** | **string** | Comma-separated associations to inline, such as &#x60;speakers,channels&#x60;. Add &#x60;download&#x60; on media and playlist details or on position-sorted playlist media pages for download metadata. In this mode, excluded media and playlist details return 404. Image URLs can point to the original file while a resized image is unavailable. | 
 **locale** | **string** | Response locale (ar or en) for localized labels and webpage URLs. Defaults to ar. | 
 **speakerId** | **int64** | Filter to media linked to this speaker. Takes precedence over channel_id and playlist_id. The selected (highest-priority) filter 404s on an unknown id; ignored lower-priority params are not validated. | 
 **channelId** | **int64** | Filter to media linked to this channel. Takes precedence over playlist_id; ignored when speaker_id is present. | 
 **playlistId** | **int64** | Filter to media linked to this playlist. Ignored when speaker_id or channel_id is present. | 
 **kind** | [**PlaylistKind**](PlaylistKind.md) | Filter to media belonging to at least one playlist with this public kind (e.g. &#x60;course&#x60;). Can be combined with category and an owner filter. | 
 **category** | [**PlaylistCategory**](PlaylistCategory.md) | Filter to media belonging to at least one playlist with this public subject category (e.g. &#x60;fiqh_general&#x60;). Can be combined with kind and an owner filter. | 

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

