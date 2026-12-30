# ListCatalogChanges200Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**CatalogChanges**](CatalogChanges.md) |  | 

## Example

```python
from faqieh.models.list_catalog_changes200_response import ListCatalogChanges200Response

# TODO update the JSON string below
json = "{}"
# create an instance of ListCatalogChanges200Response from a JSON string
list_catalog_changes200_response_instance = ListCatalogChanges200Response.from_json(json)
# print the JSON string representation of the object
print(ListCatalogChanges200Response.to_json())

# convert the object into a dict
list_catalog_changes200_response_dict = list_catalog_changes200_response_instance.to_dict()
# create an instance of ListCatalogChanges200Response from a dict
list_catalog_changes200_response_from_dict = ListCatalogChanges200Response.from_dict(list_catalog_changes200_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


