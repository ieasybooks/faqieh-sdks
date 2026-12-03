# \PlaylistsAPI

All URIs are relative to *https://faqieh.com/api/v1*

Method | HTTP request | Description
------------- | ------------- | -------------
[**GetPlaylist**](PlaylistsAPI.md#GetPlaylist) | **Get** /playlists/{id} | Get a playlist
[**ListPlaylists**](PlaylistsAPI.md#ListPlaylists) | **Get** /playlists | List playlists



## GetPlaylist

> GetPlaylist200Response GetPlaylist(ctx, id).Fields(fields).Embed(embed).Locale(locale).Execute()

Get a playlist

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
	resp, r, err := apiClient.PlaylistsAPI.GetPlaylist(context.Background(), id).Fields(fields).Embed(embed).Locale(locale).Execute()
	if err != nil {
		fmt.Fprintf(os.Stderr, "Error when calling `PlaylistsAPI.GetPlaylist``: %v\n", err)
		fmt.Fprintf(os.Stderr, "Full HTTP response: %v\n", r)
	}
	// response from `GetPlaylist`: GetPlaylist200Response
	fmt.Fprintf(os.Stdout, "Response from `PlaylistsAPI.GetPlaylist`: %v\n", resp)
}
```

### Path Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
**ctx** | **context.Context** | context for authentication, logging, cancellation, deadlines, tracing, etc.
**id** | **int64** |  | 

### Other Parameters

Other parameters are passed through a pointer to a apiGetPlaylistRequest struct via the builder pattern


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------

 **fields** | **string** | Comma-separated attribute whitelist; &#x60;id&#x60; is always included. | 
 **embed** | **string** | Comma-separated associations to inline (e.g. &#x60;speakers,channels&#x60;). | 
 **locale** | **string** |  | 

### Return type

[**GetPlaylist200Response**](GetPlaylist200Response.md)

### Authorization

No authorization required

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints)
[[Back to Model list]](../README.md#documentation-for-models)
[[Back to README]](../README.md)


## ListPlaylists

> ListPlaylists200Response ListPlaylists(ctx).Q(q).Page(page).PerPage(perPage).Fields(fields).Embed(embed).Locale(locale).IncludeEmpty(includeEmpty).SpeakerId(speakerId).ChannelId(channelId).Execute()

List playlists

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
	includeEmpty := true // bool | Include speakers, channels, and playlists with no linked media. By default only records with media_count greater than zero are listed. (optional)
	speakerId := int64(789) // int64 | Filter to playlists linked to this speaker. Takes precedence over `channel_id`; an unknown id returns 404. (optional)
	channelId := int64(789) // int64 | Filter to playlists linked to this channel. Ignored when `speaker_id` is present; an unknown id returns 404. (optional)

	configuration := openapiclient.NewConfiguration()
	apiClient := openapiclient.NewAPIClient(configuration)
	resp, r, err := apiClient.PlaylistsAPI.ListPlaylists(context.Background()).Q(q).Page(page).PerPage(perPage).Fields(fields).Embed(embed).Locale(locale).IncludeEmpty(includeEmpty).SpeakerId(speakerId).ChannelId(channelId).Execute()
	if err != nil {
		fmt.Fprintf(os.Stderr, "Error when calling `PlaylistsAPI.ListPlaylists``: %v\n", err)
		fmt.Fprintf(os.Stderr, "Full HTTP response: %v\n", r)
	}
	// response from `ListPlaylists`: ListPlaylists200Response
	fmt.Fprintf(os.Stdout, "Response from `PlaylistsAPI.ListPlaylists`: %v\n", resp)
}
```

### Path Parameters



### Other Parameters

Other parameters are passed through a pointer to a apiListPlaylistsRequest struct via the builder pattern


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **q** | **string** | Full-text query (minimum 3 searchable characters, maximum 500 characters including whitespace). | 
 **page** | **int64** | Page number. Search-mode requests (with &#x60;q&#x60;) are clamped to page 100; &#x60;current_page&#x60; in the response reflects the served page. | 
 **perPage** | **int64** |  | [default to 10]
 **fields** | **string** | Comma-separated attribute whitelist; &#x60;id&#x60; is always included. | 
 **embed** | **string** | Comma-separated associations to inline (e.g. &#x60;speakers,channels&#x60;). | 
 **locale** | **string** |  | 
 **includeEmpty** | **bool** | Include speakers, channels, and playlists with no linked media. By default only records with media_count greater than zero are listed. | 
 **speakerId** | **int64** | Filter to playlists linked to this speaker. Takes precedence over &#x60;channel_id&#x60;; an unknown id returns 404. | 
 **channelId** | **int64** | Filter to playlists linked to this channel. Ignored when &#x60;speaker_id&#x60; is present; an unknown id returns 404. | 

### Return type

[**ListPlaylists200Response**](ListPlaylists200Response.md)

### Authorization

No authorization required

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints)
[[Back to Model list]](../README.md#documentation-for-models)
[[Back to README]](../README.md)

