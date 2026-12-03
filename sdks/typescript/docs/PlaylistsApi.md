# PlaylistsApi

All URIs are relative to *https://faqieh.com/api/v1*

| Method | HTTP request | Description |
|------------- | ------------- | -------------|
| [**getPlaylist**](PlaylistsApi.md#getplaylist) | **GET** /playlists/{id} | Get a playlist |
| [**listPlaylists**](PlaylistsApi.md#listplaylists) | **GET** /playlists | List playlists |



## getPlaylist

> GetPlaylist200Response getPlaylist(id, fields, embed, locale)

Get a playlist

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
    // string | Comma-separated attribute whitelist; `id` is always included. (optional)
    fields: fields_example,
    // string | Comma-separated associations to inline (e.g. `speakers,channels`). (optional)
    embed: embed_example,
    // 'ar' | 'en' (optional)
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
| **fields** | `string` | Comma-separated attribute whitelist; &#x60;id&#x60; is always included. | [Optional] [Defaults to `undefined`] |
| **embed** | `string` | Comma-separated associations to inline (e.g. &#x60;speakers,channels&#x60;). | [Optional] [Defaults to `undefined`] |
| **locale** | `ar`, `en` |  | [Optional] [Defaults to `undefined`] [Enum: ar, en] |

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

> ListPlaylists200Response listPlaylists(q, page, perPage, fields, embed, locale, includeEmpty, speakerId, channelId)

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
    // Int64 | Page number. Search-mode requests (with `q`) are clamped to page 100; `current_page` in the response reflects the served page. (optional)
    page: 789,
    // Int64 (optional)
    perPage: 789,
    // string | Comma-separated attribute whitelist; `id` is always included. (optional)
    fields: fields_example,
    // string | Comma-separated associations to inline (e.g. `speakers,channels`). (optional)
    embed: embed_example,
    // 'ar' | 'en' (optional)
    locale: locale_example,
    // boolean | Include speakers, channels, and playlists with no linked media. By default only records with media_count greater than zero are listed. (optional)
    includeEmpty: true,
    // Int64 | Filter to playlists linked to this speaker. Takes precedence over `channel_id`; an unknown id returns 404. (optional)
    speakerId: 789,
    // Int64 | Filter to playlists linked to this channel. Ignored when `speaker_id` is present; an unknown id returns 404. (optional)
    channelId: 789,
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
| **page** | `Int64` | Page number. Search-mode requests (with &#x60;q&#x60;) are clamped to page 100; &#x60;current_page&#x60; in the response reflects the served page. | [Optional] [Defaults to `undefined`] |
| **perPage** | `Int64` |  | [Optional] [Defaults to `10`] |
| **fields** | `string` | Comma-separated attribute whitelist; &#x60;id&#x60; is always included. | [Optional] [Defaults to `undefined`] |
| **embed** | `string` | Comma-separated associations to inline (e.g. &#x60;speakers,channels&#x60;). | [Optional] [Defaults to `undefined`] |
| **locale** | `ar`, `en` |  | [Optional] [Defaults to `undefined`] [Enum: ar, en] |
| **includeEmpty** | `boolean` | Include speakers, channels, and playlists with no linked media. By default only records with media_count greater than zero are listed. | [Optional] [Defaults to `undefined`] |
| **speakerId** | `Int64` | Filter to playlists linked to this speaker. Takes precedence over &#x60;channel_id&#x60;; an unknown id returns 404. | [Optional] [Defaults to `undefined`] |
| **channelId** | `Int64` | Filter to playlists linked to this channel. Ignored when &#x60;speaker_id&#x60; is present; an unknown id returns 404. | [Optional] [Defaults to `undefined`] |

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

