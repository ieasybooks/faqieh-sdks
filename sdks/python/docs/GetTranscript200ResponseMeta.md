# GetTranscript200ResponseMeta


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**audio_version** | **str** |  | 
**updated_at** | **datetime** |  | 

## Example

```python
from faqieh.models.get_transcript200_response_meta import GetTranscript200ResponseMeta

# TODO update the JSON string below
json = "{}"
# create an instance of GetTranscript200ResponseMeta from a JSON string
get_transcript200_response_meta_instance = GetTranscript200ResponseMeta.from_json(json)
# print the JSON string representation of the object
print(GetTranscript200ResponseMeta.to_json())

# convert the object into a dict
get_transcript200_response_meta_dict = get_transcript200_response_meta_instance.to_dict()
# create an instance of GetTranscript200ResponseMeta from a dict
get_transcript200_response_meta_from_dict = GetTranscript200ResponseMeta.from_dict(get_transcript200_response_meta_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


