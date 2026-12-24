# Faqieh::SearchApi

All URIs are relative to *https://faqieh.com/api/v1*

| Method | HTTP request | Description |
| ------ | ------------ | ----------- |
| [**search**](SearchApi.md#search) | **GET** /search | Cross-type search preview |


## search

> <Search200Response> search(q, opts)

Cross-type search preview

Searches speakers, channels, playlists, media, and transcript segments. Returns a page of up to 10 results for each requested type. Pass `page` to continue, following each section's `next_page` until null. Restrict types with `?types=`.  `speaker_ids[]`, `channel_ids[]`, `kinds[]`, and `categories[]` filter the `media`, `playlists`, and `transcripts` sections (`media` and `transcripts` match across the union of each medium's playlists); `playlist_ids[]` filters `media` and `transcripts`. Values within one filter are ORed, filters are ANDed. `q` is always required (enum filters do not enable queryless browse here). The `speakers` and `channels` sections ignore them. Filter values are constraints, not resources: unknown, out-of-range, or non-public values match nothing instead of returning 404. Each filter accepts at most 100 values. Oversized selections are rejected before searching, without truncation.  `published_from` / `published_to` filter `media` and `transcripts` by their media publication date. Either inclusive UTC date boundary may be supplied. The other sections ignore them.  `duration_min` / `duration_max` filter `media` and `transcripts` by the full recording's duration in whole seconds, with inclusive bounds. Either bound may be omitted. Recordings with unknown durations do not match an active range. The other sections ignore these parameters.  Discover filter ids via `/speakers?q=<term>&include_empty=true&fields=id,name`, `/channels?q=<term>&include_empty=true&fields=id,name`, and `/playlists?q=<term>&include_empty=true&fields=id,title` (without `include_empty=true` those endpoints hide zero-hour records that can still appear in facets), or pass `facets=true` for counted options. Each filter's facet options are constrained by the selections in the other filters, never its own — so alternatives within a filter stay visible. 

### Examples

```ruby
require 'time'
require 'faqieh'

api_instance = Faqieh::SearchApi.new
q = 'q_example' # String | Full-text query (minimum 3 searchable characters, maximum 500 characters including whitespace).
opts = {
  types: 'types_example', # String | Comma-separated subset of speakers, channels, playlists, media, and transcripts (e.g. `media,transcripts`). Defaults to all.
  page: 789, # Integer | Page number. Search-mode requests (with q) are clamped to page 100; current_page in the response reflects the served page.
  speaker_ids: [3.56], # Array<Integer> | Only return results linked to any of these speakers.
  channel_ids: [3.56], # Array<Integer> | Only return results linked to any of these channels.
  playlist_ids: [3.56], # Array<Integer> | Only return media and transcript results belonging to any of these playlists. The playlists section ignores it.
  kinds: [Faqieh::PlaylistKind::COURSE], # Array<PlaylistKind> | Only return playlist, media, and transcript results matching any of these public playlist kinds (e.g. `course`); media and transcripts match across the union of each medium's playlists. The speakers and channels sections ignore it.
  categories: [Faqieh::PlaylistCategory::AQEEDAH], # Array<PlaylistCategory> | Only return playlist, media, and transcript results matching any of these public playlist subject categories (e.g. `fiqh_general`); media and transcripts match across the union of each medium's playlists. The speakers and channels sections ignore it.
  published_from: Date.parse('2013-10-20'), # Date | Inclusive earliest media publication date, as a Gregorian `YYYY-MM-DD` UTC calendar date (years 0001-9999). Applies to media and transcripts.
  published_to: Date.parse('2013-10-20'), # Date | Inclusive latest media publication date, as a Gregorian `YYYY-MM-DD` UTC calendar date (years 0001-9999). Applies to media and transcripts.
  duration_min: 789, # Integer | Inclusive minimum full recording duration in whole seconds. Applies to media and transcripts. Must be less than or equal to duration_max when both are supplied.
  duration_max: 789, # Integer | Inclusive maximum full recording duration in whole seconds. Applies to media and transcripts.
  facets: true, # Boolean | Add per-filter facet options to each filterable section. Up to 50 options ordered by count. Transcript counts are approximate distinct-media counts selected from candidates ranked by matching-segment frequency.
  locale: 'ar' # String | Response locale (ar or en) for localized labels and webpage URLs. Defaults to ar.
}

begin
  # Cross-type search preview
  result = api_instance.search(q, opts)
  p result
rescue Faqieh::ApiError => e
  puts "Error when calling SearchApi->search: #{e}"
end
```

#### Using the search_with_http_info variant

This returns an Array which contains the response data, status code and headers.

> <Array(<Search200Response>, Integer, Hash)> search_with_http_info(q, opts)

```ruby
begin
  # Cross-type search preview
  data, status_code, headers = api_instance.search_with_http_info(q, opts)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => <Search200Response>
rescue Faqieh::ApiError => e
  puts "Error when calling SearchApi->search_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **q** | **String** | Full-text query (minimum 3 searchable characters, maximum 500 characters including whitespace). |  |
| **types** | **String** | Comma-separated subset of speakers, channels, playlists, media, and transcripts (e.g. &#x60;media,transcripts&#x60;). Defaults to all. | [optional] |
| **page** | **Integer** | Page number. Search-mode requests (with q) are clamped to page 100; current_page in the response reflects the served page. | [optional] |
| **speaker_ids** | [**Array&lt;Integer&gt;**](Integer.md) | Only return results linked to any of these speakers. | [optional] |
| **channel_ids** | [**Array&lt;Integer&gt;**](Integer.md) | Only return results linked to any of these channels. | [optional] |
| **playlist_ids** | [**Array&lt;Integer&gt;**](Integer.md) | Only return media and transcript results belonging to any of these playlists. The playlists section ignores it. | [optional] |
| **kinds** | [**Array&lt;PlaylistKind&gt;**](PlaylistKind.md) | Only return playlist, media, and transcript results matching any of these public playlist kinds (e.g. &#x60;course&#x60;); media and transcripts match across the union of each medium&#39;s playlists. The speakers and channels sections ignore it. | [optional] |
| **categories** | [**Array&lt;PlaylistCategory&gt;**](PlaylistCategory.md) | Only return playlist, media, and transcript results matching any of these public playlist subject categories (e.g. &#x60;fiqh_general&#x60;); media and transcripts match across the union of each medium&#39;s playlists. The speakers and channels sections ignore it. | [optional] |
| **published_from** | **Date** | Inclusive earliest media publication date, as a Gregorian &#x60;YYYY-MM-DD&#x60; UTC calendar date (years 0001-9999). Applies to media and transcripts. | [optional] |
| **published_to** | **Date** | Inclusive latest media publication date, as a Gregorian &#x60;YYYY-MM-DD&#x60; UTC calendar date (years 0001-9999). Applies to media and transcripts. | [optional] |
| **duration_min** | **Integer** | Inclusive minimum full recording duration in whole seconds. Applies to media and transcripts. Must be less than or equal to duration_max when both are supplied. | [optional] |
| **duration_max** | **Integer** | Inclusive maximum full recording duration in whole seconds. Applies to media and transcripts. | [optional] |
| **facets** | **Boolean** | Add per-filter facet options to each filterable section. Up to 50 options ordered by count. Transcript counts are approximate distinct-media counts selected from candidates ranked by matching-segment frequency. | [optional] |
| **locale** | **String** | Response locale (ar or en) for localized labels and webpage URLs. Defaults to ar. | [optional] |

### Return type

[**Search200Response**](Search200Response.md)

### Authorization

No authorization required

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

