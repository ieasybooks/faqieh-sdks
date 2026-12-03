# ListChannels200Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**List[Channel]**](Channel.md) |  | 
**pagination** | [**Pagination**](Pagination.md) |  | 

## Example

```python
from faqieh.models.list_channels200_response import ListChannels200Response

# TODO update the JSON string below
json = "{}"
# create an instance of ListChannels200Response from a JSON string
list_channels200_response_instance = ListChannels200Response.from_json(json)
# print the JSON string representation of the object
print(ListChannels200Response.to_json())

# convert the object into a dict
list_channels200_response_dict = list_channels200_response_instance.to_dict()
# create an instance of ListChannels200Response from a dict
list_channels200_response_from_dict = ListChannels200Response.from_dict(list_channels200_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


