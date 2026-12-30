# TranscriptSummary


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**language** | **str** |  | 
**updated_at** | **datetime** | With embed&#x3D;download, the transcript version with microsecond precision. | [optional] 
**url** | **str** | Localized Faqieh webpage URL for the recording containing this transcript. | 
**segments_count** | **int** |  | [optional] 
**download_urls** | [**DownloadUrls**](DownloadUrls.md) |  | 

## Example

```python
from faqieh.models.transcript_summary import TranscriptSummary

# TODO update the JSON string below
json = "{}"
# create an instance of TranscriptSummary from a JSON string
transcript_summary_instance = TranscriptSummary.from_json(json)
# print the JSON string representation of the object
print(TranscriptSummary.to_json())

# convert the object into a dict
transcript_summary_dict = transcript_summary_instance.to_dict()
# create an instance of TranscriptSummary from a dict
transcript_summary_from_dict = TranscriptSummary.from_dict(transcript_summary_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


