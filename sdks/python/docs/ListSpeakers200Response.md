# ListSpeakers200Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**List[Speaker]**](Speaker.md) |  | 
**pagination** | [**Pagination**](Pagination.md) |  | 

## Example

```python
from faqieh.models.list_speakers200_response import ListSpeakers200Response

# TODO update the JSON string below
json = "{}"
# create an instance of ListSpeakers200Response from a JSON string
list_speakers200_response_instance = ListSpeakers200Response.from_json(json)
# print the JSON string representation of the object
print(ListSpeakers200Response.to_json())

# convert the object into a dict
list_speakers200_response_dict = list_speakers200_response_instance.to_dict()
# create an instance of ListSpeakers200Response from a dict
list_speakers200_response_from_dict = ListSpeakers200Response.from_dict(list_speakers200_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


