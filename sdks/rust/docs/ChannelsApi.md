# \ChannelsApi

All URIs are relative to *https://faqieh.com/api/v1*

Method | HTTP request | Description
------------- | ------------- | -------------
[**get_channel**](ChannelsApi.md#get_channel) | **GET** /channels/{id} | Get a channel
[**list_channels**](ChannelsApi.md#list_channels) | **GET** /channels | List channels



## get_channel

> models::GetChannel200Response get_channel(id, fields, embed, locale)
Get a channel

### Parameters


Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**id** | **i64** |  | [required] |
**fields** | Option<**String**> | Comma-separated attribute whitelist (e.g. `id,url`); id is always included. |  |
**embed** | Option<**String**> | Comma-separated associations to inline, such as `speakers,channels`. Add `download` on media and playlist details or on position-sorted playlist media pages for download metadata. In this mode, excluded media and playlist details return 404. Image URLs can point to the original file while a resized image is unavailable. |  |
**locale** | Option<**String**> | Response locale (ar or en) for localized labels and webpage URLs. Defaults to ar. |  |

### Return type

[**models::GetChannel200Response**](getChannel_200_response.md)

### Authorization

No authorization required

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## list_channels

> models::ListChannels200Response list_channels(q, page, per_page, fields, embed, locale, include_empty)
List channels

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

### Return type

[**models::ListChannels200Response**](listChannels_200_response.md)

### Authorization

No authorization required

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

