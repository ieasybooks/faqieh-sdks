# Speaker

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **i64** |  | 
**name** | Option<**String**> |  | [optional]
**bio** | Option<**String**> |  | [optional]
**url** | Option<**String**> | Localized Faqieh webpage URL for this speaker. | [optional]
**countries** | Option<[**Vec<models::SpeakerCountriesInner>**](SpeakerCountriesInner.md)> | Country codes and localized names, ordered by ISO code. Names follow the response locale. An empty array means unassigned. | [optional]
**channels_count** | Option<**i64**> |  | [optional]
**media_count** | Option<**i64**> |  | [optional]
**playlists_count** | Option<**i64**> |  | [optional]
**hours_count** | Option<**i64**> |  | [optional]
**social_links** | Option<**std::collections::HashMap<String, String>**> |  | [optional]
**image_urls** | Option<**std::collections::HashMap<String, String>**> |  | [optional]
**channels** | Option<[**Vec<models::Channel>**](Channel.md)> |  | [optional]

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


