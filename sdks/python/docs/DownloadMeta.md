# DownloadMeta


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**checkpoint** | **int** | Initialize an empty library from the first response. Advance an existing checkpoint only through catalog changes. | 
**playlist_version** | **str** | Live version of ordered membership, positions and hosted audio on playlist media pages. | [optional] 

## Example

```python
from faqieh.models.download_meta import DownloadMeta

# TODO update the JSON string below
json = "{}"
# create an instance of DownloadMeta from a JSON string
download_meta_instance = DownloadMeta.from_json(json)
# print the JSON string representation of the object
print(DownloadMeta.to_json())

# convert the object into a dict
download_meta_dict = download_meta_instance.to_dict()
# create an instance of DownloadMeta from a dict
download_meta_from_dict = DownloadMeta.from_dict(download_meta_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


