# Playlist

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Id** | **int64** |  | 
**Title** | Pointer to **string** |  | [optional] 
**Description** | Pointer to **NullableString** |  | [optional] 
**Platform** | Pointer to [**Platform**](Platform.md) |  | [optional] 
**PlatformId** | Pointer to **string** |  | [optional] 
**DominantColor** | Pointer to **NullableString** |  | [optional] 
**PublishedAt** | Pointer to **NullableTime** |  | [optional] 
**SourceAvailable** | Pointer to **bool** |  | [optional] 
**SourceUnavailableAt** | Pointer to **NullableTime** |  | [optional] 
**MediaCount** | Pointer to **int64** |  | [optional] 
**HoursCount** | Pointer to **int64** |  | [optional] 
**ChannelsCount** | Pointer to **int64** |  | [optional] 
**SpeakersCount** | Pointer to **int64** |  | [optional] 
**PlatformLabel** | Pointer to **string** |  | [optional] 
**Url** | Pointer to **string** | Localized Faqieh webpage URL for this playlist. | [optional] 
**SourceUrl** | Pointer to **string** | Original source URL; equals url when platform is faqieh. | [optional] 
**ThumbnailUrls** | Pointer to **map[string]string** |  | [optional] 
**Speakers** | Pointer to [**[]Speaker**](Speaker.md) |  | [optional] 
**Channels** | Pointer to [**[]Channel**](Channel.md) |  | [optional] 

## Methods

### NewPlaylist

`func NewPlaylist(id int64, ) *Playlist`

NewPlaylist instantiates a new Playlist object
This constructor will assign default values to properties that have it defined,
and makes sure properties required by API are set, but the set of arguments
will change when the set of required properties is changed

### NewPlaylistWithDefaults

`func NewPlaylistWithDefaults() *Playlist`

NewPlaylistWithDefaults instantiates a new Playlist object
This constructor will only assign default values to properties that have it defined,
but it doesn't guarantee that properties required by API are set

### GetId

`func (o *Playlist) GetId() int64`

GetId returns the Id field if non-nil, zero value otherwise.

### GetIdOk

`func (o *Playlist) GetIdOk() (*int64, bool)`

GetIdOk returns a tuple with the Id field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetId

`func (o *Playlist) SetId(v int64)`

SetId sets Id field to given value.


### GetTitle

`func (o *Playlist) GetTitle() string`

GetTitle returns the Title field if non-nil, zero value otherwise.

### GetTitleOk

`func (o *Playlist) GetTitleOk() (*string, bool)`

GetTitleOk returns a tuple with the Title field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetTitle

`func (o *Playlist) SetTitle(v string)`

SetTitle sets Title field to given value.

### HasTitle

`func (o *Playlist) HasTitle() bool`

HasTitle returns a boolean if a field has been set.

### GetDescription

`func (o *Playlist) GetDescription() string`

GetDescription returns the Description field if non-nil, zero value otherwise.

### GetDescriptionOk

`func (o *Playlist) GetDescriptionOk() (*string, bool)`

GetDescriptionOk returns a tuple with the Description field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetDescription

`func (o *Playlist) SetDescription(v string)`

SetDescription sets Description field to given value.

### HasDescription

`func (o *Playlist) HasDescription() bool`

HasDescription returns a boolean if a field has been set.

### SetDescriptionNil

`func (o *Playlist) SetDescriptionNil(b bool)`

 SetDescriptionNil sets the value for Description to be an explicit nil

### UnsetDescription
`func (o *Playlist) UnsetDescription()`

UnsetDescription ensures that no value is present for Description, not even an explicit nil
### GetPlatform

`func (o *Playlist) GetPlatform() Platform`

GetPlatform returns the Platform field if non-nil, zero value otherwise.

### GetPlatformOk

`func (o *Playlist) GetPlatformOk() (*Platform, bool)`

GetPlatformOk returns a tuple with the Platform field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetPlatform

`func (o *Playlist) SetPlatform(v Platform)`

SetPlatform sets Platform field to given value.

### HasPlatform

`func (o *Playlist) HasPlatform() bool`

HasPlatform returns a boolean if a field has been set.

### GetPlatformId

`func (o *Playlist) GetPlatformId() string`

GetPlatformId returns the PlatformId field if non-nil, zero value otherwise.

### GetPlatformIdOk

`func (o *Playlist) GetPlatformIdOk() (*string, bool)`

GetPlatformIdOk returns a tuple with the PlatformId field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetPlatformId

`func (o *Playlist) SetPlatformId(v string)`

SetPlatformId sets PlatformId field to given value.

### HasPlatformId

`func (o *Playlist) HasPlatformId() bool`

HasPlatformId returns a boolean if a field has been set.

### GetDominantColor

`func (o *Playlist) GetDominantColor() string`

GetDominantColor returns the DominantColor field if non-nil, zero value otherwise.

### GetDominantColorOk

`func (o *Playlist) GetDominantColorOk() (*string, bool)`

GetDominantColorOk returns a tuple with the DominantColor field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetDominantColor

`func (o *Playlist) SetDominantColor(v string)`

SetDominantColor sets DominantColor field to given value.

### HasDominantColor

`func (o *Playlist) HasDominantColor() bool`

HasDominantColor returns a boolean if a field has been set.

### SetDominantColorNil

`func (o *Playlist) SetDominantColorNil(b bool)`

 SetDominantColorNil sets the value for DominantColor to be an explicit nil

### UnsetDominantColor
`func (o *Playlist) UnsetDominantColor()`

UnsetDominantColor ensures that no value is present for DominantColor, not even an explicit nil
### GetPublishedAt

`func (o *Playlist) GetPublishedAt() time.Time`

GetPublishedAt returns the PublishedAt field if non-nil, zero value otherwise.

### GetPublishedAtOk

`func (o *Playlist) GetPublishedAtOk() (*time.Time, bool)`

GetPublishedAtOk returns a tuple with the PublishedAt field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetPublishedAt

`func (o *Playlist) SetPublishedAt(v time.Time)`

SetPublishedAt sets PublishedAt field to given value.

### HasPublishedAt

`func (o *Playlist) HasPublishedAt() bool`

HasPublishedAt returns a boolean if a field has been set.

### SetPublishedAtNil

`func (o *Playlist) SetPublishedAtNil(b bool)`

 SetPublishedAtNil sets the value for PublishedAt to be an explicit nil

### UnsetPublishedAt
`func (o *Playlist) UnsetPublishedAt()`

UnsetPublishedAt ensures that no value is present for PublishedAt, not even an explicit nil
### GetSourceAvailable

`func (o *Playlist) GetSourceAvailable() bool`

GetSourceAvailable returns the SourceAvailable field if non-nil, zero value otherwise.

### GetSourceAvailableOk

`func (o *Playlist) GetSourceAvailableOk() (*bool, bool)`

GetSourceAvailableOk returns a tuple with the SourceAvailable field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetSourceAvailable

`func (o *Playlist) SetSourceAvailable(v bool)`

SetSourceAvailable sets SourceAvailable field to given value.

### HasSourceAvailable

`func (o *Playlist) HasSourceAvailable() bool`

HasSourceAvailable returns a boolean if a field has been set.

### GetSourceUnavailableAt

`func (o *Playlist) GetSourceUnavailableAt() time.Time`

GetSourceUnavailableAt returns the SourceUnavailableAt field if non-nil, zero value otherwise.

### GetSourceUnavailableAtOk

`func (o *Playlist) GetSourceUnavailableAtOk() (*time.Time, bool)`

GetSourceUnavailableAtOk returns a tuple with the SourceUnavailableAt field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetSourceUnavailableAt

`func (o *Playlist) SetSourceUnavailableAt(v time.Time)`

SetSourceUnavailableAt sets SourceUnavailableAt field to given value.

### HasSourceUnavailableAt

`func (o *Playlist) HasSourceUnavailableAt() bool`

HasSourceUnavailableAt returns a boolean if a field has been set.

### SetSourceUnavailableAtNil

`func (o *Playlist) SetSourceUnavailableAtNil(b bool)`

 SetSourceUnavailableAtNil sets the value for SourceUnavailableAt to be an explicit nil

### UnsetSourceUnavailableAt
`func (o *Playlist) UnsetSourceUnavailableAt()`

UnsetSourceUnavailableAt ensures that no value is present for SourceUnavailableAt, not even an explicit nil
### GetMediaCount

`func (o *Playlist) GetMediaCount() int64`

GetMediaCount returns the MediaCount field if non-nil, zero value otherwise.

### GetMediaCountOk

`func (o *Playlist) GetMediaCountOk() (*int64, bool)`

GetMediaCountOk returns a tuple with the MediaCount field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetMediaCount

`func (o *Playlist) SetMediaCount(v int64)`

SetMediaCount sets MediaCount field to given value.

### HasMediaCount

`func (o *Playlist) HasMediaCount() bool`

HasMediaCount returns a boolean if a field has been set.

### GetHoursCount

`func (o *Playlist) GetHoursCount() int64`

GetHoursCount returns the HoursCount field if non-nil, zero value otherwise.

### GetHoursCountOk

`func (o *Playlist) GetHoursCountOk() (*int64, bool)`

GetHoursCountOk returns a tuple with the HoursCount field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetHoursCount

`func (o *Playlist) SetHoursCount(v int64)`

SetHoursCount sets HoursCount field to given value.

### HasHoursCount

`func (o *Playlist) HasHoursCount() bool`

HasHoursCount returns a boolean if a field has been set.

### GetChannelsCount

`func (o *Playlist) GetChannelsCount() int64`

GetChannelsCount returns the ChannelsCount field if non-nil, zero value otherwise.

### GetChannelsCountOk

`func (o *Playlist) GetChannelsCountOk() (*int64, bool)`

GetChannelsCountOk returns a tuple with the ChannelsCount field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetChannelsCount

`func (o *Playlist) SetChannelsCount(v int64)`

SetChannelsCount sets ChannelsCount field to given value.

### HasChannelsCount

`func (o *Playlist) HasChannelsCount() bool`

HasChannelsCount returns a boolean if a field has been set.

### GetSpeakersCount

`func (o *Playlist) GetSpeakersCount() int64`

GetSpeakersCount returns the SpeakersCount field if non-nil, zero value otherwise.

### GetSpeakersCountOk

`func (o *Playlist) GetSpeakersCountOk() (*int64, bool)`

GetSpeakersCountOk returns a tuple with the SpeakersCount field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetSpeakersCount

`func (o *Playlist) SetSpeakersCount(v int64)`

SetSpeakersCount sets SpeakersCount field to given value.

### HasSpeakersCount

`func (o *Playlist) HasSpeakersCount() bool`

HasSpeakersCount returns a boolean if a field has been set.

### GetPlatformLabel

`func (o *Playlist) GetPlatformLabel() string`

GetPlatformLabel returns the PlatformLabel field if non-nil, zero value otherwise.

### GetPlatformLabelOk

`func (o *Playlist) GetPlatformLabelOk() (*string, bool)`

GetPlatformLabelOk returns a tuple with the PlatformLabel field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetPlatformLabel

`func (o *Playlist) SetPlatformLabel(v string)`

SetPlatformLabel sets PlatformLabel field to given value.

### HasPlatformLabel

`func (o *Playlist) HasPlatformLabel() bool`

HasPlatformLabel returns a boolean if a field has been set.

### GetUrl

`func (o *Playlist) GetUrl() string`

GetUrl returns the Url field if non-nil, zero value otherwise.

### GetUrlOk

`func (o *Playlist) GetUrlOk() (*string, bool)`

GetUrlOk returns a tuple with the Url field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetUrl

`func (o *Playlist) SetUrl(v string)`

SetUrl sets Url field to given value.

### HasUrl

`func (o *Playlist) HasUrl() bool`

HasUrl returns a boolean if a field has been set.

### GetSourceUrl

`func (o *Playlist) GetSourceUrl() string`

GetSourceUrl returns the SourceUrl field if non-nil, zero value otherwise.

### GetSourceUrlOk

`func (o *Playlist) GetSourceUrlOk() (*string, bool)`

GetSourceUrlOk returns a tuple with the SourceUrl field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetSourceUrl

`func (o *Playlist) SetSourceUrl(v string)`

SetSourceUrl sets SourceUrl field to given value.

### HasSourceUrl

`func (o *Playlist) HasSourceUrl() bool`

HasSourceUrl returns a boolean if a field has been set.

### GetThumbnailUrls

`func (o *Playlist) GetThumbnailUrls() map[string]string`

GetThumbnailUrls returns the ThumbnailUrls field if non-nil, zero value otherwise.

### GetThumbnailUrlsOk

`func (o *Playlist) GetThumbnailUrlsOk() (*map[string]string, bool)`

GetThumbnailUrlsOk returns a tuple with the ThumbnailUrls field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetThumbnailUrls

`func (o *Playlist) SetThumbnailUrls(v map[string]string)`

SetThumbnailUrls sets ThumbnailUrls field to given value.

### HasThumbnailUrls

`func (o *Playlist) HasThumbnailUrls() bool`

HasThumbnailUrls returns a boolean if a field has been set.

### SetThumbnailUrlsNil

`func (o *Playlist) SetThumbnailUrlsNil(b bool)`

 SetThumbnailUrlsNil sets the value for ThumbnailUrls to be an explicit nil

### UnsetThumbnailUrls
`func (o *Playlist) UnsetThumbnailUrls()`

UnsetThumbnailUrls ensures that no value is present for ThumbnailUrls, not even an explicit nil
### GetSpeakers

`func (o *Playlist) GetSpeakers() []Speaker`

GetSpeakers returns the Speakers field if non-nil, zero value otherwise.

### GetSpeakersOk

`func (o *Playlist) GetSpeakersOk() (*[]Speaker, bool)`

GetSpeakersOk returns a tuple with the Speakers field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetSpeakers

`func (o *Playlist) SetSpeakers(v []Speaker)`

SetSpeakers sets Speakers field to given value.

### HasSpeakers

`func (o *Playlist) HasSpeakers() bool`

HasSpeakers returns a boolean if a field has been set.

### GetChannels

`func (o *Playlist) GetChannels() []Channel`

GetChannels returns the Channels field if non-nil, zero value otherwise.

### GetChannelsOk

`func (o *Playlist) GetChannelsOk() (*[]Channel, bool)`

GetChannelsOk returns a tuple with the Channels field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetChannels

`func (o *Playlist) SetChannels(v []Channel)`

SetChannels sets Channels field to given value.

### HasChannels

`func (o *Playlist) HasChannels() bool`

HasChannels returns a boolean if a field has been set.


[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


