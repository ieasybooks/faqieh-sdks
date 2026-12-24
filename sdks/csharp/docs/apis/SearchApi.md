# Faqieh.Api.SearchApi

All URIs are relative to *https://faqieh.com/api/v1*

| Method | HTTP request | Description |
|--------|--------------|-------------|
| [**Search**](SearchApi.md#search) | **GET** /search | Cross-type search preview |

<a id="search"></a>
# **Search**
> Search200Response Search (string q, string types = null, long page = null, List<long> speakerIds = null, List<long> channelIds = null, List<long> playlistIds = null, List<PlaylistKind> kinds = null, List<PlaylistCategory> categories = null, DateOnly publishedFrom = null, DateOnly publishedTo = null, long durationMin = null, long durationMax = null, bool facets = null, string locale = null)

Cross-type search preview

Searches speakers, channels, playlists, media, and transcript segments. Returns a page of up to 10 results for each requested type. Pass `page` to continue, following each section's `next_page` until null. Restrict types with `?types=`.  `speaker_ids[]`, `channel_ids[]`, `kinds[]`, and `categories[]` filter the `media`, `playlists`, and `transcripts` sections (`media` and `transcripts` match across the union of each medium's playlists); `playlist_ids[]` filters `media` and `transcripts`. Values within one filter are ORed, filters are ANDed. `q` is always required (enum filters do not enable queryless browse here). The `speakers` and `channels` sections ignore them. Filter values are constraints, not resources: unknown, out-of-range, or non-public values match nothing instead of returning 404. Each filter accepts at most 100 values. Oversized selections are rejected before searching, without truncation.  `published_from` / `published_to` filter `media` and `transcripts` by their media publication date. Either inclusive UTC date boundary may be supplied. The other sections ignore them.  `duration_min` / `duration_max` filter `media` and `transcripts` by the full recording's duration in whole seconds, with inclusive bounds. Either bound may be omitted. Recordings with unknown durations do not match an active range. The other sections ignore these parameters.  Discover filter ids via `/speakers?q=<term>&include_empty=true&fields=id,name`, `/channels?q=<term>&include_empty=true&fields=id,name`, and `/playlists?q=<term>&include_empty=true&fields=id,title` (without `include_empty=true` those endpoints hide zero-hour records that can still appear in facets), or pass `facets=true` for counted options. Each filter's facet options are constrained by the selections in the other filters, never its own — so alternatives within a filter stay visible. 


### Parameters

| Name | Type | Description | Notes |
|------|------|-------------|-------|
| **q** | **string** | Full-text query (minimum 3 searchable characters, maximum 500 characters including whitespace). |  |
| **types** | **string** | Comma-separated subset of speakers, channels, playlists, media, and transcripts (e.g. &#x60;media,transcripts&#x60;). Defaults to all. | [optional]  |
| **page** | **long** | Page number. Search-mode requests (with q) are clamped to page 100; current_page in the response reflects the served page. | [optional]  |
| **speakerIds** | [**List&lt;long&gt;**](long.md) | Only return results linked to any of these speakers. | [optional]  |
| **channelIds** | [**List&lt;long&gt;**](long.md) | Only return results linked to any of these channels. | [optional]  |
| **playlistIds** | [**List&lt;long&gt;**](long.md) | Only return media and transcript results belonging to any of these playlists. The playlists section ignores it. | [optional]  |
| **kinds** | [**List&lt;PlaylistKind&gt;**](PlaylistKind.md) | Only return playlist, media, and transcript results matching any of these public playlist kinds (e.g. &#x60;course&#x60;); media and transcripts match across the union of each medium&#39;s playlists. The speakers and channels sections ignore it. | [optional]  |
| **categories** | [**List&lt;PlaylistCategory&gt;**](PlaylistCategory.md) | Only return playlist, media, and transcript results matching any of these public playlist subject categories (e.g. &#x60;fiqh_general&#x60;); media and transcripts match across the union of each medium&#39;s playlists. The speakers and channels sections ignore it. | [optional]  |
| **publishedFrom** | **DateOnly** | Inclusive earliest media publication date, as a Gregorian &#x60;YYYY-MM-DD&#x60; UTC calendar date (years 0001-9999). Applies to media and transcripts. | [optional]  |
| **publishedTo** | **DateOnly** | Inclusive latest media publication date, as a Gregorian &#x60;YYYY-MM-DD&#x60; UTC calendar date (years 0001-9999). Applies to media and transcripts. | [optional]  |
| **durationMin** | **long** | Inclusive minimum full recording duration in whole seconds. Applies to media and transcripts. Must be less than or equal to duration_max when both are supplied. | [optional]  |
| **durationMax** | **long** | Inclusive maximum full recording duration in whole seconds. Applies to media and transcripts. | [optional]  |
| **facets** | **bool** | Add per-filter facet options to each filterable section. Up to 50 options ordered by count. Transcript counts are approximate distinct-media counts selected from candidates ranked by matching-segment frequency. | [optional]  |
| **locale** | **string** | Response locale (ar or en) for localized labels and webpage URLs. Defaults to ar. | [optional]  |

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

