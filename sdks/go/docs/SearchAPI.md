# \SearchAPI

All URIs are relative to *https://faqieh.com/api/v1*

Method | HTTP request | Description
------------- | ------------- | -------------
[**Search**](SearchAPI.md#Search) | **Get** /search | Cross-type search preview



## Search

> Search200Response Search(ctx).Q(q).Types(types).Page(page).SpeakerIds(speakerIds).ChannelIds(channelIds).PlaylistIds(playlistIds).Kinds(kinds).Categories(categories).PublishedFrom(publishedFrom).PublishedTo(publishedTo).DurationMin(durationMin).DurationMax(durationMax).Facets(facets).Locale(locale).Execute()

Cross-type search preview



### Example

```go
package main

import (
	"context"
	"fmt"
	"os"
    "time"
	openapiclient "github.com/ieasybooks/faqieh-sdks"
)

func main() {
	q := "q_example" // string | Full-text query (minimum 3 searchable characters, maximum 500 characters including whitespace).
	types := "types_example" // string | Comma-separated subset of speakers, channels, playlists, media, and transcripts (e.g. `media,transcripts`). Defaults to all. (optional)
	page := int64(789) // int64 | Page number. Search-mode requests (with q) are clamped to page 100; current_page in the response reflects the served page. (optional)
	speakerIds := []int64{int64(123)} // []int64 | Only return results linked to any of these speakers. (optional)
	channelIds := []int64{int64(123)} // []int64 | Only return results linked to any of these channels. (optional)
	playlistIds := []int64{int64(123)} // []int64 | Only return media and transcript results belonging to any of these playlists. The playlists section ignores it. (optional)
	kinds := []openapiclient.PlaylistKind{openapiclient.PlaylistKind("course")} // []PlaylistKind | Only return playlist, media, and transcript results matching any of these public playlist kinds (e.g. `course`); media and transcripts match across the union of each medium's playlists. The speakers and channels sections ignore it. (optional)
	categories := []openapiclient.PlaylistCategory{openapiclient.PlaylistCategory("aqeedah")} // []PlaylistCategory | Only return playlist, media, and transcript results matching any of these public playlist subject categories (e.g. `fiqh_general`); media and transcripts match across the union of each medium's playlists. The speakers and channels sections ignore it. (optional)
	publishedFrom := time.Now() // string | Inclusive earliest media publication date, as a Gregorian `YYYY-MM-DD` UTC calendar date (years 0001-9999). Applies to media and transcripts. (optional)
	publishedTo := time.Now() // string | Inclusive latest media publication date, as a Gregorian `YYYY-MM-DD` UTC calendar date (years 0001-9999). Applies to media and transcripts. (optional)
	durationMin := int64(789) // int64 | Inclusive minimum full recording duration in whole seconds. Applies to media and transcripts. Must be less than or equal to duration_max when both are supplied. (optional)
	durationMax := int64(789) // int64 | Inclusive maximum full recording duration in whole seconds. Applies to media and transcripts. (optional)
	facets := true // bool | Add per-filter facet options to each filterable section. Up to 50 options ordered by count. Transcript counts are approximate distinct-media counts selected from candidates ranked by matching-segment frequency. (optional)
	locale := "locale_example" // string | Response locale (ar or en) for localized labels and webpage URLs. Defaults to ar. (optional)

	configuration := openapiclient.NewConfiguration()
	apiClient := openapiclient.NewAPIClient(configuration)
	resp, r, err := apiClient.SearchAPI.Search(context.Background()).Q(q).Types(types).Page(page).SpeakerIds(speakerIds).ChannelIds(channelIds).PlaylistIds(playlistIds).Kinds(kinds).Categories(categories).PublishedFrom(publishedFrom).PublishedTo(publishedTo).DurationMin(durationMin).DurationMax(durationMax).Facets(facets).Locale(locale).Execute()
	if err != nil {
		fmt.Fprintf(os.Stderr, "Error when calling `SearchAPI.Search``: %v\n", err)
		fmt.Fprintf(os.Stderr, "Full HTTP response: %v\n", r)
	}
	// response from `Search`: Search200Response
	fmt.Fprintf(os.Stdout, "Response from `SearchAPI.Search`: %v\n", resp)
}
```

### Path Parameters



### Other Parameters

Other parameters are passed through a pointer to a apiSearchRequest struct via the builder pattern


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **q** | **string** | Full-text query (minimum 3 searchable characters, maximum 500 characters including whitespace). | 
 **types** | **string** | Comma-separated subset of speakers, channels, playlists, media, and transcripts (e.g. &#x60;media,transcripts&#x60;). Defaults to all. | 
 **page** | **int64** | Page number. Search-mode requests (with q) are clamped to page 100; current_page in the response reflects the served page. | 
 **speakerIds** | **[]int64** | Only return results linked to any of these speakers. | 
 **channelIds** | **[]int64** | Only return results linked to any of these channels. | 
 **playlistIds** | **[]int64** | Only return media and transcript results belonging to any of these playlists. The playlists section ignores it. | 
 **kinds** | [**[]PlaylistKind**](PlaylistKind.md) | Only return playlist, media, and transcript results matching any of these public playlist kinds (e.g. &#x60;course&#x60;); media and transcripts match across the union of each medium&#39;s playlists. The speakers and channels sections ignore it. | 
 **categories** | [**[]PlaylistCategory**](PlaylistCategory.md) | Only return playlist, media, and transcript results matching any of these public playlist subject categories (e.g. &#x60;fiqh_general&#x60;); media and transcripts match across the union of each medium&#39;s playlists. The speakers and channels sections ignore it. | 
 **publishedFrom** | **string** | Inclusive earliest media publication date, as a Gregorian &#x60;YYYY-MM-DD&#x60; UTC calendar date (years 0001-9999). Applies to media and transcripts. | 
 **publishedTo** | **string** | Inclusive latest media publication date, as a Gregorian &#x60;YYYY-MM-DD&#x60; UTC calendar date (years 0001-9999). Applies to media and transcripts. | 
 **durationMin** | **int64** | Inclusive minimum full recording duration in whole seconds. Applies to media and transcripts. Must be less than or equal to duration_max when both are supplied. | 
 **durationMax** | **int64** | Inclusive maximum full recording duration in whole seconds. Applies to media and transcripts. | 
 **facets** | **bool** | Add per-filter facet options to each filterable section. Up to 50 options ordered by count. Transcript counts are approximate distinct-media counts selected from candidates ranked by matching-segment frequency. | 
 **locale** | **string** | Response locale (ar or en) for localized labels and webpage URLs. Defaults to ar. | 

### Return type

[**Search200Response**](Search200Response.md)

### Authorization

No authorization required

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints)
[[Back to Model list]](../README.md#documentation-for-models)
[[Back to README]](../README.md)

