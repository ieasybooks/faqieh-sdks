# Faqieh.Api.MediaApi

All URIs are relative to *https://faqieh.com/api/v1*

| Method | HTTP request | Description |
|--------|--------------|-------------|
| [**GetMedium**](MediaApi.md#getmedium) | **GET** /media/{id} | Get a medium |
| [**ListMedia**](MediaApi.md#listmedia) | **GET** /media | List media |

<a id="getmedium"></a>
# **GetMedium**
> GetMedium200Response GetMedium (long id, long refresh = null, string fields = null, string embed = null, string locale = null)

Get a medium

Use embed=speakers,channels,download to include hosted audio details, the published revision and only Arabic and English transcripts with text. The response includes a catalog checkpoint.


### Parameters

| Name | Type | Description | Notes |
|------|------|-------------|-------|
| **id** | **long** |  |  |
| **refresh** | **long** | Set to 1 with embed&#x3D;download for background synchronization to use a separate rate limit. | [optional]  |
| **fields** | **string** | Comma-separated attribute whitelist (e.g. &#x60;id,url&#x60;); id is always included. | [optional]  |
| **embed** | **string** | Comma-separated associations to inline, such as &#x60;speakers,channels&#x60;. Add &#x60;download&#x60; on media and playlist details or on position-sorted playlist media pages for download metadata. In this mode, excluded media and playlist details return 404. Image URLs can point to the original file while a resized image is unavailable. | [optional]  |
| **locale** | **string** | Response locale (ar or en) for localized labels and webpage URLs. Defaults to ar. | [optional]  |

### Return type

[**GetMedium200Response**](GetMedium200Response.md)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **200** | A medium (transcript summaries include segments_count) |  -  |
| **404** | Resource not found |  -  |
| **429** | Rate limit exceeded |  * Retry-After - Seconds to wait before retrying. <br>  |

[[Back to top]](#) [[Back to API list]](../../README.md#documentation-for-api-endpoints) [[Back to Model list]](../../README.md#documentation-for-models) [[Back to README]](../../README.md)

<a id="listmedia"></a>
# **ListMedia**
> ListMedia200Response ListMedia (long refresh = null, string sort = null, string q = null, long page = null, long perPage = null, string fields = null, string embed = null, string locale = null, long speakerId = null, long channelId = null, long playlistId = null, PlaylistKind kind = null, PlaylistCategory category = null)

List media

Browse media by publication date, or search by relevance using q. Optionally filter by speaker, channel, playlist, playlist kind, or playlist category (matching media linked to any playlist with the requested public classification). For downloads use playlist_id, sort=position and embed=download without q, speaker_id, channel_id, kind or category. Request only title,playlist_position,revision,download in fields for a lightweight preview. Excluded media are omitted before paging. Media without hosted audio remain in the list. Check that meta.playlist_version stays identical across all pages before replacing a saved playlist.


### Parameters

| Name | Type | Description | Notes |
|------|------|-------------|-------|
| **refresh** | **long** | Set to 1 with embed&#x3D;download for background synchronization to use a separate rate limit. | [optional]  |
| **sort** | **string** | With embed&#x3D;download, order by playlist position, nulls last, then media ID. | [optional]  |
| **q** | **string** | Full-text query (minimum 3 searchable characters, maximum 500 characters including whitespace). | [optional]  |
| **page** | **long** | Page number. Search-mode requests (with q) are clamped to page 100; current_page in the response reflects the served page. | [optional]  |
| **perPage** | **long** |  | [optional] [default to 10] |
| **fields** | **string** | Comma-separated attribute whitelist (e.g. &#x60;id,url&#x60;); id is always included. | [optional]  |
| **embed** | **string** | Comma-separated associations to inline, such as &#x60;speakers,channels&#x60;. Add &#x60;download&#x60; on media and playlist details or on position-sorted playlist media pages for download metadata. In this mode, excluded media and playlist details return 404. Image URLs can point to the original file while a resized image is unavailable. | [optional]  |
| **locale** | **string** | Response locale (ar or en) for localized labels and webpage URLs. Defaults to ar. | [optional]  |
| **speakerId** | **long** | Filter to media linked to this speaker. Takes precedence over channel_id and playlist_id. The selected (highest-priority) filter 404s on an unknown id; ignored lower-priority params are not validated. | [optional]  |
| **channelId** | **long** | Filter to media linked to this channel. Takes precedence over playlist_id; ignored when speaker_id is present. | [optional]  |
| **playlistId** | **long** | Filter to media linked to this playlist. Ignored when speaker_id or channel_id is present. | [optional]  |
| **kind** | **PlaylistKind** | Filter to media belonging to at least one playlist with this public kind (e.g. &#x60;course&#x60;). Can be combined with category and an owner filter. | [optional]  |
| **category** | **PlaylistCategory** | Filter to media belonging to at least one playlist with this public subject category (e.g. &#x60;fiqh_general&#x60;). Can be combined with kind and an owner filter. | [optional]  |

### Return type

[**ListMedia200Response**](ListMedia200Response.md)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **200** | A page of media |  -  |
| **400** | Invalid request |  -  |
| **404** | Resource not found |  -  |
| **429** | Rate limit exceeded |  * Retry-After - Seconds to wait before retrying. <br>  |

[[Back to top]](#) [[Back to API list]](../../README.md#documentation-for-api-endpoints) [[Back to Model list]](../../README.md#documentation-for-models) [[Back to README]](../../README.md)

