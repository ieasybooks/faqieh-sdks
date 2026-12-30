# Medium

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**revision** | Option<**String**> | Last published catalog revision, null until publication. | [optional]
**playlist_position** | Option<**i64**> |  | [optional]
**download** | Option<[**models::AudioDownload**](AudioDownload.md)> |  | [optional]
**id** | **i64** |  | 
**title** | Option<**String**> |  | [optional]
**description** | Option<**String**> |  | [optional]
**platform** | Option<[**models::Platform**](Platform.md)> |  | [optional]
**platform_id** | Option<**String**> |  | [optional]
**audio_url** | Option<**String**> |  | [optional]
**audio_version** | Option<**String**> | Opaque recording identity on media detail with embed=download. Stable across URL changes. | [optional]
**duration** | Option<**i64**> |  | [optional]
**published_at** | Option<**chrono::DateTime<chrono::FixedOffset>**> |  | [optional]
**source_available** | Option<**bool**> |  | [optional]
**source_unavailable_at** | Option<**chrono::DateTime<chrono::FixedOffset>**> |  | [optional]
**speakers_count** | Option<**i64**> |  | [optional]
**channels_count** | Option<**i64**> |  | [optional]
**playlists_count** | Option<**i64**> | Catalog count including pending exclusions. With embed=playlists,download use the playlists array for visible memberships. | [optional]
**platform_label** | Option<**String**> |  | [optional]
**url** | Option<**String**> | Localized Faqieh webpage URL for this recording. | [optional]
**source_url** | Option<**String**> | Original source URL; equals url when platform is faqieh. | [optional]
**duration_label** | Option<**String**> |  | [optional]
**has_audio** | Option<**bool**> |  | [optional]
**has_transcript** | Option<**bool**> |  | [optional]
**thumbnail_urls** | Option<**std::collections::HashMap<String, String>**> |  | [optional]
**transcripts** | Option<[**Vec<models::TranscriptSummary>**](TranscriptSummary.md)> |  | [optional]
**speakers** | Option<[**Vec<models::Speaker>**](Speaker.md)> |  | [optional]
**channels** | Option<[**Vec<models::Channel>**](Channel.md)> |  | [optional]
**playlists** | Option<[**Vec<models::Playlist>**](Playlist.md)> |  | [optional]

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


