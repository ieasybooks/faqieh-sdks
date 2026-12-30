# Faqieh.Api.TranscriptsApi

All URIs are relative to *https://faqieh.com/api/v1*

| Method | HTTP request | Description |
|--------|--------------|-------------|
| [**DownloadTranscript**](TranscriptsApi.md#downloadtranscript) | **GET** /media/{medium_id}/transcripts/{language}/download.{format} | Download a transcript as text, SRT, or PDF |
| [**GetTranscript**](TranscriptsApi.md#gettranscript) | **GET** /media/{medium_id}/transcripts/{language} | Get a transcript with its segments |
| [**ListTranscripts**](TranscriptsApi.md#listtranscripts) | **GET** /media/{medium_id}/transcripts | List a medium&#39;s transcripts |

<a id="downloadtranscript"></a>
# **DownloadTranscript**
> System.IO.Stream DownloadTranscript (long mediumId, string language, string format)

Download a transcript as text, SRT, or PDF

Text and SRT are generated on the fly. The PDF is rendered asynchronously and cached: when it is not yet ready the endpoint returns `202 Accepted` with a `preparing` status and `Retry-After: 15`. Wait at least 15 seconds before polling. All formats share the 10/minute export allowance with full transcript JSON responses. 


### Parameters

| Name | Type | Description | Notes |
|------|------|-------------|-------|
| **mediumId** | **long** |  |  |
| **language** | **string** | Two-letter language code (e.g. &#x60;ar&#x60;, &#x60;en&#x60;). |  |
| **format** | **string** | File format. |  |

### Return type

**System.IO.Stream**

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: text/plain, application/pdf, application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **200** | The transcript file |  -  |
| **202** | The PDF is being generated; retry after 15 seconds. |  * Retry-After - Seconds to wait before polling again. <br>  |
| **404** | Resource not found |  -  |
| **429** | Rate limit exceeded |  * Retry-After - Seconds to wait before retrying. <br>  |

[[Back to top]](#) [[Back to API list]](../../README.md#documentation-for-api-endpoints) [[Back to Model list]](../../README.md#documentation-for-models) [[Back to README]](../../README.md)

<a id="gettranscript"></a>
# **GetTranscript**
> GetTranscript200Response GetTranscript (long mediumId, string language, string q = null, long page = null, long perPage = null, string fields = null, bool full = null, string embed = null)

Get a transcript with its segments

Segments are paginated by default. Pass `?full=true` to return every segment inline (no `pagination`), or `?q=` to search within the transcript (returns a cursor-style `pagination.next_page`). With `full=true&embed=download`, compare both values in `meta` with the downloaded media detail before replacing timed text. A search takes precedence. 


### Parameters

| Name | Type | Description | Notes |
|------|------|-------------|-------|
| **mediumId** | **long** |  |  |
| **language** | **string** | Two-letter language code (e.g. &#x60;ar&#x60;, &#x60;en&#x60;). |  |
| **q** | **string** | Full-text query (minimum 3 searchable characters, maximum 500 characters including whitespace). | [optional]  |
| **page** | **long** | Page number. Search-mode requests (with q) are clamped to page 100; current_page in the response reflects the served page. | [optional]  |
| **perPage** | **long** |  | [optional] [default to 10] |
| **fields** | **string** | Comma-separated attribute whitelist (e.g. &#x60;id,url&#x60;); id is always included. | [optional]  |
| **full** | **bool** | Return all segments inline without pagination. | [optional]  |
| **embed** | **string** | Include recording and transcript versions with a full transcript. | [optional]  |

### Return type

[**GetTranscript200Response**](GetTranscript200Response.md)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **200** | A transcript with segments |  -  |
| **400** | Invalid request |  -  |
| **404** | Resource not found |  -  |
| **429** | Rate limit exceeded |  * Retry-After - Seconds to wait before retrying. <br>  |

[[Back to top]](#) [[Back to API list]](../../README.md#documentation-for-api-endpoints) [[Back to Model list]](../../README.md#documentation-for-models) [[Back to README]](../../README.md)

<a id="listtranscripts"></a>
# **ListTranscripts**
> ListTranscripts200Response ListTranscripts (long mediumId, string locale = null)

List a medium's transcripts


### Parameters

| Name | Type | Description | Notes |
|------|------|-------------|-------|
| **mediumId** | **long** |  |  |
| **locale** | **string** | Response locale (ar or en) for localized labels and webpage URLs. Defaults to ar. | [optional]  |

### Return type

[**ListTranscripts200Response**](ListTranscripts200Response.md)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **200** | Available transcripts for the medium |  -  |
| **404** | Resource not found |  -  |
| **429** | Rate limit exceeded |  * Retry-After - Seconds to wait before retrying. <br>  |

[[Back to top]](#) [[Back to API list]](../../README.md#documentation-for-api-endpoints) [[Back to Model list]](../../README.md#documentation-for-models) [[Back to README]](../../README.md)

