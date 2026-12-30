# PlaylistsApi

All URIs are relative to *https://faqieh.com/api/v1*

| Method | HTTP request | Description |
|------------- | ------------- | -------------|
| [**getPlaylist**](PlaylistsApi.md#getplaylist) | **GET** /playlists/{id} | Get a playlist |
| [**listPlaylists**](PlaylistsApi.md#listplaylists) | **GET** /playlists | List playlists |



## getPlaylist

> GetPlaylist200Response getPlaylist(id, refresh, fields, embed, locale)

Get a playlist

Use embed&#x3D;download for the published revision and a catalog checkpoint.

### Example

```ts
import {
  Configuration,
  PlaylistsApi,
} from '@ieasybooks/faqieh';
import type { GetPlaylistRequest } from '@ieasybooks/faqieh';

async function example() {
  console.log("🚀 Testing @ieasybooks/faqieh SDK...");
  const api = new PlaylistsApi();

  const body = {
    // Int64
    id: 789,
    // 1 | Set to 1 with embed=download for background synchronization to use a separate rate limit. (optional)
    refresh: 789,
    // string | Comma-separated attribute whitelist (e.g. `id,url`); id is always included. (optional)
    fields: fields_example,
    // string | Comma-separated associations to inline, such as `speakers,channels`. Add `download` on media and playlist details or on position-sorted playlist media pages for download metadata. In this mode, excluded media and playlist details return 404. Image URLs can point to the original file while a resized image is unavailable. (optional)
    embed: embed_example,
    // 'ar' | 'en' | Response locale (ar or en) for localized labels and webpage URLs. Defaults to ar. (optional)
    locale: locale_example,
  } satisfies GetPlaylistRequest;

  try {
    const data = await api.getPlaylist(body);
    console.log(data);
  } catch (error) {
    console.error(error);
  }
}

// Run the test
example().catch(console.error);
```

### Parameters


| Name | Type | Description  | Notes |
|------------- | ------------- | ------------- | -------------|
| **id** | `Int64` |  | [Defaults to `undefined`] |
| **refresh** | `1` | Set to 1 with embed&#x3D;download for background synchronization to use a separate rate limit. | [Optional] [Defaults to `undefined`] [Enum: 1] |
| **fields** | `string` | Comma-separated attribute whitelist (e.g. &#x60;id,url&#x60;); id is always included. | [Optional] [Defaults to `undefined`] |
| **embed** | `string` | Comma-separated associations to inline, such as &#x60;speakers,channels&#x60;. Add &#x60;download&#x60; on media and playlist details or on position-sorted playlist media pages for download metadata. In this mode, excluded media and playlist details return 404. Image URLs can point to the original file while a resized image is unavailable. | [Optional] [Defaults to `undefined`] |
| **locale** | `ar`, `en` | Response locale (ar or en) for localized labels and webpage URLs. Defaults to ar. | [Optional] [Defaults to `undefined`] [Enum: ar, en] |

### Return type

[**GetPlaylist200Response**](GetPlaylist200Response.md)

### Authorization

No authorization required

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: `application/json`


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **200** | A playlist |  -  |
| **404** | Resource not found |  -  |
| **429** | Rate limit exceeded |  * Retry-After - Seconds to wait before retrying. <br>  |

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


## listPlaylists

> ListPlaylists200Response listPlaylists(q, page, perPage, fields, embed, locale, includeEmpty, speakerId, channelId, kind, category)

List playlists

### Example

```ts
import {
  Configuration,
  PlaylistsApi,
} from '@ieasybooks/faqieh';
import type { ListPlaylistsRequest } from '@ieasybooks/faqieh';

async function example() {
  console.log("🚀 Testing @ieasybooks/faqieh SDK...");
  const api = new PlaylistsApi();

  const body = {
    // string | Full-text query (minimum 3 searchable characters, maximum 500 characters including whitespace). (optional)
    q: q_example,
    // Int64 | Page number. Search-mode requests (with q) are clamped to page 100; current_page in the response reflects the served page. (optional)
    page: 789,
    // Int64 (optional)
    perPage: 789,
    // string | Comma-separated attribute whitelist (e.g. `id,url`); id is always included. (optional)
    fields: fields_example,
    // string | Comma-separated associations to inline, such as `speakers,channels`. Add `download` on media and playlist details or on position-sorted playlist media pages for download metadata. In this mode, excluded media and playlist details return 404. Image URLs can point to the original file while a resized image is unavailable. (optional)
    embed: embed_example,
    // 'ar' | 'en' | Response locale (ar or en) for localized labels and webpage URLs. Defaults to ar. (optional)
    locale: locale_example,
    // boolean | Include speakers, channels, and playlists with no linked media. By default only records with media_count greater than zero are listed. (optional)
    includeEmpty: true,
    // Int64 | Filter to playlists linked to this speaker. Takes precedence over channel_id; an unknown id returns 404. (optional)
    speakerId: 789,
    // Int64 | Filter to playlists linked to this channel. Ignored when speaker_id is present; an unknown id returns 404. (optional)
    channelId: 789,
    // PlaylistKind | Filter to playlists with this public kind (e.g. `course`). Unsupported values return 400. (optional)
    kind: ...,
    // PlaylistCategory | Filter to playlists in this public subject category (e.g. `fiqh_general`). Unsupported values return 400. (optional)
    category: ...,
  } satisfies ListPlaylistsRequest;

  try {
    const data = await api.listPlaylists(body);
    console.log(data);
  } catch (error) {
    console.error(error);
  }
}

// Run the test
example().catch(console.error);
```

### Parameters


| Name | Type | Description  | Notes |
|------------- | ------------- | ------------- | -------------|
| **q** | `string` | Full-text query (minimum 3 searchable characters, maximum 500 characters including whitespace). | [Optional] [Defaults to `undefined`] |
| **page** | `Int64` | Page number. Search-mode requests (with q) are clamped to page 100; current_page in the response reflects the served page. | [Optional] [Defaults to `undefined`] |
| **perPage** | `Int64` |  | [Optional] [Defaults to `10`] |
| **fields** | `string` | Comma-separated attribute whitelist (e.g. &#x60;id,url&#x60;); id is always included. | [Optional] [Defaults to `undefined`] |
| **embed** | `string` | Comma-separated associations to inline, such as &#x60;speakers,channels&#x60;. Add &#x60;download&#x60; on media and playlist details or on position-sorted playlist media pages for download metadata. In this mode, excluded media and playlist details return 404. Image URLs can point to the original file while a resized image is unavailable. | [Optional] [Defaults to `undefined`] |
| **locale** | `ar`, `en` | Response locale (ar or en) for localized labels and webpage URLs. Defaults to ar. | [Optional] [Defaults to `undefined`] [Enum: ar, en] |
| **includeEmpty** | `boolean` | Include speakers, channels, and playlists with no linked media. By default only records with media_count greater than zero are listed. | [Optional] [Defaults to `undefined`] |
| **speakerId** | `Int64` | Filter to playlists linked to this speaker. Takes precedence over channel_id; an unknown id returns 404. | [Optional] [Defaults to `undefined`] |
| **channelId** | `Int64` | Filter to playlists linked to this channel. Ignored when speaker_id is present; an unknown id returns 404. | [Optional] [Defaults to `undefined`] |
| **kind** | `PlaylistKind` | Filter to playlists with this public kind (e.g. &#x60;course&#x60;). Unsupported values return 400. | [Optional] [Defaults to `undefined`] [Enum: course, book_reading, programs, podcast, talks, qa, quran_recitation, highlights] |
| **category** | `PlaylistCategory` | Filter to playlists in this public subject category (e.g. &#x60;fiqh_general&#x60;). Unsupported values return 400. | [Optional] [Defaults to `undefined`] [Enum: aqeedah, tazkiyah, tafsir, quran_sciences, tajwid_qiraat, hadith_sharh, hadith_sciences, hadith_ilal, sunnah_general, usul_al_fiqh, fiqh_qawaid, fiqh_general, fiqh_hanafi, fiqh_maliki, fiqh_shafii, fiqh_hanbali, faraid_wills, islamic_economics, islamic_politics, seerah, history_biographies, nahw_sarf, balaghah, poetry_literature, arabic_general, intellectual_issues, atheism, feminism, evolution, family_society, knowledge_methodology, logic, psychology, other_sciences] |

### Return type

[**ListPlaylists200Response**](ListPlaylists200Response.md)

### Authorization

No authorization required

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: `application/json`


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **200** | A page of playlists |  -  |
| **400** | Invalid request |  -  |
| **404** | Resource not found |  -  |
| **429** | Rate limit exceeded |  * Retry-After - Seconds to wait before retrying. <br>  |

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)

