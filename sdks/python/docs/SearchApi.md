# faqieh.SearchApi

All URIs are relative to *https://faqieh.com/api/v1*

Method | HTTP request | Description
------------- | ------------- | -------------
[**search**](SearchApi.md#search) | **GET** /search | Cross-type search preview


# **search**
> Search200Response search(q, types=types, page=page, speaker_ids=speaker_ids, channel_ids=channel_ids, playlist_ids=playlist_ids, kinds=kinds, categories=categories, published_from=published_from, published_to=published_to, duration_min=duration_min, duration_max=duration_max, facets=facets, locale=locale)

Cross-type search preview

Searches speakers, channels, playlists, media, and transcript segments.
Returns a page of up to 10 results for each requested type. Pass `page`
to continue, following each section's `next_page` until null.
Restrict types with `?types=`.

`speaker_ids[]`, `channel_ids[]`, `kinds[]`, and `categories[]` filter
the `media`, `playlists`, and `transcripts` sections (`media` and
`transcripts` match across the union of each medium's playlists);
`playlist_ids[]` filters `media` and `transcripts`.
Values within one filter are ORed, filters are ANDed. `q` is always
required (enum filters do not enable queryless browse here).
The `speakers` and `channels` sections ignore them.
Filter values are constraints, not resources: unknown, out-of-range, or
non-public values match nothing instead of returning 404.
Each filter accepts at most 100 values. Oversized selections are rejected
before searching, without truncation.

`published_from` / `published_to` filter `media` and `transcripts` by
their media publication date. Either inclusive UTC date boundary may be
supplied. The other sections ignore them.

`duration_min` / `duration_max` filter `media` and `transcripts` by the
full recording's duration in whole seconds, with inclusive bounds.
Either bound may be omitted. Recordings with unknown durations do not
match an active range. The other sections ignore these parameters.

Discover filter ids via `/speakers?q=<term>&include_empty=true&fields=id,name`,
`/channels?q=<term>&include_empty=true&fields=id,name`, and
`/playlists?q=<term>&include_empty=true&fields=id,title` (without
`include_empty=true` those endpoints hide zero-hour records that can
still appear in facets), or pass `facets=true` for counted options.
Each filter's facet options are constrained by the selections in the
other filters, never its own — so alternatives within a filter stay visible.


### Example


```python
import faqieh
from faqieh.models.playlist_category import PlaylistCategory
from faqieh.models.playlist_kind import PlaylistKind
from faqieh.models.search200_response import Search200Response
from faqieh.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://faqieh.com/api/v1
# See configuration.py for a list of all supported configuration parameters.
configuration = faqieh.Configuration(
    host = "https://faqieh.com/api/v1"
)


# Enter a context with an instance of the API client
with faqieh.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = faqieh.SearchApi(api_client)
    q = 'q_example' # str | Full-text query (minimum 3 searchable characters, maximum 500 characters including whitespace).
    types = 'types_example' # str | Comma-separated subset of speakers, channels, playlists, media, and transcripts (e.g. `media,transcripts`). Defaults to all. (optional)
    page = 56 # int | Page number. Search-mode requests (with q) are clamped to page 100; current_page in the response reflects the served page. (optional)
    speaker_ids = [56] # List[int] | Only return results linked to any of these speakers. (optional)
    channel_ids = [56] # List[int] | Only return results linked to any of these channels. (optional)
    playlist_ids = [56] # List[int] | Only return media and transcript results belonging to any of these playlists. The playlists section ignores it. (optional)
    kinds = [faqieh.PlaylistKind()] # List[PlaylistKind] | Only return playlist, media, and transcript results matching any of these public playlist kinds (e.g. `course`); media and transcripts match across the union of each medium's playlists. The speakers and channels sections ignore it. (optional)
    categories = [faqieh.PlaylistCategory()] # List[PlaylistCategory] | Only return playlist, media, and transcript results matching any of these public playlist subject categories (e.g. `fiqh_general`); media and transcripts match across the union of each medium's playlists. The speakers and channels sections ignore it. (optional)
    published_from = '2013-10-20' # date | Inclusive earliest media publication date, as a Gregorian `YYYY-MM-DD` UTC calendar date (years 0001-9999). Applies to media and transcripts. (optional)
    published_to = '2013-10-20' # date | Inclusive latest media publication date, as a Gregorian `YYYY-MM-DD` UTC calendar date (years 0001-9999). Applies to media and transcripts. (optional)
    duration_min = 56 # int | Inclusive minimum full recording duration in whole seconds. Applies to media and transcripts. Must be less than or equal to duration_max when both are supplied. (optional)
    duration_max = 56 # int | Inclusive maximum full recording duration in whole seconds. Applies to media and transcripts. (optional)
    facets = True # bool | Add per-filter facet options to each filterable section. Up to 50 options ordered by count. Transcript counts are approximate distinct-media counts selected from candidates ranked by matching-segment frequency. (optional)
    locale = 'locale_example' # str | Response locale (ar or en) for localized labels and webpage URLs. Defaults to ar. (optional)

    try:
        # Cross-type search preview
        api_response = api_instance.search(q, types=types, page=page, speaker_ids=speaker_ids, channel_ids=channel_ids, playlist_ids=playlist_ids, kinds=kinds, categories=categories, published_from=published_from, published_to=published_to, duration_min=duration_min, duration_max=duration_max, facets=facets, locale=locale)
        print("The response of SearchApi->search:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SearchApi->search: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **q** | **str**| Full-text query (minimum 3 searchable characters, maximum 500 characters including whitespace). | 
 **types** | **str**| Comma-separated subset of speakers, channels, playlists, media, and transcripts (e.g. &#x60;media,transcripts&#x60;). Defaults to all. | [optional] 
 **page** | **int**| Page number. Search-mode requests (with q) are clamped to page 100; current_page in the response reflects the served page. | [optional] 
 **speaker_ids** | [**List[int]**](int.md)| Only return results linked to any of these speakers. | [optional] 
 **channel_ids** | [**List[int]**](int.md)| Only return results linked to any of these channels. | [optional] 
 **playlist_ids** | [**List[int]**](int.md)| Only return media and transcript results belonging to any of these playlists. The playlists section ignores it. | [optional] 
 **kinds** | [**List[PlaylistKind]**](PlaylistKind.md)| Only return playlist, media, and transcript results matching any of these public playlist kinds (e.g. &#x60;course&#x60;); media and transcripts match across the union of each medium&#39;s playlists. The speakers and channels sections ignore it. | [optional] 
 **categories** | [**List[PlaylistCategory]**](PlaylistCategory.md)| Only return playlist, media, and transcript results matching any of these public playlist subject categories (e.g. &#x60;fiqh_general&#x60;); media and transcripts match across the union of each medium&#39;s playlists. The speakers and channels sections ignore it. | [optional] 
 **published_from** | **date**| Inclusive earliest media publication date, as a Gregorian &#x60;YYYY-MM-DD&#x60; UTC calendar date (years 0001-9999). Applies to media and transcripts. | [optional] 
 **published_to** | **date**| Inclusive latest media publication date, as a Gregorian &#x60;YYYY-MM-DD&#x60; UTC calendar date (years 0001-9999). Applies to media and transcripts. | [optional] 
 **duration_min** | **int**| Inclusive minimum full recording duration in whole seconds. Applies to media and transcripts. Must be less than or equal to duration_max when both are supplied. | [optional] 
 **duration_max** | **int**| Inclusive maximum full recording duration in whole seconds. Applies to media and transcripts. | [optional] 
 **facets** | **bool**| Add per-filter facet options to each filterable section. Up to 50 options ordered by count. Transcript counts are approximate distinct-media counts selected from candidates ranked by matching-segment frequency. | [optional] 
 **locale** | **str**| Response locale (ar or en) for localized labels and webpage URLs. Defaults to ar. | [optional] 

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
**200** | Search results grouped by type |  -  |
**400** | Invalid request |  -  |
**429** | Rate limit exceeded |  * Retry-After - Seconds to wait before retrying. <br>  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

