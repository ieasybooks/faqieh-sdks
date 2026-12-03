# Faqieh.Api.SearchApi

All URIs are relative to *https://faqieh.com/api/v1*

| Method | HTTP request | Description |
|--------|--------------|-------------|
| [**Search**](SearchApi.md#search) | **GET** /search | Cross-type search preview |

<a id="search"></a>
# **Search**
> Search200Response Search (string q, string types = null, long page = null, List<long> speakerIds = null, List<long> channelIds = null, List<long> playlistIds = null, DateOnly publishedFrom = null, DateOnly publishedTo = null, long durationMin = null, long durationMax = null, bool facets = null, string locale = null)

Cross-type search preview

Searches speakers, channels, playlists, media, and transcript segments. Returns a page of up to 10 results for each requested type. Pass `page` to continue, following each section's `next_page` until null. Restrict types with `?types=`.  `speaker_ids[]` / `channel_ids[]` filter the `media`, `playlists`, and `transcripts` sections; `playlist_ids[]` filters `media` and `transcripts`. Ids within one filter are ORed, filters are ANDed. The `speakers` and `channels` sections ignore them. Filter ids are constraints, not resources: unknown or out-of-range ids match nothing instead of returning 404. Each filter accepts at most 100 IDs. Oversized selections are rejected before searching, without truncation.  `published_from` / `published_to` filter `media` and `transcripts` by their media publication date. Either inclusive UTC date boundary may be supplied. The other sections ignore them.  `duration_min` / `duration_max` filter `media` and `transcripts` by the full recording's duration in whole seconds, with inclusive bounds. Either bound may be omitted. Recordings with unknown durations do not match an active range. The other sections ignore these parameters.  Discover filter ids via `/speakers?q=<term>&include_empty=true&fields=id,name`, `/channels?q=<term>&include_empty=true&fields=id,name`, and `/playlists?q=<term>&include_empty=true&fields=id,title` (without `include_empty=true` those endpoints hide zero-hour records that can still appear in facets), or pass `facets=true` for counted options. Each filter's facet options are constrained by the selections in the other filters, never its own — so alternatives within a filter stay visible. 


### Parameters

| Name | Type | Description | Notes |
|------|------|-------------|-------|
| **q** | **string** | Full-text query (minimum 3 searchable characters, maximum 500 characters including whitespace). |  |
| **types** | **string** | Comma-separated subset of &#x60;speakers,channels,playlists,media,transcripts&#x60;. Defaults to all. | [optional]  |
| **page** | **long** | Page number. Search-mode requests (with &#x60;q&#x60;) are clamped to page 100; &#x60;current_page&#x60; in the response reflects the served page. | [optional]  |
| **speakerIds** | [**List&lt;long&gt;**](long.md) | Only return results linked to any of these speakers. | [optional]  |
| **channelIds** | [**List&lt;long&gt;**](long.md) | Only return results linked to any of these channels. | [optional]  |
| **playlistIds** | [**List&lt;long&gt;**](long.md) | Only return media and transcript results belonging to any of these playlists. The &#x60;playlists&#x60; section ignores it. | [optional]  |
| **publishedFrom** | **DateOnly** | Inclusive earliest media publication date, as a Gregorian &#x60;YYYY-MM-DD&#x60; UTC calendar date (years 0001-9999). Applies to media and transcripts. | [optional]  |
| **publishedTo** | **DateOnly** | Inclusive latest media publication date, as a Gregorian &#x60;YYYY-MM-DD&#x60; UTC calendar date (years 0001-9999). Applies to media and transcripts. | [optional]  |
| **durationMin** | **long** | Inclusive minimum full recording duration in whole seconds. Applies to media and transcripts. Must be less than or equal to duration_max when both are supplied. | [optional]  |
| **durationMax** | **long** | Inclusive maximum full recording duration in whole seconds. Applies to media and transcripts. | [optional]  |
| **facets** | **bool** | Add per-filter facet options to each filterable section. Up to 50 options ordered by count. Transcript counts are approximate distinct-media counts selected from candidates ranked by matching-segment frequency. | [optional]  |
| **locale** | **string** |  | [optional]  |

### Return type

[**Search200Response**](Search200Response.md)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **200** | Search results grouped by type |  -  |
| **400** | Invalid request |  -  |
| **429** | Rate limit exceeded |  * Retry-After - Seconds to wait before retrying. <br>  |

[[Back to top]](#) [[Back to API list]](../../README.md#documentation-for-api-endpoints) [[Back to Model list]](../../README.md#documentation-for-models) [[Back to README]](../../README.md)

