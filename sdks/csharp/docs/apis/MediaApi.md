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
| **fields** | **string** | Comma-separated attribute whitelist; &#x60;id&#x60; is always included. | [optional]  |
| **embed** | **string** | Comma-separated associations to inline (e.g. &#x60;speakers,channels&#x60;). | [optional]  |
| **locale** | **string** |  | [optional]  |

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
> ListMedia200Response ListMedia (string q = null, long page = null, long perPage = null, string fields = null, string embed = null, string locale = null, long speakerId = null, long channelId = null, long playlistId = null)

List media

Browse media by publication date, or search by relevance using q.


### Parameters

| Name | Type | Description | Notes |
|------|------|-------------|-------|
| **q** | **string** | Full-text query (minimum 3 searchable characters, maximum 500 characters including whitespace). | [optional]  |
| **page** | **long** | Page number. Search-mode requests (with &#x60;q&#x60;) are clamped to page 100; &#x60;current_page&#x60; in the response reflects the served page. | [optional]  |
| **perPage** | **long** |  | [optional] [default to 10] |
| **fields** | **string** | Comma-separated attribute whitelist; &#x60;id&#x60; is always included. | [optional]  |
| **embed** | **string** | Comma-separated associations to inline (e.g. &#x60;speakers,channels&#x60;). | [optional]  |
| **locale** | **string** |  | [optional]  |
| **speakerId** | **long** | Filter to media linked to this speaker. Takes precedence over &#x60;channel_id&#x60; and &#x60;playlist_id&#x60;. The selected (highest-priority) filter 404s on an unknown id; ignored lower-priority params are not validated. | [optional]  |
| **channelId** | **long** | Filter to media linked to this channel. Takes precedence over &#x60;playlist_id&#x60;; ignored when &#x60;speaker_id&#x60; is present. | [optional]  |
| **playlistId** | **long** | Filter to media linked to this playlist. Ignored when &#x60;speaker_id&#x60; or &#x60;channel_id&#x60; is present. | [optional]  |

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

