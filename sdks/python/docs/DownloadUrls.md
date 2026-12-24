# DownloadUrls


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**txt** | **str** |  | 
**srt** | **str** |  | 
**pdf** | **str** |  | 

## Example

```python
from faqieh.models.download_urls import DownloadUrls

# TODO update the JSON string below
json = "{}"
# create an instance of DownloadUrls from a JSON string
download_urls_instance = DownloadUrls.from_json(json)
# print the JSON string representation of the object
print(DownloadUrls.to_json())

# convert the object into a dict
download_urls_dict = download_urls_instance.to_dict()
# create an instance of DownloadUrls from a dict
download_urls_from_dict = DownloadUrls.from_dict(download_urls_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


