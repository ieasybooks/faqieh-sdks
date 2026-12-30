# Playlist


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**revision** | **str** | Last published catalog revision, null until publication. | [optional] 
**id** | **int** |  | 
**title** | **str** |  | [optional] 
**description** | **str** |  | [optional] 
**platform** | [**Platform**](Platform.md) |  | [optional] 
**platform_id** | **str** |  | [optional] 
**dominant_color** | **str** |  | [optional] 
**published_at** | **datetime** |  | [optional] 
**source_available** | **bool** |  | [optional] 
**source_unavailable_at** | **datetime** |  | [optional] 
**media_count** | **int** | Catalog count including pending exclusions. Use pagination.total_count on download pages for visible membership. | [optional] 
**hours_count** | **int** |  | [optional] 
**channels_count** | **int** |  | [optional] 
**speakers_count** | **int** |  | [optional] 
**platform_label** | **str** |  | [optional] 
**kind** | **str** | Public playlist format kind, or null when unclassified or not publicly categorized. | [optional] 
**kind_label** | **str** | Localized display label for kind, or null when kind is null. | [optional] 
**category** | **str** | Public subject category, or null when unclassified or not publicly categorized. | [optional] 
**category_label** | **str** | Localized display label for category, or null when category is null. | [optional] 
**url** | **str** | Localized Faqieh webpage URL for this playlist. | [optional] 
**source_url** | **str** | Original source URL; equals url when platform is faqieh. | [optional] 
**thumbnail_urls** | **Dict[str, str]** |  | [optional] 
**speakers** | [**List[Speaker]**](Speaker.md) |  | [optional] 
**channels** | [**List[Channel]**](Channel.md) |  | [optional] 

## Example

```python
from faqieh.models.playlist import Playlist

# TODO update the JSON string below
json = "{}"
# create an instance of Playlist from a JSON string
playlist_instance = Playlist.from_json(json)
# print the JSON string representation of the object
print(Playlist.to_json())

# convert the object into a dict
playlist_dict = playlist_instance.to_dict()
# create an instance of Playlist from a dict
playlist_from_dict = Playlist.from_dict(playlist_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


