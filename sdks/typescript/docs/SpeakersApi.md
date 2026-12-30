# SpeakersApi

All URIs are relative to *https://faqieh.com/api/v1*

| Method | HTTP request | Description |
|------------- | ------------- | -------------|
| [**getSpeaker**](SpeakersApi.md#getspeaker) | **GET** /speakers/{id} | Get a speaker |
| [**listSpeakers**](SpeakersApi.md#listspeakers) | **GET** /speakers | List speakers |



## getSpeaker

> GetSpeaker200Response getSpeaker(id, fields, embed, locale)

Get a speaker

### Example

```ts
import {
  Configuration,
  SpeakersApi,
} from '@ieasybooks/faqieh';
import type { GetSpeakerRequest } from '@ieasybooks/faqieh';

async function example() {
  console.log("🚀 Testing @ieasybooks/faqieh SDK...");
  const api = new SpeakersApi();

  const body = {
    // Int64
    id: 789,
    // string | Comma-separated attribute whitelist (e.g. `id,url`); id is always included. (optional)
    fields: fields_example,
    // string | Comma-separated associations to inline, such as `speakers,channels`. Add `download` on media and playlist details or on position-sorted playlist media pages for download metadata. In this mode, excluded media and playlist details return 404. Image URLs can point to the original file while a resized image is unavailable. (optional)
    embed: embed_example,
    // 'ar' | 'en' | Response locale (ar or en) for localized labels and webpage URLs. Defaults to ar. (optional)
    locale: locale_example,
  } satisfies GetSpeakerRequest;

  try {
    const data = await api.getSpeaker(body);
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
| **embed** | `string` | Comma-separated associations to inline, such as &#x60;speakers,channels&#x60;. Add &#x60;download&#x60; on media and playlist details or on position-sorted playlist media pages for download metadata. In this mode, excluded media and playlist details return 404. Image URLs can point to the original file while a resized image is unavailable. | [Optional] [Defaults to `undefined`] |
| **locale** | `ar`, `en` | Response locale (ar or en) for localized labels and webpage URLs. Defaults to ar. | [Optional] [Defaults to `undefined`] [Enum: ar, en] |

### Return type

[**GetSpeaker200Response**](GetSpeaker200Response.md)

### Authorization

No authorization required

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: `application/json`


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **200** | A speaker |  -  |
| **404** | Resource not found |  -  |
| **429** | Rate limit exceeded |  * Retry-After - Seconds to wait before retrying. <br>  |

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


## listSpeakers

> ListSpeakers200Response listSpeakers(q, page, perPage, fields, embed, locale, includeEmpty)

List speakers

### Example

```ts
import {
  Configuration,
  SpeakersApi,
} from '@ieasybooks/faqieh';
import type { ListSpeakersRequest } from '@ieasybooks/faqieh';

async function example() {
  console.log("🚀 Testing @ieasybooks/faqieh SDK...");
  const api = new SpeakersApi();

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
  } satisfies ListSpeakersRequest;

  try {
    const data = await api.listSpeakers(body);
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

### Return type

[**ListSpeakers200Response**](ListSpeakers200Response.md)

### Authorization

No authorization required

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: `application/json`


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **200** | A page of speakers |  -  |
| **400** | Invalid request |  -  |
| **429** | Rate limit exceeded |  * Retry-After - Seconds to wait before retrying. <br>  |

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)

