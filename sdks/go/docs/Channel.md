# Channel

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Id** | **int64** |  | 
**Name** | Pointer to **string** |  | [optional] 
**Description** | Pointer to **NullableString** |  | [optional] 
**Platform** | Pointer to [**Platform**](Platform.md) |  | [optional] 
**PlatformId** | Pointer to **string** |  | [optional] 
**SourceAvailable** | Pointer to **bool** |  | [optional] 
**SourceUnavailableAt** | Pointer to **NullableTime** |  | [optional] 
**MediaCount** | Pointer to **int64** |  | [optional] 
**HoursCount** | Pointer to **int64** |  | [optional] 
**PlaylistsCount** | Pointer to **int64** |  | [optional] 
**SpeakersCount** | Pointer to **int64** |  | [optional] 
**PlatformLabel** | Pointer to **string** |  | [optional] 
**Url** | Pointer to **string** | Localized Faqieh webpage URL for this channel. | [optional] 
**SourceUrl** | Pointer to **string** | Original source URL; equals url when platform is faqieh. | [optional] 
**ProfileUrls** | Pointer to **map[string]string** |  | [optional] 
**CoverUrl** | Pointer to **NullableString** |  | [optional] 
**Speakers** | Pointer to [**[]Speaker**](Speaker.md) |  | [optional] 

## Methods

### NewChannel

`func NewChannel(id int64, ) *Channel`

NewChannel instantiates a new Channel object
This constructor will assign default values to properties that have it defined,
and makes sure properties required by API are set, but the set of arguments
will change when the set of required properties is changed

### NewChannelWithDefaults

`func NewChannelWithDefaults() *Channel`

NewChannelWithDefaults instantiates a new Channel object
This constructor will only assign default values to properties that have it defined,
but it doesn't guarantee that properties required by API are set

### GetId

`func (o *Channel) GetId() int64`

GetId returns the Id field if non-nil, zero value otherwise.

### GetIdOk

`func (o *Channel) GetIdOk() (*int64, bool)`

GetIdOk returns a tuple with the Id field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetId

`func (o *Channel) SetId(v int64)`

SetId sets Id field to given value.


### GetName

`func (o *Channel) GetName() string`

GetName returns the Name field if non-nil, zero value otherwise.

### GetNameOk

`func (o *Channel) GetNameOk() (*string, bool)`

GetNameOk returns a tuple with the Name field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetName

`func (o *Channel) SetName(v string)`

SetName sets Name field to given value.

### HasName

`func (o *Channel) HasName() bool`

HasName returns a boolean if a field has been set.

### GetDescription

`func (o *Channel) GetDescription() string`

GetDescription returns the Description field if non-nil, zero value otherwise.

### GetDescriptionOk

`func (o *Channel) GetDescriptionOk() (*string, bool)`

GetDescriptionOk returns a tuple with the Description field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetDescription

`func (o *Channel) SetDescription(v string)`

SetDescription sets Description field to given value.

### HasDescription

`func (o *Channel) HasDescription() bool`

HasDescription returns a boolean if a field has been set.

### SetDescriptionNil

`func (o *Channel) SetDescriptionNil(b bool)`

 SetDescriptionNil sets the value for Description to be an explicit nil

### UnsetDescription
`func (o *Channel) UnsetDescription()`

UnsetDescription ensures that no value is present for Description, not even an explicit nil
### GetPlatform

`func (o *Channel) GetPlatform() Platform`

GetPlatform returns the Platform field if non-nil, zero value otherwise.

### GetPlatformOk

`func (o *Channel) GetPlatformOk() (*Platform, bool)`

GetPlatformOk returns a tuple with the Platform field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetPlatform

`func (o *Channel) SetPlatform(v Platform)`

SetPlatform sets Platform field to given value.

### HasPlatform

`func (o *Channel) HasPlatform() bool`

HasPlatform returns a boolean if a field has been set.

### GetPlatformId

`func (o *Channel) GetPlatformId() string`

GetPlatformId returns the PlatformId field if non-nil, zero value otherwise.

### GetPlatformIdOk

`func (o *Channel) GetPlatformIdOk() (*string, bool)`

GetPlatformIdOk returns a tuple with the PlatformId field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetPlatformId

`func (o *Channel) SetPlatformId(v string)`

SetPlatformId sets PlatformId field to given value.

### HasPlatformId

`func (o *Channel) HasPlatformId() bool`

HasPlatformId returns a boolean if a field has been set.

### GetSourceAvailable

`func (o *Channel) GetSourceAvailable() bool`

GetSourceAvailable returns the SourceAvailable field if non-nil, zero value otherwise.

### GetSourceAvailableOk

`func (o *Channel) GetSourceAvailableOk() (*bool, bool)`

GetSourceAvailableOk returns a tuple with the SourceAvailable field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetSourceAvailable

`func (o *Channel) SetSourceAvailable(v bool)`

SetSourceAvailable sets SourceAvailable field to given value.

### HasSourceAvailable

`func (o *Channel) HasSourceAvailable() bool`

HasSourceAvailable returns a boolean if a field has been set.

### GetSourceUnavailableAt

`func (o *Channel) GetSourceUnavailableAt() time.Time`

GetSourceUnavailableAt returns the SourceUnavailableAt field if non-nil, zero value otherwise.

### GetSourceUnavailableAtOk

`func (o *Channel) GetSourceUnavailableAtOk() (*time.Time, bool)`

GetSourceUnavailableAtOk returns a tuple with the SourceUnavailableAt field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetSourceUnavailableAt

`func (o *Channel) SetSourceUnavailableAt(v time.Time)`

SetSourceUnavailableAt sets SourceUnavailableAt field to given value.

### HasSourceUnavailableAt

`func (o *Channel) HasSourceUnavailableAt() bool`

HasSourceUnavailableAt returns a boolean if a field has been set.

### SetSourceUnavailableAtNil

`func (o *Channel) SetSourceUnavailableAtNil(b bool)`

 SetSourceUnavailableAtNil sets the value for SourceUnavailableAt to be an explicit nil

### UnsetSourceUnavailableAt
`func (o *Channel) UnsetSourceUnavailableAt()`

UnsetSourceUnavailableAt ensures that no value is present for SourceUnavailableAt, not even an explicit nil
### GetMediaCount

`func (o *Channel) GetMediaCount() int64`

GetMediaCount returns the MediaCount field if non-nil, zero value otherwise.

### GetMediaCountOk

`func (o *Channel) GetMediaCountOk() (*int64, bool)`

GetMediaCountOk returns a tuple with the MediaCount field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetMediaCount

`func (o *Channel) SetMediaCount(v int64)`

SetMediaCount sets MediaCount field to given value.

### HasMediaCount

`func (o *Channel) HasMediaCount() bool`

HasMediaCount returns a boolean if a field has been set.

### GetHoursCount

`func (o *Channel) GetHoursCount() int64`

GetHoursCount returns the HoursCount field if non-nil, zero value otherwise.

### GetHoursCountOk

`func (o *Channel) GetHoursCountOk() (*int64, bool)`

GetHoursCountOk returns a tuple with the HoursCount field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetHoursCount

`func (o *Channel) SetHoursCount(v int64)`

SetHoursCount sets HoursCount field to given value.

### HasHoursCount

`func (o *Channel) HasHoursCount() bool`

HasHoursCount returns a boolean if a field has been set.

### GetPlaylistsCount

`func (o *Channel) GetPlaylistsCount() int64`

GetPlaylistsCount returns the PlaylistsCount field if non-nil, zero value otherwise.

### GetPlaylistsCountOk

`func (o *Channel) GetPlaylistsCountOk() (*int64, bool)`

GetPlaylistsCountOk returns a tuple with the PlaylistsCount field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetPlaylistsCount

`func (o *Channel) SetPlaylistsCount(v int64)`

SetPlaylistsCount sets PlaylistsCount field to given value.

### HasPlaylistsCount

`func (o *Channel) HasPlaylistsCount() bool`

HasPlaylistsCount returns a boolean if a field has been set.

### GetSpeakersCount

`func (o *Channel) GetSpeakersCount() int64`

GetSpeakersCount returns the SpeakersCount field if non-nil, zero value otherwise.

### GetSpeakersCountOk

`func (o *Channel) GetSpeakersCountOk() (*int64, bool)`

GetSpeakersCountOk returns a tuple with the SpeakersCount field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetSpeakersCount

`func (o *Channel) SetSpeakersCount(v int64)`

SetSpeakersCount sets SpeakersCount field to given value.

### HasSpeakersCount

`func (o *Channel) HasSpeakersCount() bool`

HasSpeakersCount returns a boolean if a field has been set.

### GetPlatformLabel

`func (o *Channel) GetPlatformLabel() string`

GetPlatformLabel returns the PlatformLabel field if non-nil, zero value otherwise.

### GetPlatformLabelOk

`func (o *Channel) GetPlatformLabelOk() (*string, bool)`

GetPlatformLabelOk returns a tuple with the PlatformLabel field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetPlatformLabel

`func (o *Channel) SetPlatformLabel(v string)`

SetPlatformLabel sets PlatformLabel field to given value.

### HasPlatformLabel

`func (o *Channel) HasPlatformLabel() bool`

HasPlatformLabel returns a boolean if a field has been set.

### GetUrl

`func (o *Channel) GetUrl() string`

GetUrl returns the Url field if non-nil, zero value otherwise.

### GetUrlOk

`func (o *Channel) GetUrlOk() (*string, bool)`

GetUrlOk returns a tuple with the Url field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetUrl

`func (o *Channel) SetUrl(v string)`

SetUrl sets Url field to given value.

### HasUrl

`func (o *Channel) HasUrl() bool`

HasUrl returns a boolean if a field has been set.

### GetSourceUrl

`func (o *Channel) GetSourceUrl() string`

GetSourceUrl returns the SourceUrl field if non-nil, zero value otherwise.

### GetSourceUrlOk

`func (o *Channel) GetSourceUrlOk() (*string, bool)`

GetSourceUrlOk returns a tuple with the SourceUrl field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetSourceUrl

`func (o *Channel) SetSourceUrl(v string)`

SetSourceUrl sets SourceUrl field to given value.

### HasSourceUrl

`func (o *Channel) HasSourceUrl() bool`

HasSourceUrl returns a boolean if a field has been set.

### GetProfileUrls

`func (o *Channel) GetProfileUrls() map[string]string`

GetProfileUrls returns the ProfileUrls field if non-nil, zero value otherwise.

### GetProfileUrlsOk

`func (o *Channel) GetProfileUrlsOk() (*map[string]string, bool)`

GetProfileUrlsOk returns a tuple with the ProfileUrls field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetProfileUrls

`func (o *Channel) SetProfileUrls(v map[string]string)`

SetProfileUrls sets ProfileUrls field to given value.

### HasProfileUrls

`func (o *Channel) HasProfileUrls() bool`

HasProfileUrls returns a boolean if a field has been set.

### SetProfileUrlsNil

`func (o *Channel) SetProfileUrlsNil(b bool)`

 SetProfileUrlsNil sets the value for ProfileUrls to be an explicit nil

### UnsetProfileUrls
`func (o *Channel) UnsetProfileUrls()`

UnsetProfileUrls ensures that no value is present for ProfileUrls, not even an explicit nil
### GetCoverUrl

`func (o *Channel) GetCoverUrl() string`

GetCoverUrl returns the CoverUrl field if non-nil, zero value otherwise.

### GetCoverUrlOk

`func (o *Channel) GetCoverUrlOk() (*string, bool)`

GetCoverUrlOk returns a tuple with the CoverUrl field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetCoverUrl

`func (o *Channel) SetCoverUrl(v string)`

SetCoverUrl sets CoverUrl field to given value.

### HasCoverUrl

`func (o *Channel) HasCoverUrl() bool`

HasCoverUrl returns a boolean if a field has been set.

### SetCoverUrlNil

`func (o *Channel) SetCoverUrlNil(b bool)`

 SetCoverUrlNil sets the value for CoverUrl to be an explicit nil

### UnsetCoverUrl
`func (o *Channel) UnsetCoverUrl()`

UnsetCoverUrl ensures that no value is present for CoverUrl, not even an explicit nil
### GetSpeakers

`func (o *Channel) GetSpeakers() []Speaker`

GetSpeakers returns the Speakers field if non-nil, zero value otherwise.

### GetSpeakersOk

`func (o *Channel) GetSpeakersOk() (*[]Speaker, bool)`

GetSpeakersOk returns a tuple with the Speakers field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetSpeakers

`func (o *Channel) SetSpeakers(v []Speaker)`

SetSpeakers sets Speakers field to given value.

### HasSpeakers

`func (o *Channel) HasSpeakers() bool`

HasSpeakers returns a boolean if a field has been set.


[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


