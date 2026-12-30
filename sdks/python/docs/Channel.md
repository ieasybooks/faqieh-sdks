# Channel


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | 
**name** | **str** |  | [optional] 
**description** | **str** |  | [optional] 
**platform** | [**Platform**](Platform.md) |  | [optional] 
**platform_id** | **str** |  | [optional] 
**source_available** | **bool** |  | [optional] 
**source_unavailable_at** | **datetime** |  | [optional] 
**media_count** | **int** |  | [optional] 
**hours_count** | **int** |  | [optional] 
**playlists_count** | **int** |  | [optional] 
**speakers_count** | **int** |  | [optional] 
**platform_label** | **str** |  | [optional] 
**url** | **str** | Localized Faqieh webpage URL for this channel. | [optional] 
**source_url** | **str** | Original source URL; equals url when platform is faqieh. | [optional] 
**profile_urls** | **Dict[str, str]** |  | [optional] 
**cover_url** | **str** |  | [optional] 
**speakers** | [**List[Speaker]**](Speaker.md) |  | [optional] 

## Example

```python
from faqieh.models.channel import Channel

# TODO update the JSON string below
json = "{}"
# create an instance of Channel from a JSON string
channel_instance = Channel.from_json(json)
# print the JSON string representation of the object
print(Channel.to_json())

# convert the object into a dict
channel_dict = channel_instance.to_dict()
# create an instance of Channel from a dict
channel_from_dict = Channel.from_dict(channel_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


