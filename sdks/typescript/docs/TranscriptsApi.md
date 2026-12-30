# TranscriptsApi

All URIs are relative to *https://faqieh.com/api/v1*

| Method | HTTP request | Description |
|------------- | ------------- | -------------|
| [**downloadTranscript**](TranscriptsApi.md#downloadtranscript) | **GET** /media/{medium_id}/transcripts/{language}/download.{format} | Download a transcript as text, SRT, or PDF |
| [**getTranscript**](TranscriptsApi.md#gettranscript) | **GET** /media/{medium_id}/transcripts/{language} | Get a transcript with its segments |
| [**listTranscripts**](TranscriptsApi.md#listtranscripts) | **GET** /media/{medium_id}/transcripts | List a medium\&#39;s transcripts |



## downloadTranscript

> Blob downloadTranscript(mediumId, language, format)

Download a transcript as text, SRT, or PDF

Text and SRT are generated on the fly. The PDF is rendered asynchronously and cached: when it is not yet ready the endpoint returns &#x60;202 Accepted&#x60; with a &#x60;preparing&#x60; status and &#x60;Retry-After: 15&#x60;. Wait at least 15 seconds before polling. All formats share the 10/minute export allowance with full transcript JSON responses. 

### Example

```ts
import {
  Configuration,
  TranscriptsApi,
} from '@ieasybooks/faqieh';
import type { DownloadTranscriptRequest } from '@ieasybooks/faqieh';

async function example() {
  console.log("🚀 Testing @ieasybooks/faqieh SDK...");
  const api = new TranscriptsApi();

  const body = {
    // Int64
    mediumId: 789,
    // string | Two-letter language code (e.g. `ar`, `en`).
    language: language_example,
    // 'txt' | 'srt' | 'pdf' | File format.
    format: format_example,
  } satisfies DownloadTranscriptRequest;

  try {
    const data = await api.downloadTranscript(body);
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
| **mediumId** | `Int64` |  | [Defaults to `undefined`] |
| **language** | `string` | Two-letter language code (e.g. &#x60;ar&#x60;, &#x60;en&#x60;). | [Defaults to `undefined`] |
| **format** | `txt`, `srt`, `pdf` | File format. | [Defaults to `undefined`] [Enum: txt, srt, pdf] |

### Return type

**Blob**

### Authorization

No authorization required

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: `text/plain`, `application/pdf`, `application/json`


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **200** | The transcript file |  -  |
| **202** | The PDF is being generated; retry after 15 seconds. |  * Retry-After - Seconds to wait before polling again. <br>  |
| **404** | Resource not found |  -  |
| **429** | Rate limit exceeded |  * Retry-After - Seconds to wait before retrying. <br>  |

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


## getTranscript

> GetTranscript200Response getTranscript(mediumId, language, q, page, perPage, fields, full, embed)

Get a transcript with its segments

Segments are paginated by default. Pass &#x60;?full&#x3D;true&#x60; to return every segment inline (no &#x60;pagination&#x60;), or &#x60;?q&#x3D;&#x60; to search within the transcript (returns a cursor-style &#x60;pagination.next_page&#x60;). With &#x60;full&#x3D;true&amp;embed&#x3D;download&#x60;, compare both values in &#x60;meta&#x60; with the downloaded media detail before replacing timed text. A search takes precedence. 

### Example

```ts
import {
  Configuration,
  TranscriptsApi,
} from '@ieasybooks/faqieh';
import type { GetTranscriptRequest } from '@ieasybooks/faqieh';

async function example() {
  console.log("🚀 Testing @ieasybooks/faqieh SDK...");
  const api = new TranscriptsApi();

  const body = {
    // Int64
    mediumId: 789,
    // string | Two-letter language code (e.g. `ar`, `en`).
    language: language_example,
    // string | Full-text query (minimum 3 searchable characters, maximum 500 characters including whitespace). (optional)
    q: q_example,
    // Int64 | Page number. Search-mode requests (with q) are clamped to page 100; current_page in the response reflects the served page. (optional)
    page: 789,
    // Int64 (optional)
    perPage: 789,
    // string | Comma-separated attribute whitelist (e.g. `id,url`); id is always included. (optional)
    fields: fields_example,
    // boolean | Return all segments inline without pagination. (optional)
    full: true,
    // 'download' | Include recording and transcript versions with a full transcript. (optional)
    embed: embed_example,
  } satisfies GetTranscriptRequest;

  try {
    const data = await api.getTranscript(body);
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
| **mediumId** | `Int64` |  | [Defaults to `undefined`] |
| **language** | `string` | Two-letter language code (e.g. &#x60;ar&#x60;, &#x60;en&#x60;). | [Defaults to `undefined`] |
| **q** | `string` | Full-text query (minimum 3 searchable characters, maximum 500 characters including whitespace). | [Optional] [Defaults to `undefined`] |
| **page** | `Int64` | Page number. Search-mode requests (with q) are clamped to page 100; current_page in the response reflects the served page. | [Optional] [Defaults to `undefined`] |
| **perPage** | `Int64` |  | [Optional] [Defaults to `10`] |
| **fields** | `string` | Comma-separated attribute whitelist (e.g. &#x60;id,url&#x60;); id is always included. | [Optional] [Defaults to `undefined`] |
| **full** | `boolean` | Return all segments inline without pagination. | [Optional] [Defaults to `undefined`] |
| **embed** | `download` | Include recording and transcript versions with a full transcript. | [Optional] [Defaults to `undefined`] [Enum: download] |

### Return type

[**GetTranscript200Response**](GetTranscript200Response.md)

### Authorization

No authorization required

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: `application/json`


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **200** | A transcript with segments |  -  |
| **400** | Invalid request |  -  |
| **404** | Resource not found |  -  |
| **429** | Rate limit exceeded |  * Retry-After - Seconds to wait before retrying. <br>  |

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


## listTranscripts

> ListTranscripts200Response listTranscripts(mediumId, locale)

List a medium\&#39;s transcripts

### Example

```ts
import {
  Configuration,
  TranscriptsApi,
} from '@ieasybooks/faqieh';
import type { ListTranscriptsRequest } from '@ieasybooks/faqieh';

async function example() {
  console.log("🚀 Testing @ieasybooks/faqieh SDK...");
  const api = new TranscriptsApi();

  const body = {
    // Int64
    mediumId: 789,
    // 'ar' | 'en' | Response locale (ar or en) for localized labels and webpage URLs. Defaults to ar. (optional)
    locale: locale_example,
  } satisfies ListTranscriptsRequest;

  try {
    const data = await api.listTranscripts(body);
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
| **mediumId** | `Int64` |  | [Defaults to `undefined`] |
| **locale** | `ar`, `en` | Response locale (ar or en) for localized labels and webpage URLs. Defaults to ar. | [Optional] [Defaults to `undefined`] [Enum: ar, en] |

### Return type

[**ListTranscripts200Response**](ListTranscripts200Response.md)

### Authorization

No authorization required

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: `application/json`


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **200** | Available transcripts for the medium |  -  |
| **404** | Resource not found |  -  |
| **429** | Rate limit exceeded |  * Retry-After - Seconds to wait before retrying. <br>  |

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)

