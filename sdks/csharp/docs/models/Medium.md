# Faqieh.Model.Medium

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Id** | **long** |  | 
**Revision** | **string** | Last published catalog revision, null until publication. | [optional] 
**PlaylistPosition** | **long** |  | [optional] 
**Download** | [**AudioDownload**](AudioDownload.md) |  | [optional] 
**Title** | **string** |  | [optional] 
**Description** | **string** |  | [optional] 
**Platform** | **Platform** |  | [optional] 
**PlatformId** | **string** |  | [optional] 
**AudioUrl** | **string** |  | [optional] 
**AudioVersion** | **string** | Opaque recording identity on media detail with embed&#x3D;download. Stable across URL changes. | [optional] 
**Duration** | **long** |  | [optional] 
**PublishedAt** | **DateTime** |  | [optional] 
**SourceAvailable** | **bool** |  | [optional] 
**SourceUnavailableAt** | **DateTime** |  | [optional] 
**SpeakersCount** | **long** |  | [optional] 
**ChannelsCount** | **long** |  | [optional] 
**PlaylistsCount** | **long** | Catalog count including pending exclusions. With embed&#x3D;playlists,download use the playlists array for visible memberships. | [optional] 
**PlatformLabel** | **string** |  | [optional] 
**Url** | **string** | Localized Faqieh webpage URL for this recording. | [optional] 
**SourceUrl** | **string** | Original source URL; equals url when platform is faqieh. | [optional] 
**DurationLabel** | **string** |  | [optional] 
**HasAudio** | **bool** |  | [optional] 
**HasTranscript** | **bool** |  | [optional] 
**ThumbnailUrls** | **Dictionary&lt;string, string&gt;** |  | [optional] 
**Transcripts** | [**List&lt;TranscriptSummary&gt;**](TranscriptSummary.md) |  | [optional] 
**Speakers** | [**List&lt;Speaker&gt;**](Speaker.md) |  | [optional] 
**Channels** | [**List&lt;Channel&gt;**](Channel.md) |  | [optional] 
**Playlists** | [**List&lt;Playlist&gt;**](Playlist.md) |  | [optional] 

[[Back to Model list]](../../README.md#documentation-for-models) [[Back to API list]](../../README.md#documentation-for-api-endpoints) [[Back to README]](../../README.md)

