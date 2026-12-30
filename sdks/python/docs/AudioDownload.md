# AudioDownload

Hosted audio metadata for audio_url, null for missing, empty or untyped audio. Verify the MIME type and byte count even when checksum is null. Verify MD5 only when present. Resume only if size, MIME type and checksum (including null) are unchanged and the server confirms the same strong ETag and requested byte range. Otherwise start a fresh transfer.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**bytes** | **int** |  | 
**checksum** | **str** | Active Storage Base64-encoded MD5 when available. | 
**content_type** | **str** | Audio MIME type, possibly with parameters. | 

## Example

```python
from faqieh.models.audio_download import AudioDownload

# TODO update the JSON string below
json = "{}"
# create an instance of AudioDownload from a JSON string
audio_download_instance = AudioDownload.from_json(json)
# print the JSON string representation of the object
print(AudioDownload.to_json())

# convert the object into a dict
audio_download_dict = audio_download_instance.to_dict()
# create an instance of AudioDownload from a dict
audio_download_from_dict = AudioDownload.from_dict(audio_download_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


