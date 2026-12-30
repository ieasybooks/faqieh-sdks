# ListPlaylists200Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**List[Playlist]**](Playlist.md) |  | 
**pagination** | [**Pagination**](Pagination.md) |  | 

## Example

```python
from faqieh.models.list_playlists200_response import ListPlaylists200Response

# TODO update the JSON string below
json = "{}"
# create an instance of ListPlaylists200Response from a JSON string
list_playlists200_response_instance = ListPlaylists200Response.from_json(json)
# print the JSON string representation of the object
print(ListPlaylists200Response.to_json())

# convert the object into a dict
list_playlists200_response_dict = list_playlists200_response_instance.to_dict()
# create an instance of ListPlaylists200Response from a dict
list_playlists200_response_from_dict = ListPlaylists200Response.from_dict(list_playlists200_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


