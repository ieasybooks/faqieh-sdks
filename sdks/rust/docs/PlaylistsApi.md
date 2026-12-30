# \PlaylistsApi

All URIs are relative to *https://faqieh.com/api/v1*

Method | HTTP request | Description
------------- | ------------- | -------------
[**get_playlist**](PlaylistsApi.md#get_playlist) | **GET** /playlists/{id} | Get a playlist
[**list_playlists**](PlaylistsApi.md#list_playlists) | **GET** /playlists | List playlists



## get_playlist

> models::GetPlaylist200Response get_playlist(id, refresh, fields, embed, locale)
Get a playlist

Use embed=download for the published revision and a catalog checkpoint.

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**id** | **i64** |  | [required] |
**refresh** | Option<**i64**> | Set to 1 with embed=download for background synchronization to use a separate rate limit. |  |
**fields** | Option<**String**> | Comma-separated attribute whitelist (e.g. `id,url`); id is always included. |  |
**embed** | Option<**String**> | Comma-separated associations to inline, such as `speakers,channels`. Add `download` on media and playlist details or on position-sorted playlist media pages for download metadata. In this mode, excluded media and playlist details return 404. Image URLs can point to the original file while a resized image is unavailable. |  |
**locale** | Option<**String**> | Response locale (ar or en) for localized labels and webpage URLs. Defaults to ar. |  |

### Return type

[**models::GetPlaylist200Response**](getPlaylist_200_response.md)

### Authorization

No authorization required

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## list_playlists

> models::ListPlaylists200Response list_playlists(q, page, per_page, fields, embed, locale, include_empty, speaker_id, channel_id, kind, category)
List playlists

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**q** | Option<**String**> | Full-text query (minimum 3 searchable characters, maximum 500 characters including whitespace). |  |
**page** | Option<**i64**> | Page number. Search-mode requests (with q) are clamped to page 100; current_page in the response reflects the served page. |  |
**per_page** | Option<**i64**> |  |  |[default to 10]
**fields** | Option<**String**> | Comma-separated attribute whitelist (e.g. `id,url`); id is always included. |  |
**embed** | Option<**String**> | Comma-separated associations to inline, such as `speakers,channels`. Add `download` on media and playlist details or on position-sorted playlist media pages for download metadata. In this mode, excluded media and playlist details return 404. Image URLs can point to the original file while a resized image is unavailable. |  |
**locale** | Option<**String**> | Response locale (ar or en) for localized labels and webpage URLs. Defaults to ar. |  |
**include_empty** | Option<**bool**> | Include speakers, channels, and playlists with no linked media. By default only records with media_count greater than zero are listed. |  |
**speaker_id** | Option<**i64**> | Filter to playlists linked to this speaker. Takes precedence over channel_id; an unknown id returns 404. |  |
**channel_id** | Option<**i64**> | Filter to playlists linked to this channel. Ignored when speaker_id is present; an unknown id returns 404. |  |
**kind** | Option<[**PlaylistKind**](PlaylistKind.md)> | Filter to playlists with this public kind (e.g. `course`). Unsupported values return 400. |  |
**category** | Option<[**PlaylistCategory**](PlaylistCategory.md)> | Filter to playlists in this public subject category (e.g. `fiqh_general`). Unsupported values return 400. |  |

### Return type

[**models::ListPlaylists200Response**](listPlaylists_200_response.md)

### Authorization

No authorization required

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

