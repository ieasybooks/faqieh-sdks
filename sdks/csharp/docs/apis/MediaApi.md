# Faqieh.Api.MediaApi

All URIs are relative to *https://faqieh.com/api/v1*

| Method | HTTP request | Description |
|--------|--------------|-------------|
| [**GetMedium**](MediaApi.md#getmedium) | **GET** /media/{id} | Get a medium |
| [**ListMedia**](MediaApi.md#listmedia) | **GET** /media | List media |

<a id="getmedium"></a>
# **GetMedium**
> GetMedium200Response GetMedium (long id, string fields = null, string embed = null, string locale = null)

Get a medium


### Parameters

| Name | Type | Description | Notes |
|------|------|-------------|-------|
| **id** | **long** |  |  |
| **fields** | **string** | Comma-separated attribute whitelist (e.g. &#x60;id,url&#x60;); id is always included. | [optional]  |
| **embed** | **string** | Comma-separated associations to inline (e.g. &#x60;speakers,channels&#x60;). | [optional]  |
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
> ListMedia200Response ListMedia (string q = null, long page = null, long perPage = null, string fields = null, string embed = null, string locale = null, long speakerId = null, long channelId = null, long playlistId = null, PlaylistKind kind = null, PlaylistCategory category = null)

List media

Browse media by publication date, or search by relevance using q. Optionally filter by speaker, channel, playlist, playlist kind, or playlist category (matching media linked to any playlist with the requested public classification).


### Parameters

| Name | Type | Description | Notes |
|------|------|-------------|-------|
| **q** | **string** | Full-text query (minimum 3 searchable characters, maximum 500 characters including whitespace). | [optional]  |
| **page** | **long** | Page number. Search-mode requests (with q) are clamped to page 100; current_page in the response reflects the served page. | [optional]  |
| **perPage** | **long** |  | [optional] [default to 10] |
| **fields** | **string** | Comma-separated attribute whitelist (e.g. &#x60;id,url&#x60;); id is always included. | [optional]  |
| **embed** | **string** | Comma-separated associations to inline (e.g. &#x60;speakers,channels&#x60;). | [optional]  |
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

