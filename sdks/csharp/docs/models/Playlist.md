# Faqieh.Model.Playlist

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Id** | **long** |  | 
**Revision** | **string** | Last published catalog revision, null until publication. | [optional] 
**Title** | **string** |  | [optional] 
**Description** | **string** |  | [optional] 
**Platform** | **Platform** |  | [optional] 
**PlatformId** | **string** |  | [optional] 
**DominantColor** | **string** |  | [optional] 
**PublishedAt** | **DateTime** |  | [optional] 
**SourceAvailable** | **bool** |  | [optional] 
**SourceUnavailableAt** | **DateTime** |  | [optional] 
**MediaCount** | **long** | Catalog count including pending exclusions. Use pagination.total_count on download pages for visible membership. | [optional] 
**HoursCount** | **long** |  | [optional] 
**ChannelsCount** | **long** |  | [optional] 
**SpeakersCount** | **long** |  | [optional] 
**PlatformLabel** | **string** |  | [optional] 
**Kind** | **string** | Public playlist format kind, or null when unclassified or not publicly categorized. | [optional] 
**KindLabel** | **string** | Localized display label for kind, or null when kind is null. | [optional] 
**Category** | **string** | Public subject category, or null when unclassified or not publicly categorized. | [optional] 
**CategoryLabel** | **string** | Localized display label for category, or null when category is null. | [optional] 
**Url** | **string** | Localized Faqieh webpage URL for this playlist. | [optional] 
**SourceUrl** | **string** | Original source URL; equals url when platform is faqieh. | [optional] 
**ThumbnailUrls** | **Dictionary&lt;string, string&gt;** |  | [optional] 
**Speakers** | [**List&lt;Speaker&gt;**](Speaker.md) |  | [optional] 
**Channels** | [**List&lt;Channel&gt;**](Channel.md) |  | [optional] 

[[Back to Model list]](../../README.md#documentation-for-models) [[Back to API list]](../../README.md#documentation-for-api-endpoints) [[Back to README]](../../README.md)

