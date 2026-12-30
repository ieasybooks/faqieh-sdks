# CatalogChanges


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**checkpoint** | **int** |  | 
**mode** | **str** |  | 
**next_cursor** | **str** |  | 
**changes** | [**List[CatalogChangesChangesInner]**](CatalogChangesChangesInner.md) |  | 

## Example

```python
from faqieh.models.catalog_changes import CatalogChanges

# TODO update the JSON string below
json = "{}"
# create an instance of CatalogChanges from a JSON string
catalog_changes_instance = CatalogChanges.from_json(json)
# print the JSON string representation of the object
print(CatalogChanges.to_json())

# convert the object into a dict
catalog_changes_dict = catalog_changes_instance.to_dict()
# create an instance of CatalogChanges from a dict
catalog_changes_from_dict = CatalogChanges.from_dict(catalog_changes_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


