# Faqieh.Api.PlaylistsApi

All URIs are relative to *https://faqieh.com/api/v1*

| Method | HTTP request | Description |
|--------|--------------|-------------|
| [**GetPlaylist**](PlaylistsApi.md#getplaylist) | **GET** /playlists/{id} | Get a playlist |
| [**ListPlaylists**](PlaylistsApi.md#listplaylists) | **GET** /playlists | List playlists |

<a id="getplaylist"></a>
# **GetPlaylist**
> GetPlaylist200Response GetPlaylist (long id, long refresh = null, string fields = null, string embed = null, string locale = null)

Get a playlist

Use embed=download for the published revision and a catalog checkpoint.


### Parameters

| Name | Type | Description | Notes |
|------|------|-------------|-------|
| **id** | **long** |  |  |
| **refresh** | **long** | Set to 1 with embed&#x3D;download for background synchronization to use a separate rate limit. | [optional]  |
| **fields** | **string** | Comma-separated attribute whitelist (e.g. &#x60;id,url&#x60;); id is always included. | [optional]  |
| **embed** | **string** | Comma-separated associations to inline, such as &#x60;speakers,channels&#x60;. Add &#x60;download&#x60; on media and playlist details or on position-sorted playlist media pages for download metadata. In this mode, excluded media and playlist details return 404. Image URLs can point to the original file while a resized image is unavailable. | [optional]  |
| **locale** | **string** | Response locale (ar or en) for localized labels and webpage URLs. Defaults to ar. | [optional]  |

### Return type

[**GetPlaylist200Response**](GetPlaylist200Response.md)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **200** | A playlist |  -  |
| **404** | Resource not found |  -  |
| **429** | Rate limit exceeded |  * Retry-After - Seconds to wait before retrying. <br>  |

[[Back to top]](#) [[Back to API list]](../../README.md#documentation-for-api-endpoints) [[Back to Model list]](../../README.md#documentation-for-models) [[Back to README]](../../README.md)

<a id="listplaylists"></a>
# **ListPlaylists**
> ListPlaylists200Response ListPlaylists (string q = null, long page = null, long perPage = null, string fields = null, string embed = null, string locale = null, bool includeEmpty = null, long speakerId = null, long channelId = null, PlaylistKind kind = null, PlaylistCategory category = null)

List playlists


### Parameters

| Name | Type | Description | Notes |
|------|------|-------------|-------|
| **q** | **string** | Full-text query (minimum 3 searchable characters, maximum 500 characters including whitespace). | [optional]  |
| **page** | **long** | Page number. Search-mode requests (with q) are clamped to page 100; current_page in the response reflects the served page. | [optional]  |
| **perPage** | **long** |  | [optional] [default to 10] |
| **fields** | **string** | Comma-separated attribute whitelist (e.g. &#x60;id,url&#x60;); id is always included. | [optional]  |
| **embed** | **string** | Comma-separated associations to inline, such as &#x60;speakers,channels&#x60;. Add &#x60;download&#x60; on media and playlist details or on position-sorted playlist media pages for download metadata. In this mode, excluded media and playlist details return 404. Image URLs can point to the original file while a resized image is unavailable. | [optional]  |
| **locale** | **string** | Response locale (ar or en) for localized labels and webpage URLs. Defaults to ar. | [optional]  |
| **includeEmpty** | **bool** | Include speakers, channels, and playlists with no linked media. By default only records with media_count greater than zero are listed. | [optional]  |
| **speakerId** | **long** | Filter to playlists linked to this speaker. Takes precedence over channel_id; an unknown id returns 404. | [optional]  |
| **channelId** | **long** | Filter to playlists linked to this channel. Ignored when speaker_id is present; an unknown id returns 404. | [optional]  |
| **kind** | **PlaylistKind** | Filter to playlists with this public kind (e.g. &#x60;course&#x60;). Unsupported values return 400. | [optional]  |
| **category** | **PlaylistCategory** | Filter to playlists in this public subject category (e.g. &#x60;fiqh_general&#x60;). Unsupported values return 400. | [optional]  |

### Return type

[**ListPlaylists200Response**](ListPlaylists200Response.md)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **200** | A page of playlists |  -  |
| **400** | Invalid request |  -  |
| **404** | Resource not found |  -  |
| **429** | Rate limit exceeded |  * Retry-After - Seconds to wait before retrying. <br>  |

[[Back to top]](#) [[Back to API list]](../../README.md#documentation-for-api-endpoints) [[Back to Model list]](../../README.md#documentation-for-models) [[Back to README]](../../README.md)

