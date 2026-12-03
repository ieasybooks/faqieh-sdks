# TranscriptSearchResult

Segment hit returned by the global /search endpoint when types includes `transcripts`. Carries enough context (`medium_id`, `medium_title`, `medium_url`, `transcript_id`, `language`, `transcript_url`) for a client to navigate back to the medium or fetch the surrounding transcript. Use `url` for a timestamped Faqieh webpage link; `medium_url` and `transcript_url` are API endpoints.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | 
**url** | **str** | Localized Faqieh webpage URL with t set to the segment&#39;s start time in seconds. | 
**content** | **str** |  | [optional] 
**highlighted_content** | **str** | Content with &#x60;&lt;mark&gt;&#x60; tags around query matches, as rendered by the web UI. Null when the segment is not part of a search result (for example plain transcript listings). | [optional] 
**start_time** | **float** |  | [optional] 
**end_time** | **float** |  | [optional] 
**formatted_timestamp** | **str** |  | [optional] 
**transcript_id** | **int** |  | 
**language** | **str** |  | 
**medium_id** | **int** |  | 
**medium_title** | **str** |  | 
**medium_url** | **str** |  | 
**transcript_url** | **str** |  | 

## Example

```python
from faqieh.models.transcript_search_result import TranscriptSearchResult

# TODO update the JSON string below
json = "{}"
# create an instance of TranscriptSearchResult from a JSON string
transcript_search_result_instance = TranscriptSearchResult.from_json(json)
# print the JSON string representation of the object
print(TranscriptSearchResult.to_json())

# convert the object into a dict
transcript_search_result_dict = transcript_search_result_instance.to_dict()
# create an instance of TranscriptSearchResult from a dict
transcript_search_result_from_dict = TranscriptSearchResult.from_dict(transcript_search_result_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


