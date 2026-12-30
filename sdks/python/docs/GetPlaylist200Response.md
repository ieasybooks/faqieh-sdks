# GetPlaylist200Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**meta** | [**DownloadMeta**](DownloadMeta.md) |  | [optional] 
**data** | [**Playlist**](Playlist.md) |  | 

## Example

```python
from faqieh.models.get_playlist200_response import GetPlaylist200Response

# TODO update the JSON string below
json = "{}"
# create an instance of GetPlaylist200Response from a JSON string
get_playlist200_response_instance = GetPlaylist200Response.from_json(json)
# print the JSON string representation of the object
print(GetPlaylist200Response.to_json())

# convert the object into a dict
get_playlist200_response_dict = get_playlist200_response_instance.to_dict()
# create an instance of GetPlaylist200Response from a dict
get_playlist200_response_from_dict = GetPlaylist200Response.from_dict(get_playlist200_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


