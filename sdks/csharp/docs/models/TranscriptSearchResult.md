# Faqieh.Model.TranscriptSearchResult
Segment hit returned by the global /search endpoint when types includes `transcripts`. Carries enough context (`medium_id`, `medium_title`, `medium_url`, `transcript_id`, `language`, `transcript_url`) for a client to navigate back to the medium or fetch the surrounding transcript. Use `url` for a timestamped Faqieh webpage link; `medium_url` and `transcript_url` are API endpoints.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Id** | **long** |  | 
**Url** | **string** | Localized Faqieh webpage URL with t set to the segment&#39;s start time in seconds. | 
**TranscriptId** | **long** |  | 
**Language** | **string** |  | 
**MediumId** | **long** |  | 
**MediumTitle** | **string** |  | 
**MediumUrl** | **string** |  | 
**TranscriptUrl** | **string** |  | 
**Content** | **string** |  | [optional] 
**HighlightedContent** | **string** | Content with &#x60;&lt;mark&gt;&#x60; tags around query matches, as rendered by the web UI. Null when the segment is not part of a search result (for example plain transcript listings). | [optional] 
**StartTime** | **decimal** |  | [optional] 
**EndTime** | **decimal** |  | [optional] 
**FormattedTimestamp** | **string** |  | [optional] 

[[Back to Model list]](../../README.md#documentation-for-models) [[Back to API list]](../../README.md#documentation-for-api-endpoints) [[Back to README]](../../README.md)

