# \MediaApi

All URIs are relative to *https://faqieh.com/api/v1*

Method | HTTP request | Description
------------- | ------------- | -------------
[**get_medium**](MediaApi.md#get_medium) | **GET** /media/{id} | Get a medium
[**list_media**](MediaApi.md#list_media) | **GET** /media | List media



## get_medium

> models::GetMedium200Response get_medium(id, refresh, fields, embed, locale)
Get a medium

Use embed=speakers,channels,download to include hosted audio details, the published revision and only Arabic and English transcripts with text. The response includes a catalog checkpoint.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**id** | **i64** |  | [required] |
**refresh** | Option<**i64**> | Set to 1 with embed=download for background synchronization to use a separate rate limit. |  |
**fields** | Option<**String**> | Comma-separated attribute whitelist (e.g. `id,url`); id is always included. |  |
**embed** | Option<**String**> | Comma-separated associations to inline, such as `speakers,channels`. Add `download` on media and playlist details or on position-sorted playlist media pages for download metadata. In this mode, excluded media and playlist details return 404. Image URLs can point to the original file while a resized image is unavailable. |  |
**locale** | Option<**String**> | Response locale (ar or en) for localized labels and webpage URLs. Defaults to ar. |  |

### Return type

[**models::GetMedium200Response**](getMedium_200_response.md)

### Authorization

No authorization required

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## list_media

> models::ListMedia200Response list_media(refresh, sort, q, page, per_page, fields, embed, locale, speaker_id, channel_id, playlist_id, kind, category)
List media

Browse media by publication date, or search by relevance using q. Optionally filter by speaker, channel, playlist, playlist kind, or playlist category (matching media linked to any playlist with the requested public classification). For downloads use playlist_id, sort=position and embed=download without q, speaker_id, channel_id, kind or category. Request only title,playlist_position,revision,download in fields for a lightweight preview. Excluded media are omitted before paging. Media without hosted audio remain in the list. Check that meta.playlist_version stays identical across all pages before replacing a saved playlist.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**refresh** | Option<**i64**> | Set to 1 with embed=download for background synchronization to use a separate rate limit. |  |
**sort** | Option<**String**> | With embed=download, order by playlist position, nulls last, then media ID. |  |
**q** | Option<**String**> | Full-text query (minimum 3 searchable characters, maximum 500 characters including whitespace). |  |
**page** | Option<**i64**> | Page number. Search-mode requests (with q) are clamped to page 100; current_page in the response reflects the served page. |  |
**per_page** | Option<**i64**> |  |  |[default to 10]
**fields** | Option<**String**> | Comma-separated attribute whitelist (e.g. `id,url`); id is always included. |  |
**embed** | Option<**String**> | Comma-separated associations to inline, such as `speakers,channels`. Add `download` on media and playlist details or on position-sorted playlist media pages for download metadata. In this mode, excluded media and playlist details return 404. Image URLs can point to the original file while a resized image is unavailable. |  |
**locale** | Option<**String**> | Response locale (ar or en) for localized labels and webpage URLs. Defaults to ar. |  |
**speaker_id** | Option<**i64**> | Filter to media linked to this speaker. Takes precedence over channel_id and playlist_id. The selected (highest-priority) filter 404s on an unknown id; ignored lower-priority params are not validated. |  |
**channel_id** | Option<**i64**> | Filter to media linked to this channel. Takes precedence over playlist_id; ignored when speaker_id is present. |  |
**playlist_id** | Option<**i64**> | Filter to media linked to this playlist. Ignored when speaker_id or channel_id is present. |  |
**kind** | Option<[**PlaylistKind**](PlaylistKind.md)> | Filter to media belonging to at least one playlist with this public kind (e.g. `course`). Can be combined with category and an owner filter. |  |
**category** | Option<[**PlaylistCategory**](PlaylistCategory.md)> | Filter to media belonging to at least one playlist with this public subject category (e.g. `fiqh_general`). Can be combined with kind and an owner filter. |  |

### Return type

[**models::ListMedia200Response**](listMedia_200_response.md)

### Authorization

No authorization required

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

