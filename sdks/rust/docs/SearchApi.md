# \SearchApi

All URIs are relative to *https://faqieh.com/api/v1*

Method | HTTP request | Description
------------- | ------------- | -------------
[**search**](SearchApi.md#search) | **GET** /search | Cross-type search preview



## search

> models::Search200Response search(q, types, page, speaker_ids_left_square_bracket_right_square_bracket, channel_ids_left_square_bracket_right_square_bracket, playlist_ids_left_square_bracket_right_square_bracket, published_from, published_to, duration_min, duration_max, facets, locale)
Cross-type search preview

Searches speakers, channels, playlists, media, and transcript segments. Returns a page of up to 10 results for each requested type. Pass `page` to continue, following each section's `next_page` until null. Restrict types with `?types=`.  `speaker_ids[]` / `channel_ids[]` filter the `media`, `playlists`, and `transcripts` sections; `playlist_ids[]` filters `media` and `transcripts`. Ids within one filter are ORed, filters are ANDed. The `speakers` and `channels` sections ignore them. Filter ids are constraints, not resources: unknown or out-of-range ids match nothing instead of returning 404. Each filter accepts at most 100 IDs. Oversized selections are rejected before searching, without truncation.  `published_from` / `published_to` filter `media` and `transcripts` by their media publication date. Either inclusive UTC date boundary may be supplied. The other sections ignore them.  `duration_min` / `duration_max` filter `media` and `transcripts` by the full recording's duration in whole seconds, with inclusive bounds. Either bound may be omitted. Recordings with unknown durations do not match an active range. The other sections ignore these parameters.  Discover filter ids via `/speakers?q=<term>&include_empty=true&fields=id,name`, `/channels?q=<term>&include_empty=true&fields=id,name`, and `/playlists?q=<term>&include_empty=true&fields=id,title` (without `include_empty=true` those endpoints hide zero-hour records that can still appear in facets), or pass `facets=true` for counted options. Each filter's facet options are constrained by the selections in the other filters, never its own — so alternatives within a filter stay visible. 

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**q** | **String** | Full-text query (minimum 3 searchable characters, maximum 500 characters including whitespace). | [required] |
**types** | Option<**String**> | Comma-separated subset of `speakers,channels,playlists,media,transcripts`. Defaults to all. |  |
**page** | Option<**i64**> | Page number. Search-mode requests (with `q`) are clamped to page 100; `current_page` in the response reflects the served page. |  |
**speaker_ids_left_square_bracket_right_square_bracket** | Option<[**Vec<i64>**](I64.md)> | Only return results linked to any of these speakers. |  |
**channel_ids_left_square_bracket_right_square_bracket** | Option<[**Vec<i64>**](I64.md)> | Only return results linked to any of these channels. |  |
**playlist_ids_left_square_bracket_right_square_bracket** | Option<[**Vec<i64>**](I64.md)> | Only return media and transcript results belonging to any of these playlists. The `playlists` section ignores it. |  |
**published_from** | Option<**chrono::NaiveDate**> | Inclusive earliest media publication date, as a Gregorian `YYYY-MM-DD` UTC calendar date (years 0001-9999). Applies to media and transcripts. |  |
**published_to** | Option<**chrono::NaiveDate**> | Inclusive latest media publication date, as a Gregorian `YYYY-MM-DD` UTC calendar date (years 0001-9999). Applies to media and transcripts. |  |
**duration_min** | Option<**i64**> | Inclusive minimum full recording duration in whole seconds. Applies to media and transcripts. Must be less than or equal to duration_max when both are supplied. |  |
**duration_max** | Option<**i64**> | Inclusive maximum full recording duration in whole seconds. Applies to media and transcripts. |  |
**facets** | Option<**bool**> | Add per-filter facet options to each filterable section. Up to 50 options ordered by count. Transcript counts are approximate distinct-media counts selected from candidates ranked by matching-segment frequency. |  |
**locale** | Option<**String**> |  |  |

### Return type

[**models::Search200Response**](search_200_response.md)

### Authorization

No authorization required

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

