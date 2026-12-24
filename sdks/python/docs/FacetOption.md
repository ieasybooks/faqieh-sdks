# FacetOption


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | 
**name** | **str** |  | 
**count** | **int** |  | 

## Example

```python
from faqieh.models.facet_option import FacetOption

# TODO update the JSON string below
json = "{}"
# create an instance of FacetOption from a JSON string
facet_option_instance = FacetOption.from_json(json)
# print the JSON string representation of the object
print(FacetOption.to_json())

# convert the object into a dict
facet_option_dict = facet_option_instance.to_dict()
# create an instance of FacetOption from a dict
facet_option_from_dict = FacetOption.from_dict(facet_option_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


