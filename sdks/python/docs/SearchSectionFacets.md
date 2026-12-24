# SearchSectionFacets

Present only with `?facets=true`, and only on the filterable sections (`media`, `playlists`, `transcripts`). `playlists` appears only on `media` and `transcripts`.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**speakers** | [**List[FacetOption]**](FacetOption.md) |  | 
**playlists** | [**List[FacetOption]**](FacetOption.md) |  | [optional] 
**channels** | [**List[FacetOption]**](FacetOption.md) |  | 
**kinds** | [**List[EnumFacetOption]**](EnumFacetOption.md) |  | 
**categories** | [**List[EnumFacetOption]**](EnumFacetOption.md) |  | 

## Example

```python
from faqieh.models.search_section_facets import SearchSectionFacets

# TODO update the JSON string below
json = "{}"
# create an instance of SearchSectionFacets from a JSON string
search_section_facets_instance = SearchSectionFacets.from_json(json)
# print the JSON string representation of the object
print(SearchSectionFacets.to_json())

# convert the object into a dict
search_section_facets_dict = search_section_facets_instance.to_dict()
# create an instance of SearchSectionFacets from a dict
search_section_facets_from_dict = SearchSectionFacets.from_dict(search_section_facets_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


