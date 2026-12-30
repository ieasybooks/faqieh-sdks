# EnumFacetOption


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**value** | **str** |  | 
**label** | **str** |  | 
**count** | **int** |  | 

## Example

```python
from faqieh.models.enum_facet_option import EnumFacetOption

# TODO update the JSON string below
json = "{}"
# create an instance of EnumFacetOption from a JSON string
enum_facet_option_instance = EnumFacetOption.from_json(json)
# print the JSON string representation of the object
print(EnumFacetOption.to_json())

# convert the object into a dict
enum_facet_option_dict = enum_facet_option_instance.to_dict()
# create an instance of EnumFacetOption from a dict
enum_facet_option_from_dict = EnumFacetOption.from_dict(enum_facet_option_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


