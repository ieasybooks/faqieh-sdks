# CatalogChangesChangesInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** |  | 
**id** | **int** |  | 
**revision** | **str** | Opaque version or excluded. | 

## Example

```python
from faqieh.models.catalog_changes_changes_inner import CatalogChangesChangesInner

# TODO update the JSON string below
json = "{}"
# create an instance of CatalogChangesChangesInner from a JSON string
catalog_changes_changes_inner_instance = CatalogChangesChangesInner.from_json(json)
# print the JSON string representation of the object
print(CatalogChangesChangesInner.to_json())

# convert the object into a dict
catalog_changes_changes_inner_dict = catalog_changes_changes_inner_instance.to_dict()
# create an instance of CatalogChangesChangesInner from a dict
catalog_changes_changes_inner_from_dict = CatalogChangesChangesInner.from_dict(catalog_changes_changes_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


