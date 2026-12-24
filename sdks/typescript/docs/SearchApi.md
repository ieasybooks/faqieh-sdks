# SearchApi

All URIs are relative to *https://faqieh.com/api/v1*

| Method | HTTP request | Description |
|------------- | ------------- | -------------|
| [**search**](SearchApi.md#search) | **GET** /search | Cross-type search preview |



## search

> Search200Response search(q, types, page, speakerIds, channelIds, playlistIds, kinds, categories, publishedFrom, publishedTo, durationMin, durationMax, facets, locale)

Cross-type search preview

Searches speakers, channels, playlists, media, and transcript segments. Returns a page of up to 10 results for each requested type. Pass &#x60;page&#x60; to continue, following each section\&#39;s &#x60;next_page&#x60; until null. Restrict types with &#x60;?types&#x3D;&#x60;.  &#x60;speaker_ids[]&#x60;, &#x60;channel_ids[]&#x60;, &#x60;kinds[]&#x60;, and &#x60;categories[]&#x60; filter the &#x60;media&#x60;, &#x60;playlists&#x60;, and &#x60;transcripts&#x60; sections (&#x60;media&#x60; and &#x60;transcripts&#x60; match across the union of each medium\&#39;s playlists); &#x60;playlist_ids[]&#x60; filters &#x60;media&#x60; and &#x60;transcripts&#x60;. Values within one filter are ORed, filters are ANDed. &#x60;q&#x60; is always required (enum filters do not enable queryless browse here). The &#x60;speakers&#x60; and &#x60;channels&#x60; sections ignore them. Filter values are constraints, not resources: unknown, out-of-range, or non-public values match nothing instead of returning 404. Each filter accepts at most 100 values. Oversized selections are rejected before searching, without truncation.  &#x60;published_from&#x60; / &#x60;published_to&#x60; filter &#x60;media&#x60; and &#x60;transcripts&#x60; by their media publication date. Either inclusive UTC date boundary may be supplied. The other sections ignore them.  &#x60;duration_min&#x60; / &#x60;duration_max&#x60; filter &#x60;media&#x60; and &#x60;transcripts&#x60; by the full recording\&#39;s duration in whole seconds, with inclusive bounds. Either bound may be omitted. Recordings with unknown durations do not match an active range. The other sections ignore these parameters.  Discover filter ids via &#x60;/speakers?q&#x3D;&lt;term&gt;&amp;include_empty&#x3D;true&amp;fields&#x3D;id,name&#x60;, &#x60;/channels?q&#x3D;&lt;term&gt;&amp;include_empty&#x3D;true&amp;fields&#x3D;id,name&#x60;, and &#x60;/playlists?q&#x3D;&lt;term&gt;&amp;include_empty&#x3D;true&amp;fields&#x3D;id,title&#x60; (without &#x60;include_empty&#x3D;true&#x60; those endpoints hide zero-hour records that can still appear in facets), or pass &#x60;facets&#x3D;true&#x60; for counted options. Each filter\&#39;s facet options are constrained by the selections in the other filters, never its own — so alternatives within a filter stay visible. 

### Example

```ts
import {
  Configuration,
  SearchApi,
} from '@ieasybooks/faqieh';
import type { SearchRequest } from '@ieasybooks/faqieh';

async function example() {
  console.log("🚀 Testing @ieasybooks/faqieh SDK...");
  const api = new SearchApi();

  const body = {
    // string | Full-text query (minimum 3 searchable characters, maximum 500 characters including whitespace).
    q: q_example,
    // string | Comma-separated subset of speakers, channels, playlists, media, and transcripts (e.g. `media,transcripts`). Defaults to all. (optional)
    types: types_example,
    // Int64 | Page number. Search-mode requests (with q) are clamped to page 100; current_page in the response reflects the served page. (optional)
    page: 789,
    // Array<Int64> | Only return results linked to any of these speakers. (optional)
    speakerIds: ...,
    // Array<Int64> | Only return results linked to any of these channels. (optional)
    channelIds: ...,
    // Array<Int64> | Only return media and transcript results belonging to any of these playlists. The playlists section ignores it. (optional)
    playlistIds: ...,
    // Array<PlaylistKind> | Only return playlist, media, and transcript results matching any of these public playlist kinds (e.g. `course`); media and transcripts match across the union of each medium\'s playlists. The speakers and channels sections ignore it. (optional)
    kinds: ...,
    // Array<PlaylistCategory> | Only return playlist, media, and transcript results matching any of these public playlist subject categories (e.g. `fiqh_general`); media and transcripts match across the union of each medium\'s playlists. The speakers and channels sections ignore it. (optional)
    categories: ...,
    // string | Inclusive earliest media publication date, as a Gregorian `YYYY-MM-DD` UTC calendar date (years 0001-9999). Applies to media and transcripts. (optional)
    publishedFrom: 2013-10-20,
    // string | Inclusive latest media publication date, as a Gregorian `YYYY-MM-DD` UTC calendar date (years 0001-9999). Applies to media and transcripts. (optional)
    publishedTo: 2013-10-20,
    // Int64 | Inclusive minimum full recording duration in whole seconds. Applies to media and transcripts. Must be less than or equal to duration_max when both are supplied. (optional)
    durationMin: 789,
    // Int64 | Inclusive maximum full recording duration in whole seconds. Applies to media and transcripts. (optional)
    durationMax: 789,
    // boolean | Add per-filter facet options to each filterable section. Up to 50 options ordered by count. Transcript counts are approximate distinct-media counts selected from candidates ranked by matching-segment frequency. (optional)
    facets: true,
    // 'ar' | 'en' | Response locale (ar or en) for localized labels and webpage URLs. Defaults to ar. (optional)
    locale: locale_example,
  } satisfies SearchRequest;

  try {
    const data = await api.search(body);
    console.log(data);
  } catch (error) {
    console.error(error);
  }
}

// Run the test
example().catch(console.error);
```

### Parameters


| Name | Type | Description  | Notes |
|------------- | ------------- | ------------- | -------------|
| **q** | `string` | Full-text query (minimum 3 searchable characters, maximum 500 characters including whitespace). | [Defaults to `undefined`] |
| **types** | `string` | Comma-separated subset of speakers, channels, playlists, media, and transcripts (e.g. &#x60;media,transcripts&#x60;). Defaults to all. | [Optional] [Defaults to `undefined`] |
| **page** | `Int64` | Page number. Search-mode requests (with q) are clamped to page 100; current_page in the response reflects the served page. | [Optional] [Defaults to `undefined`] |
| **speakerIds** | `Array<Int64>` | Only return results linked to any of these speakers. | [Optional] |
| **channelIds** | `Array<Int64>` | Only return results linked to any of these channels. | [Optional] |
| **playlistIds** | `Array<Int64>` | Only return media and transcript results belonging to any of these playlists. The playlists section ignores it. | [Optional] |
| **kinds** | `Array<PlaylistKind>` | Only return playlist, media, and transcript results matching any of these public playlist kinds (e.g. &#x60;course&#x60;); media and transcripts match across the union of each medium\&#39;s playlists. The speakers and channels sections ignore it. | [Optional] |
| **categories** | `Array<PlaylistCategory>` | Only return playlist, media, and transcript results matching any of these public playlist subject categories (e.g. &#x60;fiqh_general&#x60;); media and transcripts match across the union of each medium\&#39;s playlists. The speakers and channels sections ignore it. | [Optional] |
| **publishedFrom** | `string` | Inclusive earliest media publication date, as a Gregorian &#x60;YYYY-MM-DD&#x60; UTC calendar date (years 0001-9999). Applies to media and transcripts. | [Optional] [Defaults to `undefined`] |
| **publishedTo** | `string` | Inclusive latest media publication date, as a Gregorian &#x60;YYYY-MM-DD&#x60; UTC calendar date (years 0001-9999). Applies to media and transcripts. | [Optional] [Defaults to `undefined`] |
| **durationMin** | `Int64` | Inclusive minimum full recording duration in whole seconds. Applies to media and transcripts. Must be less than or equal to duration_max when both are supplied. | [Optional] [Defaults to `undefined`] |
| **durationMax** | `Int64` | Inclusive maximum full recording duration in whole seconds. Applies to media and transcripts. | [Optional] [Defaults to `undefined`] |
| **facets** | `boolean` | Add per-filter facet options to each filterable section. Up to 50 options ordered by count. Transcript counts are approximate distinct-media counts selected from candidates ranked by matching-segment frequency. | [Optional] [Defaults to `undefined`] |
| **locale** | `ar`, `en` | Response locale (ar or en) for localized labels and webpage URLs. Defaults to ar. | [Optional] [Defaults to `undefined`] [Enum: ar, en] |

### Return type

[**Search200Response**](Search200Response.md)

### Authorization

No authorization required

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: `application/json`


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **200** | Search results grouped by type |  -  |
| **400** | Invalid request |  -  |
| **429** | Rate limit exceeded |  * Retry-After - Seconds to wait before retrying. <br>  |

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)

