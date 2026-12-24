# MediaApi

All URIs are relative to *https://faqieh.com/api/v1*

| Method | HTTP request | Description |
|------------- | ------------- | -------------|
| [**getMedium**](MediaApi.md#getmedium) | **GET** /media/{id} | Get a medium |
| [**listMedia**](MediaApi.md#listmedia) | **GET** /media | List media |



## getMedium

> GetMedium200Response getMedium(id, fields, embed, locale)

Get a medium

### Example

```ts
import {
  Configuration,
  MediaApi,
} from '@ieasybooks/faqieh';
import type { GetMediumRequest } from '@ieasybooks/faqieh';

async function example() {
  console.log("🚀 Testing @ieasybooks/faqieh SDK...");
  const api = new MediaApi();

  const body = {
    // Int64
    id: 789,
    // string | Comma-separated attribute whitelist (e.g. `id,url`); id is always included. (optional)
    fields: fields_example,
    // string | Comma-separated associations to inline (e.g. `speakers,channels`). (optional)
    embed: embed_example,
    // 'ar' | 'en' | Response locale (ar or en) for localized labels and webpage URLs. Defaults to ar. (optional)
    locale: locale_example,
  } satisfies GetMediumRequest;

  try {
    const data = await api.getMedium(body);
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
| **fields** | `string` | Comma-separated attribute whitelist (e.g. &#x60;id,url&#x60;); id is always included. | [Optional] [Defaults to `undefined`] |
| **embed** | `string` | Comma-separated associations to inline (e.g. &#x60;speakers,channels&#x60;). | [Optional] [Defaults to `undefined`] |
| **locale** | `ar`, `en` | Response locale (ar or en) for localized labels and webpage URLs. Defaults to ar. | [Optional] [Defaults to `undefined`] [Enum: ar, en] |

### Return type

[**GetMedium200Response**](GetMedium200Response.md)

### Authorization

No authorization required

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: `application/json`


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **200** | A medium (transcript summaries include segments_count) |  -  |
| **404** | Resource not found |  -  |
| **429** | Rate limit exceeded |  * Retry-After - Seconds to wait before retrying. <br>  |

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


## listMedia

> ListMedia200Response listMedia(q, page, perPage, fields, embed, locale, speakerId, channelId, playlistId, kind, category)

List media

Browse media by publication date, or search by relevance using q. Optionally filter by speaker, channel, playlist, playlist kind, or playlist category (matching media linked to any playlist with the requested public classification).

### Example

```ts
import {
  Configuration,
  MediaApi,
} from '@ieasybooks/faqieh';
import type { ListMediaRequest } from '@ieasybooks/faqieh';

async function example() {
  console.log("🚀 Testing @ieasybooks/faqieh SDK...");
  const api = new MediaApi();

  const body = {
    // string | Full-text query (minimum 3 searchable characters, maximum 500 characters including whitespace). (optional)
    q: q_example,
    // Int64 | Page number. Search-mode requests (with q) are clamped to page 100; current_page in the response reflects the served page. (optional)
    page: 789,
    // Int64 (optional)
    perPage: 789,
    // string | Comma-separated attribute whitelist (e.g. `id,url`); id is always included. (optional)
    fields: fields_example,
    // string | Comma-separated associations to inline (e.g. `speakers,channels`). (optional)
    embed: embed_example,
    // 'ar' | 'en' | Response locale (ar or en) for localized labels and webpage URLs. Defaults to ar. (optional)
    locale: locale_example,
    // Int64 | Filter to media linked to this speaker. Takes precedence over channel_id and playlist_id. The selected (highest-priority) filter 404s on an unknown id; ignored lower-priority params are not validated. (optional)
    speakerId: 789,
    // Int64 | Filter to media linked to this channel. Takes precedence over playlist_id; ignored when speaker_id is present. (optional)
    channelId: 789,
    // Int64 | Filter to media linked to this playlist. Ignored when speaker_id or channel_id is present. (optional)
    playlistId: 789,
    // PlaylistKind | Filter to media belonging to at least one playlist with this public kind (e.g. `course`). Can be combined with category and an owner filter. (optional)
    kind: ...,
    // PlaylistCategory | Filter to media belonging to at least one playlist with this public subject category (e.g. `fiqh_general`). Can be combined with kind and an owner filter. (optional)
    category: ...,
  } satisfies ListMediaRequest;

  try {
    const data = await api.listMedia(body);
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
| **embed** | `string` | Comma-separated associations to inline (e.g. &#x60;speakers,channels&#x60;). | [Optional] [Defaults to `undefined`] |
| **locale** | `ar`, `en` | Response locale (ar or en) for localized labels and webpage URLs. Defaults to ar. | [Optional] [Defaults to `undefined`] [Enum: ar, en] |
| **speakerId** | `Int64` | Filter to media linked to this speaker. Takes precedence over channel_id and playlist_id. The selected (highest-priority) filter 404s on an unknown id; ignored lower-priority params are not validated. | [Optional] [Defaults to `undefined`] |
| **channelId** | `Int64` | Filter to media linked to this channel. Takes precedence over playlist_id; ignored when speaker_id is present. | [Optional] [Defaults to `undefined`] |
| **playlistId** | `Int64` | Filter to media linked to this playlist. Ignored when speaker_id or channel_id is present. | [Optional] [Defaults to `undefined`] |
| **kind** | `PlaylistKind` | Filter to media belonging to at least one playlist with this public kind (e.g. &#x60;course&#x60;). Can be combined with category and an owner filter. | [Optional] [Defaults to `undefined`] [Enum: course, book_reading, programs, podcast, talks, qa, quran_recitation, highlights] |
| **category** | `PlaylistCategory` | Filter to media belonging to at least one playlist with this public subject category (e.g. &#x60;fiqh_general&#x60;). Can be combined with kind and an owner filter. | [Optional] [Defaults to `undefined`] [Enum: aqeedah, tazkiyah, tafsir, quran_sciences, tajwid_qiraat, hadith_sharh, hadith_sciences, hadith_ilal, sunnah_general, usul_al_fiqh, fiqh_qawaid, fiqh_general, fiqh_hanafi, fiqh_maliki, fiqh_shafii, fiqh_hanbali, faraid_wills, islamic_economics, islamic_politics, seerah, history_biographies, nahw_sarf, balaghah, poetry_literature, arabic_general, intellectual_issues, atheism, feminism, evolution, family_society, knowledge_methodology, logic, psychology, other_sciences] |

### Return type

[**ListMedia200Response**](ListMedia200Response.md)

### Authorization

No authorization required

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: `application/json`


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **200** | A page of media |  -  |
| **400** | Invalid request |  -  |
| **404** | Resource not found |  -  |
| **429** | Rate limit exceeded |  * Retry-After - Seconds to wait before retrying. <br>  |

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)

