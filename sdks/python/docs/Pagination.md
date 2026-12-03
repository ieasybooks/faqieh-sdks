# Pagination

Page metadata. Collection and default transcript responses include the full set; transcript search responses include only `next_page`. In search mode `total_pages` is capped at 100 and `next_page` is null on the last served page, while `total_count` (and the `X-Total-Count` header) keep the full hit count — so `total_pages` can be smaller than `ceil(total_count / per_page)` on deep result sets.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**current_page** | **int** |  | [optional] 
**per_page** | **int** |  | [optional] 
**total_count** | **int** |  | [optional] 
**total_pages** | **int** |  | [optional] 
**next_page** | **int** |  | [optional] 
**prev_page** | **int** |  | [optional] 

## Example

```python
from faqieh.models.pagination import Pagination

# TODO update the JSON string below
json = "{}"
# create an instance of Pagination from a JSON string
pagination_instance = Pagination.from_json(json)
# print the JSON string representation of the object
print(Pagination.to_json())

# convert the object into a dict
pagination_dict = pagination_instance.to_dict()
# create an instance of Pagination from a dict
pagination_from_dict = Pagination.from_dict(pagination_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


