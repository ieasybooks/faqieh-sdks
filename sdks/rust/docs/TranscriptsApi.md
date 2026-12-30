# \TranscriptsApi

All URIs are relative to *https://faqieh.com/api/v1*

Method | HTTP request | Description
------------- | ------------- | -------------
[**download_transcript**](TranscriptsApi.md#download_transcript) | **GET** /media/{medium_id}/transcripts/{language}/download.{format} | Download a transcript as text, SRT, or PDF
[**get_transcript**](TranscriptsApi.md#get_transcript) | **GET** /media/{medium_id}/transcripts/{language} | Get a transcript with its segments
[**list_transcripts**](TranscriptsApi.md#list_transcripts) | **GET** /media/{medium_id}/transcripts | List a medium's transcripts



## download_transcript

> std::path::PathBuf download_transcript(medium_id, language, format)
Download a transcript as text, SRT, or PDF

Text and SRT are generated on the fly. The PDF is rendered asynchronously and cached: when it is not yet ready the endpoint returns `202 Accepted` with a `preparing` status and `Retry-After: 15`. Wait at least 15 seconds before polling. All formats share the 10/minute export allowance with full transcript JSON responses. 

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**medium_id** | **i64** |  | [required] |
**language** | **String** | Two-letter language code (e.g. `ar`, `en`). | [required] |
**format** | **String** | File format. | [required] |

### Return type

[**std::path::PathBuf**](std::path::PathBuf.md)

### Authorization

No authorization required

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: text/plain, application/pdf, application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## get_transcript

> models::GetTranscript200Response get_transcript(medium_id, language, q, page, per_page, fields, full, embed)
Get a transcript with its segments

Segments are paginated by default. Pass `?full=true` to return every segment inline (no `pagination`), or `?q=` to search within the transcript (returns a cursor-style `pagination.next_page`). With `full=true&embed=download`, compare both values in `meta` with the downloaded media detail before replacing timed text. A search takes precedence. 

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**medium_id** | **i64** |  | [required] |
**language** | **String** | Two-letter language code (e.g. `ar`, `en`). | [required] |
**q** | Option<**String**> | Full-text query (minimum 3 searchable characters, maximum 500 characters including whitespace). |  |
**page** | Option<**i64**> | Page number. Search-mode requests (with q) are clamped to page 100; current_page in the response reflects the served page. |  |
**per_page** | Option<**i64**> |  |  |[default to 10]
**fields** | Option<**String**> | Comma-separated attribute whitelist (e.g. `id,url`); id is always included. |  |
**full** | Option<**bool**> | Return all segments inline without pagination. |  |
**embed** | Option<**String**> | Include recording and transcript versions with a full transcript. |  |

### Return type

[**models::GetTranscript200Response**](getTranscript_200_response.md)

### Authorization

No authorization required

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## list_transcripts

> models::ListTranscripts200Response list_transcripts(medium_id, locale)
List a medium's transcripts

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**medium_id** | **i64** |  | [required] |
**locale** | Option<**String**> | Response locale (ar or en) for localized labels and webpage URLs. Defaults to ar. |  |

### Return type

[**models::ListTranscripts200Response**](listTranscripts_200_response.md)

### Authorization

No authorization required

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

