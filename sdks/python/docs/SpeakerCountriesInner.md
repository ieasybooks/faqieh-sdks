# SpeakerCountriesInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**code** | **str** | ISO 3166-1 alpha-2 code. | 
**name** | **str** |  | 

## Example

```python
from faqieh.models.speaker_countries_inner import SpeakerCountriesInner

# TODO update the JSON string below
json = "{}"
# create an instance of SpeakerCountriesInner from a JSON string
speaker_countries_inner_instance = SpeakerCountriesInner.from_json(json)
# print the JSON string representation of the object
print(SpeakerCountriesInner.to_json())

# convert the object into a dict
speaker_countries_inner_dict = speaker_countries_inner_instance.to_dict()
# create an instance of SpeakerCountriesInner from a dict
speaker_countries_inner_from_dict = SpeakerCountriesInner.from_dict(speaker_countries_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


