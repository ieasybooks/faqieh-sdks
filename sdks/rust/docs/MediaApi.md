# \MediaApi

All URIs are relative to *https://faqieh.com/api/v1*

Method | HTTP request | Description
------------- | ------------- | -------------
[**get_medium**](MediaApi.md#get_medium) | **GET** /media/{id} | Get a medium
[**list_media**](MediaApi.md#list_media) | **GET** /media | List media



## get_medium

> models::GetMedium200Response get_medium(id, fields, embed, locale)
Get a medium

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**id** | **i64** |  | [required] |
**fields** | Option<**String**> | Comma-separated attribute whitelist; `id` is always included. |  |
**embed** | Option<**String**> | Comma-separated associations to inline (e.g. `speakers,channels`). |  |
**locale** | Option<**String**> |  |  |

### Return type

[**models::GetMedium200Response**](getMedium_200_response.md)

### Authorization

No authorization required

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## list_media

> models::ListMedia200Response list_media(q, page, per_page, fields, embed, locale, speaker_id, channel_id, playlist_id)
List media

Browse media by publication date, or search by relevance using q.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**q** | Option<**String**> | Full-text query (minimum 3 searchable characters, maximum 500 characters including whitespace). |  |
**page** | Option<**i64**> | Page number. Search-mode requests (with `q`) are clamped to page 100; `current_page` in the response reflects the served page. |  |
**per_page** | Option<**i64**> |  |  |[default to 10]
**fields** | Option<**String**> | Comma-separated attribute whitelist; `id` is always included. |  |
**embed** | Option<**String**> | Comma-separated associations to inline (e.g. `speakers,channels`). |  |
**locale** | Option<**String**> |  |  |
**speaker_id** | Option<**i64**> | Filter to media linked to this speaker. Takes precedence over `channel_id` and `playlist_id`. The selected (highest-priority) filter 404s on an unknown id; ignored lower-priority params are not validated. |  |
**channel_id** | Option<**i64**> | Filter to media linked to this channel. Takes precedence over `playlist_id`; ignored when `speaker_id` is present. |  |
**playlist_id** | Option<**i64**> | Filter to media linked to this playlist. Ignored when `speaker_id` or `channel_id` is present. |  |

### Return type

[**models::ListMedia200Response**](listMedia_200_response.md)

### Authorization

No authorization required

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

