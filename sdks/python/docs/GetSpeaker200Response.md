# GetSpeaker200Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**Speaker**](Speaker.md) |  | 

## Example

```python
from faqieh.models.get_speaker200_response import GetSpeaker200Response

# TODO update the JSON string below
json = "{}"
# create an instance of GetSpeaker200Response from a JSON string
get_speaker200_response_instance = GetSpeaker200Response.from_json(json)
# print the JSON string representation of the object
print(GetSpeaker200Response.to_json())

# convert the object into a dict
get_speaker200_response_dict = get_speaker200_response_instance.to_dict()
# create an instance of GetSpeaker200Response from a dict
get_speaker200_response_from_dict = GetSpeaker200Response.from_dict(get_speaker200_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


