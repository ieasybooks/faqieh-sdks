# ListMedia200Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**List[Medium]**](Medium.md) |  | 
**meta** | [**DownloadMeta**](DownloadMeta.md) |  | [optional] 
**pagination** | [**Pagination**](Pagination.md) |  | 

## Example

```python
from faqieh.models.list_media200_response import ListMedia200Response

# TODO update the JSON string below
json = "{}"
# create an instance of ListMedia200Response from a JSON string
list_media200_response_instance = ListMedia200Response.from_json(json)
# print the JSON string representation of the object
print(ListMedia200Response.to_json())

# convert the object into a dict
list_media200_response_dict = list_media200_response_instance.to_dict()
# create an instance of ListMedia200Response from a dict
list_media200_response_from_dict = ListMedia200Response.from_dict(list_media200_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


