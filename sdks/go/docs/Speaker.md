# Speaker

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Id** | **int64** |  | 
**Name** | Pointer to **string** |  | [optional] 
**Bio** | Pointer to **NullableString** |  | [optional] 
**Url** | Pointer to **string** | Localized Faqieh webpage URL for this speaker. | [optional] 
**Countries** | Pointer to [**[]SpeakerCountriesInner**](SpeakerCountriesInner.md) | Country codes and localized names, ordered by ISO code. Names follow the response locale. An empty array means unassigned. | [optional] 
**ChannelsCount** | Pointer to **int64** |  | [optional] 
**MediaCount** | Pointer to **int64** |  | [optional] 
**PlaylistsCount** | Pointer to **int64** |  | [optional] 
**HoursCount** | Pointer to **int64** |  | [optional] 
**SocialLinks** | Pointer to **map[string]string** |  | [optional] 
**ImageUrls** | Pointer to **map[string]string** |  | [optional] 
**Channels** | Pointer to [**[]Channel**](Channel.md) |  | [optional] 

## Methods

### NewSpeaker

`func NewSpeaker(id int64, ) *Speaker`

NewSpeaker instantiates a new Speaker object
This constructor will assign default values to properties that have it defined,
and makes sure properties required by API are set, but the set of arguments
will change when the set of required properties is changed

### NewSpeakerWithDefaults

`func NewSpeakerWithDefaults() *Speaker`

NewSpeakerWithDefaults instantiates a new Speaker object
This constructor will only assign default values to properties that have it defined,
but it doesn't guarantee that properties required by API are set

### GetId

`func (o *Speaker) GetId() int64`

GetId returns the Id field if non-nil, zero value otherwise.

### GetIdOk

`func (o *Speaker) GetIdOk() (*int64, bool)`

GetIdOk returns a tuple with the Id field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetId

`func (o *Speaker) SetId(v int64)`

SetId sets Id field to given value.


### GetName

`func (o *Speaker) GetName() string`

GetName returns the Name field if non-nil, zero value otherwise.

### GetNameOk

`func (o *Speaker) GetNameOk() (*string, bool)`

GetNameOk returns a tuple with the Name field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetName

`func (o *Speaker) SetName(v string)`

SetName sets Name field to given value.

### HasName

`func (o *Speaker) HasName() bool`

HasName returns a boolean if a field has been set.

### GetBio

`func (o *Speaker) GetBio() string`

GetBio returns the Bio field if non-nil, zero value otherwise.

### GetBioOk

`func (o *Speaker) GetBioOk() (*string, bool)`

GetBioOk returns a tuple with the Bio field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetBio

`func (o *Speaker) SetBio(v string)`

SetBio sets Bio field to given value.

### HasBio

`func (o *Speaker) HasBio() bool`

HasBio returns a boolean if a field has been set.

### SetBioNil

`func (o *Speaker) SetBioNil(b bool)`

 SetBioNil sets the value for Bio to be an explicit nil

### UnsetBio
`func (o *Speaker) UnsetBio()`

UnsetBio ensures that no value is present for Bio, not even an explicit nil
### GetUrl

`func (o *Speaker) GetUrl() string`

GetUrl returns the Url field if non-nil, zero value otherwise.

### GetUrlOk

`func (o *Speaker) GetUrlOk() (*string, bool)`

GetUrlOk returns a tuple with the Url field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetUrl

`func (o *Speaker) SetUrl(v string)`

SetUrl sets Url field to given value.

### HasUrl

`func (o *Speaker) HasUrl() bool`

HasUrl returns a boolean if a field has been set.

### GetCountries

`func (o *Speaker) GetCountries() []SpeakerCountriesInner`

GetCountries returns the Countries field if non-nil, zero value otherwise.

### GetCountriesOk

`func (o *Speaker) GetCountriesOk() (*[]SpeakerCountriesInner, bool)`

GetCountriesOk returns a tuple with the Countries field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetCountries

`func (o *Speaker) SetCountries(v []SpeakerCountriesInner)`

SetCountries sets Countries field to given value.

### HasCountries

`func (o *Speaker) HasCountries() bool`

HasCountries returns a boolean if a field has been set.

### GetChannelsCount

`func (o *Speaker) GetChannelsCount() int64`

GetChannelsCount returns the ChannelsCount field if non-nil, zero value otherwise.

### GetChannelsCountOk

`func (o *Speaker) GetChannelsCountOk() (*int64, bool)`

GetChannelsCountOk returns a tuple with the ChannelsCount field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetChannelsCount

`func (o *Speaker) SetChannelsCount(v int64)`

SetChannelsCount sets ChannelsCount field to given value.

### HasChannelsCount

`func (o *Speaker) HasChannelsCount() bool`

HasChannelsCount returns a boolean if a field has been set.

### GetMediaCount

`func (o *Speaker) GetMediaCount() int64`

GetMediaCount returns the MediaCount field if non-nil, zero value otherwise.

### GetMediaCountOk

`func (o *Speaker) GetMediaCountOk() (*int64, bool)`

GetMediaCountOk returns a tuple with the MediaCount field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetMediaCount

`func (o *Speaker) SetMediaCount(v int64)`

SetMediaCount sets MediaCount field to given value.

### HasMediaCount

`func (o *Speaker) HasMediaCount() bool`

HasMediaCount returns a boolean if a field has been set.

### GetPlaylistsCount

`func (o *Speaker) GetPlaylistsCount() int64`

GetPlaylistsCount returns the PlaylistsCount field if non-nil, zero value otherwise.

### GetPlaylistsCountOk

`func (o *Speaker) GetPlaylistsCountOk() (*int64, bool)`

GetPlaylistsCountOk returns a tuple with the PlaylistsCount field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetPlaylistsCount

`func (o *Speaker) SetPlaylistsCount(v int64)`

SetPlaylistsCount sets PlaylistsCount field to given value.

### HasPlaylistsCount

`func (o *Speaker) HasPlaylistsCount() bool`

HasPlaylistsCount returns a boolean if a field has been set.

### GetHoursCount

`func (o *Speaker) GetHoursCount() int64`

GetHoursCount returns the HoursCount field if non-nil, zero value otherwise.

### GetHoursCountOk

`func (o *Speaker) GetHoursCountOk() (*int64, bool)`

GetHoursCountOk returns a tuple with the HoursCount field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetHoursCount

`func (o *Speaker) SetHoursCount(v int64)`

SetHoursCount sets HoursCount field to given value.

### HasHoursCount

`func (o *Speaker) HasHoursCount() bool`

HasHoursCount returns a boolean if a field has been set.

### GetSocialLinks

`func (o *Speaker) GetSocialLinks() map[string]string`

GetSocialLinks returns the SocialLinks field if non-nil, zero value otherwise.

### GetSocialLinksOk

`func (o *Speaker) GetSocialLinksOk() (*map[string]string, bool)`

GetSocialLinksOk returns a tuple with the SocialLinks field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetSocialLinks

`func (o *Speaker) SetSocialLinks(v map[string]string)`

SetSocialLinks sets SocialLinks field to given value.

### HasSocialLinks

`func (o *Speaker) HasSocialLinks() bool`

HasSocialLinks returns a boolean if a field has been set.

### GetImageUrls

`func (o *Speaker) GetImageUrls() map[string]string`

GetImageUrls returns the ImageUrls field if non-nil, zero value otherwise.

### GetImageUrlsOk

`func (o *Speaker) GetImageUrlsOk() (*map[string]string, bool)`

GetImageUrlsOk returns a tuple with the ImageUrls field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetImageUrls

`func (o *Speaker) SetImageUrls(v map[string]string)`

SetImageUrls sets ImageUrls field to given value.

### HasImageUrls

`func (o *Speaker) HasImageUrls() bool`

HasImageUrls returns a boolean if a field has been set.

### SetImageUrlsNil

`func (o *Speaker) SetImageUrlsNil(b bool)`

 SetImageUrlsNil sets the value for ImageUrls to be an explicit nil

### UnsetImageUrls
`func (o *Speaker) UnsetImageUrls()`

UnsetImageUrls ensures that no value is present for ImageUrls, not even an explicit nil
### GetChannels

`func (o *Speaker) GetChannels() []Channel`

GetChannels returns the Channels field if non-nil, zero value otherwise.

### GetChannelsOk

`func (o *Speaker) GetChannelsOk() (*[]Channel, bool)`

GetChannelsOk returns a tuple with the Channels field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetChannels

`func (o *Speaker) SetChannels(v []Channel)`

SetChannels sets Channels field to given value.

### HasChannels

`func (o *Speaker) HasChannels() bool`

HasChannels returns a boolean if a field has been set.


[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


