# GetTranscript200Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**TranscriptDetail**](TranscriptDetail.md) |  | 
**meta** | [**GetTranscript200ResponseMeta**](GetTranscript200ResponseMeta.md) |  | [optional] 
**pagination** | [**Pagination**](Pagination.md) |  | [optional] 

## Example

```python
from faqieh.models.get_transcript200_response import GetTranscript200Response

# TODO update the JSON string below
json = "{}"
# create an instance of GetTranscript200Response from a JSON string
get_transcript200_response_instance = GetTranscript200Response.from_json(json)
# print the JSON string representation of the object
print(GetTranscript200Response.to_json())

# convert the object into a dict
get_transcript200_response_dict = get_transcript200_response_instance.to_dict()
# create an instance of GetTranscript200Response from a dict
get_transcript200_response_from_dict = GetTranscript200Response.from_dict(get_transcript200_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


