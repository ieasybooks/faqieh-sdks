# Channel

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **i64** |  | 
**name** | Option<**String**> |  | [optional]
**description** | Option<**String**> |  | [optional]
**platform** | Option<[**models::Platform**](Platform.md)> |  | [optional]
**platform_id** | Option<**String**> |  | [optional]
**source_available** | Option<**bool**> |  | [optional]
**source_unavailable_at** | Option<**chrono::DateTime<chrono::FixedOffset>**> |  | [optional]
**media_count** | Option<**i64**> |  | [optional]
**hours_count** | Option<**i64**> |  | [optional]
**playlists_count** | Option<**i64**> |  | [optional]
**speakers_count** | Option<**i64**> |  | [optional]
**platform_label** | Option<**String**> |  | [optional]
**url** | Option<**String**> | Localized Faqieh webpage URL for this channel. | [optional]
**source_url** | Option<**String**> | Original source URL; equals url when platform is faqieh. | [optional]
**profile_urls** | Option<**std::collections::HashMap<String, String>**> |  | [optional]
**cover_url** | Option<**String**> |  | [optional]
**speakers** | Option<[**Vec<models::Speaker>**](Speaker.md)> |  | [optional]

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


