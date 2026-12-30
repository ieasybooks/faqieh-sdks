# Medium


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**revision** | **str** | Last published catalog revision, null until publication. | [optional] 
**playlist_position** | **int** |  | [optional] 
**download** | [**AudioDownload**](AudioDownload.md) |  | [optional] 
**id** | **int** |  | 
**title** | **str** |  | [optional] 
**description** | **str** |  | [optional] 
**platform** | [**Platform**](Platform.md) |  | [optional] 
**platform_id** | **str** |  | [optional] 
**audio_url** | **str** |  | [optional] 
**audio_version** | **str** | Opaque recording identity on media detail with embed&#x3D;download. Stable across URL changes. | [optional] 
**duration** | **int** |  | [optional] 
**published_at** | **datetime** |  | [optional] 
**source_available** | **bool** |  | [optional] 
**source_unavailable_at** | **datetime** |  | [optional] 
**speakers_count** | **int** |  | [optional] 
**channels_count** | **int** |  | [optional] 
**playlists_count** | **int** | Catalog count including pending exclusions. With embed&#x3D;playlists,download use the playlists array for visible memberships. | [optional] 
**platform_label** | **str** |  | [optional] 
**url** | **str** | Localized Faqieh webpage URL for this recording. | [optional] 
**source_url** | **str** | Original source URL; equals url when platform is faqieh. | [optional] 
**duration_label** | **str** |  | [optional] 
**has_audio** | **bool** |  | [optional] 
**has_transcript** | **bool** |  | [optional] 
**thumbnail_urls** | **Dict[str, str]** |  | [optional] 
**transcripts** | [**List[TranscriptSummary]**](TranscriptSummary.md) |  | [optional] 
**speakers** | [**List[Speaker]**](Speaker.md) |  | [optional] 
**channels** | [**List[Channel]**](Channel.md) |  | [optional] 
**playlists** | [**List[Playlist]**](Playlist.md) |  | [optional] 

## Example

```python
from faqieh.models.medium import Medium

# TODO update the JSON string below
json = "{}"
# create an instance of Medium from a JSON string
medium_instance = Medium.from_json(json)
# print the JSON string representation of the object
print(Medium.to_json())

# convert the object into a dict
medium_dict = medium_instance.to_dict()
# create an instance of Medium from a dict
medium_from_dict = Medium.from_dict(medium_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


