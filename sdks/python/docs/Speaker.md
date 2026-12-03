# Speaker


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | 
**name** | **str** |  | [optional] 
**bio** | **str** |  | [optional] 
**url** | **str** | Localized Faqieh webpage URL for this speaker. | [optional] 
**countries** | [**List[SpeakerCountriesInner]**](SpeakerCountriesInner.md) | Country codes and localized names, ordered by ISO code. Names follow the response locale. An empty array means unassigned. | [optional] 
**channels_count** | **int** |  | [optional] 
**media_count** | **int** |  | [optional] 
**playlists_count** | **int** |  | [optional] 
**hours_count** | **int** |  | [optional] 
**social_links** | **Dict[str, str]** |  | [optional] 
**image_urls** | **Dict[str, str]** |  | [optional] 
**channels** | [**List[Channel]**](Channel.md) |  | [optional] 

## Example

```python
from faqieh.models.speaker import Speaker

# TODO update the JSON string below
json = "{}"
# create an instance of Speaker from a JSON string
speaker_instance = Speaker.from_json(json)
# print the JSON string representation of the object
print(Speaker.to_json())

# convert the object into a dict
speaker_dict = speaker_instance.to_dict()
# create an instance of Speaker from a dict
speaker_from_dict = Speaker.from_dict(speaker_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


