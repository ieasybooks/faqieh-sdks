# SearchSection


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**results** | **List[object]** |  | 
**next_page** | **int** |  | 
**facets** | [**SearchSectionFacets**](SearchSectionFacets.md) |  | [optional] 

## Example

```python
from faqieh.models.search_section import SearchSection

# TODO update the JSON string below
json = "{}"
# create an instance of SearchSection from a JSON string
search_section_instance = SearchSection.from_json(json)
# print the JSON string representation of the object
print(SearchSection.to_json())

# convert the object into a dict
search_section_dict = search_section_instance.to_dict()
# create an instance of SearchSection from a dict
search_section_from_dict = SearchSection.from_dict(search_section_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


