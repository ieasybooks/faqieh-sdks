# TranscriptSegment


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | 
**url** | **str** | Localized Faqieh webpage URL with t set to the segment&#39;s start time in seconds. | [optional] 
**content** | **str** |  | [optional] 
**highlighted_content** | **str** | Content with &#x60;&lt;mark&gt;&#x60; tags around query matches, as rendered by the web UI. Null when the segment is not part of a search result (for example plain transcript listings). | [optional] 
**start_time** | **float** |  | [optional] 
**end_time** | **float** |  | [optional] 
**formatted_timestamp** | **str** |  | [optional] 

## Example

```python
from faqieh.models.transcript_segment import TranscriptSegment

# TODO update the JSON string below
json = "{}"
# create an instance of TranscriptSegment from a JSON string
transcript_segment_instance = TranscriptSegment.from_json(json)
# print the JSON string representation of the object
print(TranscriptSegment.to_json())

# convert the object into a dict
transcript_segment_dict = transcript_segment_instance.to_dict()
# create an instance of TranscriptSegment from a dict
transcript_segment_from_dict = TranscriptSegment.from_dict(transcript_segment_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


