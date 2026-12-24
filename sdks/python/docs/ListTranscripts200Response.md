# ListTranscripts200Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**List[TranscriptSummary]**](TranscriptSummary.md) |  | 

## Example

```python
from faqieh.models.list_transcripts200_response import ListTranscripts200Response

# TODO update the JSON string below
json = "{}"
# create an instance of ListTranscripts200Response from a JSON string
list_transcripts200_response_instance = ListTranscripts200Response.from_json(json)
# print the JSON string representation of the object
print(ListTranscripts200Response.to_json())

# convert the object into a dict
list_transcripts200_response_dict = list_transcripts200_response_instance.to_dict()
# create an instance of ListTranscripts200Response from a dict
list_transcripts200_response_from_dict = ListTranscripts200Response.from_dict(list_transcripts200_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


