# TranscriptDetail


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**language** | **str** |  | 
**medium_id** | **int** |  | 
**url** | **str** | Localized Faqieh webpage URL for the recording containing this transcript. | 
**segments_count** | **int** |  | 
**download_urls** | [**DownloadUrls**](DownloadUrls.md) |  | 
**segments** | [**List[TranscriptSegment]**](TranscriptSegment.md) |  | 

## Example

```python
from faqieh.models.transcript_detail import TranscriptDetail

# TODO update the JSON string below
json = "{}"
# create an instance of TranscriptDetail from a JSON string
transcript_detail_instance = TranscriptDetail.from_json(json)
# print the JSON string representation of the object
print(TranscriptDetail.to_json())

# convert the object into a dict
transcript_detail_dict = transcript_detail_instance.to_dict()
# create an instance of TranscriptDetail from a dict
transcript_detail_from_dict = TranscriptDetail.from_dict(transcript_detail_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


