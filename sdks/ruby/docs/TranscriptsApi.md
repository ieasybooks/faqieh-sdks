# Faqieh::TranscriptsApi

All URIs are relative to *https://faqieh.com/api/v1*

| Method | HTTP request | Description |
| ------ | ------------ | ----------- |
| [**download_transcript**](TranscriptsApi.md#download_transcript) | **GET** /media/{medium_id}/transcripts/{language}/download.{format} | Download a transcript as text, SRT, or PDF |
| [**get_transcript**](TranscriptsApi.md#get_transcript) | **GET** /media/{medium_id}/transcripts/{language} | Get a transcript with its segments |
| [**list_transcripts**](TranscriptsApi.md#list_transcripts) | **GET** /media/{medium_id}/transcripts | List a medium&#39;s transcripts |


## download_transcript

> File download_transcript(medium_id, language, format)

Download a transcript as text, SRT, or PDF

Text and SRT are generated on the fly. The PDF is rendered asynchronously and cached: when it is not yet ready the endpoint returns `202 Accepted` with a `preparing` status and `Retry-After: 15`. Wait at least 15 seconds before polling. All formats share the 10/minute export allowance with full transcript JSON responses. 

### Examples

```ruby
require 'time'
require 'faqieh'

api_instance = Faqieh::TranscriptsApi.new
medium_id = 789 # Integer | 
language = 'language_example' # String | Two-letter language code (e.g. `ar`, `en`).
format = 'txt' # String | File format.

begin
  # Download a transcript as text, SRT, or PDF
  result = api_instance.download_transcript(medium_id, language, format)
  p result
rescue Faqieh::ApiError => e
  puts "Error when calling TranscriptsApi->download_transcript: #{e}"
end
```

#### Using the download_transcript_with_http_info variant

This returns an Array which contains the response data, status code and headers.

> <Array(File, Integer, Hash)> download_transcript_with_http_info(medium_id, language, format)

```ruby
begin
  # Download a transcript as text, SRT, or PDF
  data, status_code, headers = api_instance.download_transcript_with_http_info(medium_id, language, format)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => File
rescue Faqieh::ApiError => e
  puts "Error when calling TranscriptsApi->download_transcript_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **medium_id** | **Integer** |  |  |
| **language** | **String** | Two-letter language code (e.g. &#x60;ar&#x60;, &#x60;en&#x60;). |  |
| **format** | **String** | File format. |  |

### Return type

**File**

### Authorization

No authorization required

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: text/plain, application/pdf, application/json


## get_transcript

> <GetTranscript200Response> get_transcript(medium_id, language, opts)

Get a transcript with its segments

Segments are paginated by default. Pass `?full=true` to return every segment inline (no `pagination`), or `?q=` to search within the transcript (returns a cursor-style `pagination.next_page`). With `full=true&embed=download`, compare both values in `meta` with the downloaded media detail before replacing timed text. A search takes precedence. 

### Examples

```ruby
require 'time'
require 'faqieh'

api_instance = Faqieh::TranscriptsApi.new
medium_id = 789 # Integer | 
language = 'language_example' # String | Two-letter language code (e.g. `ar`, `en`).
opts = {
  q: 'q_example', # String | Full-text query (minimum 3 searchable characters, maximum 500 characters including whitespace).
  page: 789, # Integer | Page number. Search-mode requests (with q) are clamped to page 100; current_page in the response reflects the served page.
  per_page: 789, # Integer | 
  fields: 'fields_example', # String | Comma-separated attribute whitelist (e.g. `id,url`); id is always included.
  full: true, # Boolean | Return all segments inline without pagination.
  embed: 'download' # String | Include recording and transcript versions with a full transcript.
}

begin
  # Get a transcript with its segments
  result = api_instance.get_transcript(medium_id, language, opts)
  p result
rescue Faqieh::ApiError => e
  puts "Error when calling TranscriptsApi->get_transcript: #{e}"
end
```

#### Using the get_transcript_with_http_info variant

This returns an Array which contains the response data, status code and headers.

> <Array(<GetTranscript200Response>, Integer, Hash)> get_transcript_with_http_info(medium_id, language, opts)

```ruby
begin
  # Get a transcript with its segments
  data, status_code, headers = api_instance.get_transcript_with_http_info(medium_id, language, opts)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => <GetTranscript200Response>
rescue Faqieh::ApiError => e
  puts "Error when calling TranscriptsApi->get_transcript_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **medium_id** | **Integer** |  |  |
| **language** | **String** | Two-letter language code (e.g. &#x60;ar&#x60;, &#x60;en&#x60;). |  |
| **q** | **String** | Full-text query (minimum 3 searchable characters, maximum 500 characters including whitespace). | [optional] |
| **page** | **Integer** | Page number. Search-mode requests (with q) are clamped to page 100; current_page in the response reflects the served page. | [optional] |
| **per_page** | **Integer** |  | [optional][default to 10] |
| **fields** | **String** | Comma-separated attribute whitelist (e.g. &#x60;id,url&#x60;); id is always included. | [optional] |
| **full** | **Boolean** | Return all segments inline without pagination. | [optional] |
| **embed** | **String** | Include recording and transcript versions with a full transcript. | [optional] |

### Return type

[**GetTranscript200Response**](GetTranscript200Response.md)

### Authorization

No authorization required

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json


## list_transcripts

> <ListTranscripts200Response> list_transcripts(medium_id, opts)

List a medium's transcripts

### Examples

```ruby
require 'time'
require 'faqieh'

api_instance = Faqieh::TranscriptsApi.new
medium_id = 789 # Integer | 
opts = {
  locale: 'ar' # String | Response locale (ar or en) for localized labels and webpage URLs. Defaults to ar.
}

begin
  # List a medium's transcripts
  result = api_instance.list_transcripts(medium_id, opts)
  p result
rescue Faqieh::ApiError => e
  puts "Error when calling TranscriptsApi->list_transcripts: #{e}"
end
```

#### Using the list_transcripts_with_http_info variant

This returns an Array which contains the response data, status code and headers.

> <Array(<ListTranscripts200Response>, Integer, Hash)> list_transcripts_with_http_info(medium_id, opts)

```ruby
begin
  # List a medium's transcripts
  data, status_code, headers = api_instance.list_transcripts_with_http_info(medium_id, opts)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => <ListTranscripts200Response>
rescue Faqieh::ApiError => e
  puts "Error when calling TranscriptsApi->list_transcripts_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **medium_id** | **Integer** |  |  |
| **locale** | **String** | Response locale (ar or en) for localized labels and webpage URLs. Defaults to ar. | [optional] |

### Return type

[**ListTranscripts200Response**](ListTranscripts200Response.md)

### Authorization

No authorization required

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

