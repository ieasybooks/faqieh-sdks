# TranscriptSearchResult

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **i64** |  | 
**url** | **String** | Localized Faqieh webpage URL with t set to the segment's start time in seconds. | 
**content** | Option<**String**> |  | [optional]
**highlighted_content** | Option<**String**> | Content with `<mark>` tags around query matches, as rendered by the web UI. Null when the segment is not part of a search result (for example plain transcript listings). | [optional]
**start_time** | Option<**f64**> |  | [optional]
**end_time** | Option<**f64**> |  | [optional]
**formatted_timestamp** | Option<**String**> |  | [optional]
**transcript_id** | **i64** |  | 
**language** | **String** |  | 
**medium_id** | **i64** |  | 
**medium_title** | **String** |  | 
**medium_url** | **String** |  | 
**transcript_url** | **String** |  | 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


