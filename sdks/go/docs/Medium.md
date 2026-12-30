# Medium

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Revision** | Pointer to **NullableString** | Last published catalog revision, null until publication. | [optional] 
**PlaylistPosition** | Pointer to **NullableInt64** |  | [optional] 
**Download** | Pointer to [**NullableAudioDownload**](AudioDownload.md) |  | [optional] 
**Id** | **int64** |  | 
**Title** | Pointer to **string** |  | [optional] 
**Description** | Pointer to **NullableString** |  | [optional] 
**Platform** | Pointer to [**Platform**](Platform.md) |  | [optional] 
**PlatformId** | Pointer to **string** |  | [optional] 
**AudioUrl** | Pointer to **NullableString** |  | [optional] 
**AudioVersion** | Pointer to **NullableString** | Opaque recording identity on media detail with embed&#x3D;download. Stable across URL changes. | [optional] 
**Duration** | Pointer to **NullableInt64** |  | [optional] 
**PublishedAt** | Pointer to **NullableTime** |  | [optional] 
**SourceAvailable** | Pointer to **bool** |  | [optional] 
**SourceUnavailableAt** | Pointer to **NullableTime** |  | [optional] 
**SpeakersCount** | Pointer to **int64** |  | [optional] 
**ChannelsCount** | Pointer to **int64** |  | [optional] 
**PlaylistsCount** | Pointer to **int64** | Catalog count including pending exclusions. With embed&#x3D;playlists,download use the playlists array for visible memberships. | [optional] 
**PlatformLabel** | Pointer to **string** |  | [optional] 
**Url** | Pointer to **string** | Localized Faqieh webpage URL for this recording. | [optional] 
**SourceUrl** | Pointer to **string** | Original source URL; equals url when platform is faqieh. | [optional] 
**DurationLabel** | Pointer to **NullableString** |  | [optional] 
**HasAudio** | Pointer to **bool** |  | [optional] 
**HasTranscript** | Pointer to **bool** |  | [optional] 
**ThumbnailUrls** | Pointer to **map[string]string** |  | [optional] 
**Transcripts** | Pointer to [**[]TranscriptSummary**](TranscriptSummary.md) |  | [optional] 
**Speakers** | Pointer to [**[]Speaker**](Speaker.md) |  | [optional] 
**Channels** | Pointer to [**[]Channel**](Channel.md) |  | [optional] 
**Playlists** | Pointer to [**[]Playlist**](Playlist.md) |  | [optional] 

## Methods

### NewMedium

`func NewMedium(id int64, ) *Medium`

NewMedium instantiates a new Medium object
This constructor will assign default values to properties that have it defined,
and makes sure properties required by API are set, but the set of arguments
will change when the set of required properties is changed

### NewMediumWithDefaults

`func NewMediumWithDefaults() *Medium`

NewMediumWithDefaults instantiates a new Medium object
This constructor will only assign default values to properties that have it defined,
but it doesn't guarantee that properties required by API are set

### GetRevision

`func (o *Medium) GetRevision() string`

GetRevision returns the Revision field if non-nil, zero value otherwise.

### GetRevisionOk

`func (o *Medium) GetRevisionOk() (*string, bool)`

GetRevisionOk returns a tuple with the Revision field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetRevision

`func (o *Medium) SetRevision(v string)`

SetRevision sets Revision field to given value.

### HasRevision

`func (o *Medium) HasRevision() bool`

HasRevision returns a boolean if a field has been set.

### SetRevisionNil

`func (o *Medium) SetRevisionNil(b bool)`

 SetRevisionNil sets the value for Revision to be an explicit nil

### UnsetRevision
`func (o *Medium) UnsetRevision()`

UnsetRevision ensures that no value is present for Revision, not even an explicit nil
### GetPlaylistPosition

`func (o *Medium) GetPlaylistPosition() int64`

GetPlaylistPosition returns the PlaylistPosition field if non-nil, zero value otherwise.

### GetPlaylistPositionOk

`func (o *Medium) GetPlaylistPositionOk() (*int64, bool)`

GetPlaylistPositionOk returns a tuple with the PlaylistPosition field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetPlaylistPosition

`func (o *Medium) SetPlaylistPosition(v int64)`

SetPlaylistPosition sets PlaylistPosition field to given value.

### HasPlaylistPosition

`func (o *Medium) HasPlaylistPosition() bool`

HasPlaylistPosition returns a boolean if a field has been set.

### SetPlaylistPositionNil

`func (o *Medium) SetPlaylistPositionNil(b bool)`

 SetPlaylistPositionNil sets the value for PlaylistPosition to be an explicit nil

### UnsetPlaylistPosition
`func (o *Medium) UnsetPlaylistPosition()`

UnsetPlaylistPosition ensures that no value is present for PlaylistPosition, not even an explicit nil
### GetDownload

`func (o *Medium) GetDownload() AudioDownload`

GetDownload returns the Download field if non-nil, zero value otherwise.

### GetDownloadOk

`func (o *Medium) GetDownloadOk() (*AudioDownload, bool)`

GetDownloadOk returns a tuple with the Download field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetDownload

`func (o *Medium) SetDownload(v AudioDownload)`

SetDownload sets Download field to given value.

### HasDownload

`func (o *Medium) HasDownload() bool`

HasDownload returns a boolean if a field has been set.

### SetDownloadNil

`func (o *Medium) SetDownloadNil(b bool)`

 SetDownloadNil sets the value for Download to be an explicit nil

### UnsetDownload
`func (o *Medium) UnsetDownload()`

UnsetDownload ensures that no value is present for Download, not even an explicit nil
### GetId

`func (o *Medium) GetId() int64`

GetId returns the Id field if non-nil, zero value otherwise.

### GetIdOk

`func (o *Medium) GetIdOk() (*int64, bool)`

GetIdOk returns a tuple with the Id field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetId

`func (o *Medium) SetId(v int64)`

SetId sets Id field to given value.


### GetTitle

`func (o *Medium) GetTitle() string`

GetTitle returns the Title field if non-nil, zero value otherwise.

### GetTitleOk

`func (o *Medium) GetTitleOk() (*string, bool)`

GetTitleOk returns a tuple with the Title field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetTitle

`func (o *Medium) SetTitle(v string)`

SetTitle sets Title field to given value.

### HasTitle

`func (o *Medium) HasTitle() bool`

HasTitle returns a boolean if a field has been set.

### GetDescription

`func (o *Medium) GetDescription() string`

GetDescription returns the Description field if non-nil, zero value otherwise.

### GetDescriptionOk

`func (o *Medium) GetDescriptionOk() (*string, bool)`

GetDescriptionOk returns a tuple with the Description field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetDescription

`func (o *Medium) SetDescription(v string)`

SetDescription sets Description field to given value.

### HasDescription

`func (o *Medium) HasDescription() bool`

HasDescription returns a boolean if a field has been set.

### SetDescriptionNil

`func (o *Medium) SetDescriptionNil(b bool)`

 SetDescriptionNil sets the value for Description to be an explicit nil

### UnsetDescription
`func (o *Medium) UnsetDescription()`

UnsetDescription ensures that no value is present for Description, not even an explicit nil
### GetPlatform

`func (o *Medium) GetPlatform() Platform`

GetPlatform returns the Platform field if non-nil, zero value otherwise.

### GetPlatformOk

`func (o *Medium) GetPlatformOk() (*Platform, bool)`

GetPlatformOk returns a tuple with the Platform field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetPlatform

`func (o *Medium) SetPlatform(v Platform)`

SetPlatform sets Platform field to given value.

### HasPlatform

`func (o *Medium) HasPlatform() bool`

HasPlatform returns a boolean if a field has been set.

### GetPlatformId

`func (o *Medium) GetPlatformId() string`

GetPlatformId returns the PlatformId field if non-nil, zero value otherwise.

### GetPlatformIdOk

`func (o *Medium) GetPlatformIdOk() (*string, bool)`

GetPlatformIdOk returns a tuple with the PlatformId field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetPlatformId

`func (o *Medium) SetPlatformId(v string)`

SetPlatformId sets PlatformId field to given value.

### HasPlatformId

`func (o *Medium) HasPlatformId() bool`

HasPlatformId returns a boolean if a field has been set.

### GetAudioUrl

`func (o *Medium) GetAudioUrl() string`

GetAudioUrl returns the AudioUrl field if non-nil, zero value otherwise.

### GetAudioUrlOk

`func (o *Medium) GetAudioUrlOk() (*string, bool)`

GetAudioUrlOk returns a tuple with the AudioUrl field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetAudioUrl

`func (o *Medium) SetAudioUrl(v string)`

SetAudioUrl sets AudioUrl field to given value.

### HasAudioUrl

`func (o *Medium) HasAudioUrl() bool`

HasAudioUrl returns a boolean if a field has been set.

### SetAudioUrlNil

`func (o *Medium) SetAudioUrlNil(b bool)`

 SetAudioUrlNil sets the value for AudioUrl to be an explicit nil

### UnsetAudioUrl
`func (o *Medium) UnsetAudioUrl()`

UnsetAudioUrl ensures that no value is present for AudioUrl, not even an explicit nil
### GetAudioVersion

`func (o *Medium) GetAudioVersion() string`

GetAudioVersion returns the AudioVersion field if non-nil, zero value otherwise.

### GetAudioVersionOk

`func (o *Medium) GetAudioVersionOk() (*string, bool)`

GetAudioVersionOk returns a tuple with the AudioVersion field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetAudioVersion

`func (o *Medium) SetAudioVersion(v string)`

SetAudioVersion sets AudioVersion field to given value.

### HasAudioVersion

`func (o *Medium) HasAudioVersion() bool`

HasAudioVersion returns a boolean if a field has been set.

### SetAudioVersionNil

`func (o *Medium) SetAudioVersionNil(b bool)`

 SetAudioVersionNil sets the value for AudioVersion to be an explicit nil

### UnsetAudioVersion
`func (o *Medium) UnsetAudioVersion()`

UnsetAudioVersion ensures that no value is present for AudioVersion, not even an explicit nil
### GetDuration

`func (o *Medium) GetDuration() int64`

GetDuration returns the Duration field if non-nil, zero value otherwise.

### GetDurationOk

`func (o *Medium) GetDurationOk() (*int64, bool)`

GetDurationOk returns a tuple with the Duration field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetDuration

`func (o *Medium) SetDuration(v int64)`

SetDuration sets Duration field to given value.

### HasDuration

`func (o *Medium) HasDuration() bool`

HasDuration returns a boolean if a field has been set.

### SetDurationNil

`func (o *Medium) SetDurationNil(b bool)`

 SetDurationNil sets the value for Duration to be an explicit nil

### UnsetDuration
`func (o *Medium) UnsetDuration()`

UnsetDuration ensures that no value is present for Duration, not even an explicit nil
### GetPublishedAt

`func (o *Medium) GetPublishedAt() time.Time`

GetPublishedAt returns the PublishedAt field if non-nil, zero value otherwise.

### GetPublishedAtOk

`func (o *Medium) GetPublishedAtOk() (*time.Time, bool)`

GetPublishedAtOk returns a tuple with the PublishedAt field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetPublishedAt

`func (o *Medium) SetPublishedAt(v time.Time)`

SetPublishedAt sets PublishedAt field to given value.

### HasPublishedAt

`func (o *Medium) HasPublishedAt() bool`

HasPublishedAt returns a boolean if a field has been set.

### SetPublishedAtNil

`func (o *Medium) SetPublishedAtNil(b bool)`

 SetPublishedAtNil sets the value for PublishedAt to be an explicit nil

### UnsetPublishedAt
`func (o *Medium) UnsetPublishedAt()`

UnsetPublishedAt ensures that no value is present for PublishedAt, not even an explicit nil
### GetSourceAvailable

`func (o *Medium) GetSourceAvailable() bool`

GetSourceAvailable returns the SourceAvailable field if non-nil, zero value otherwise.

### GetSourceAvailableOk

`func (o *Medium) GetSourceAvailableOk() (*bool, bool)`

GetSourceAvailableOk returns a tuple with the SourceAvailable field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetSourceAvailable

`func (o *Medium) SetSourceAvailable(v bool)`

SetSourceAvailable sets SourceAvailable field to given value.

### HasSourceAvailable

`func (o *Medium) HasSourceAvailable() bool`

HasSourceAvailable returns a boolean if a field has been set.

### GetSourceUnavailableAt

`func (o *Medium) GetSourceUnavailableAt() time.Time`

GetSourceUnavailableAt returns the SourceUnavailableAt field if non-nil, zero value otherwise.

### GetSourceUnavailableAtOk

`func (o *Medium) GetSourceUnavailableAtOk() (*time.Time, bool)`

GetSourceUnavailableAtOk returns a tuple with the SourceUnavailableAt field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetSourceUnavailableAt

`func (o *Medium) SetSourceUnavailableAt(v time.Time)`

SetSourceUnavailableAt sets SourceUnavailableAt field to given value.

### HasSourceUnavailableAt

`func (o *Medium) HasSourceUnavailableAt() bool`

HasSourceUnavailableAt returns a boolean if a field has been set.

### SetSourceUnavailableAtNil

`func (o *Medium) SetSourceUnavailableAtNil(b bool)`

 SetSourceUnavailableAtNil sets the value for SourceUnavailableAt to be an explicit nil

### UnsetSourceUnavailableAt
`func (o *Medium) UnsetSourceUnavailableAt()`

UnsetSourceUnavailableAt ensures that no value is present for SourceUnavailableAt, not even an explicit nil
### GetSpeakersCount

`func (o *Medium) GetSpeakersCount() int64`

GetSpeakersCount returns the SpeakersCount field if non-nil, zero value otherwise.

### GetSpeakersCountOk

`func (o *Medium) GetSpeakersCountOk() (*int64, bool)`

GetSpeakersCountOk returns a tuple with the SpeakersCount field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetSpeakersCount

`func (o *Medium) SetSpeakersCount(v int64)`

SetSpeakersCount sets SpeakersCount field to given value.

### HasSpeakersCount

`func (o *Medium) HasSpeakersCount() bool`

HasSpeakersCount returns a boolean if a field has been set.

### GetChannelsCount

`func (o *Medium) GetChannelsCount() int64`

GetChannelsCount returns the ChannelsCount field if non-nil, zero value otherwise.

### GetChannelsCountOk

`func (o *Medium) GetChannelsCountOk() (*int64, bool)`

GetChannelsCountOk returns a tuple with the ChannelsCount field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetChannelsCount

`func (o *Medium) SetChannelsCount(v int64)`

SetChannelsCount sets ChannelsCount field to given value.

### HasChannelsCount

`func (o *Medium) HasChannelsCount() bool`

HasChannelsCount returns a boolean if a field has been set.

### GetPlaylistsCount

`func (o *Medium) GetPlaylistsCount() int64`

GetPlaylistsCount returns the PlaylistsCount field if non-nil, zero value otherwise.

### GetPlaylistsCountOk

`func (o *Medium) GetPlaylistsCountOk() (*int64, bool)`

GetPlaylistsCountOk returns a tuple with the PlaylistsCount field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetPlaylistsCount

`func (o *Medium) SetPlaylistsCount(v int64)`

SetPlaylistsCount sets PlaylistsCount field to given value.

### HasPlaylistsCount

`func (o *Medium) HasPlaylistsCount() bool`

HasPlaylistsCount returns a boolean if a field has been set.

### GetPlatformLabel

`func (o *Medium) GetPlatformLabel() string`

GetPlatformLabel returns the PlatformLabel field if non-nil, zero value otherwise.

### GetPlatformLabelOk

`func (o *Medium) GetPlatformLabelOk() (*string, bool)`

GetPlatformLabelOk returns a tuple with the PlatformLabel field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetPlatformLabel

`func (o *Medium) SetPlatformLabel(v string)`

SetPlatformLabel sets PlatformLabel field to given value.

### HasPlatformLabel

`func (o *Medium) HasPlatformLabel() bool`

HasPlatformLabel returns a boolean if a field has been set.

### GetUrl

`func (o *Medium) GetUrl() string`

GetUrl returns the Url field if non-nil, zero value otherwise.

### GetUrlOk

`func (o *Medium) GetUrlOk() (*string, bool)`

GetUrlOk returns a tuple with the Url field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetUrl

`func (o *Medium) SetUrl(v string)`

SetUrl sets Url field to given value.

### HasUrl

`func (o *Medium) HasUrl() bool`

HasUrl returns a boolean if a field has been set.

### GetSourceUrl

`func (o *Medium) GetSourceUrl() string`

GetSourceUrl returns the SourceUrl field if non-nil, zero value otherwise.

### GetSourceUrlOk

`func (o *Medium) GetSourceUrlOk() (*string, bool)`

GetSourceUrlOk returns a tuple with the SourceUrl field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetSourceUrl

`func (o *Medium) SetSourceUrl(v string)`

SetSourceUrl sets SourceUrl field to given value.

### HasSourceUrl

`func (o *Medium) HasSourceUrl() bool`

HasSourceUrl returns a boolean if a field has been set.

### GetDurationLabel

`func (o *Medium) GetDurationLabel() string`

GetDurationLabel returns the DurationLabel field if non-nil, zero value otherwise.

### GetDurationLabelOk

`func (o *Medium) GetDurationLabelOk() (*string, bool)`

GetDurationLabelOk returns a tuple with the DurationLabel field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetDurationLabel

`func (o *Medium) SetDurationLabel(v string)`

SetDurationLabel sets DurationLabel field to given value.

### HasDurationLabel

`func (o *Medium) HasDurationLabel() bool`

HasDurationLabel returns a boolean if a field has been set.

### SetDurationLabelNil

`func (o *Medium) SetDurationLabelNil(b bool)`

 SetDurationLabelNil sets the value for DurationLabel to be an explicit nil

### UnsetDurationLabel
`func (o *Medium) UnsetDurationLabel()`

UnsetDurationLabel ensures that no value is present for DurationLabel, not even an explicit nil
### GetHasAudio

`func (o *Medium) GetHasAudio() bool`

GetHasAudio returns the HasAudio field if non-nil, zero value otherwise.

### GetHasAudioOk

`func (o *Medium) GetHasAudioOk() (*bool, bool)`

GetHasAudioOk returns a tuple with the HasAudio field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetHasAudio

`func (o *Medium) SetHasAudio(v bool)`

SetHasAudio sets HasAudio field to given value.

### HasHasAudio

`func (o *Medium) HasHasAudio() bool`

HasHasAudio returns a boolean if a field has been set.

### GetHasTranscript

`func (o *Medium) GetHasTranscript() bool`

GetHasTranscript returns the HasTranscript field if non-nil, zero value otherwise.

### GetHasTranscriptOk

`func (o *Medium) GetHasTranscriptOk() (*bool, bool)`

GetHasTranscriptOk returns a tuple with the HasTranscript field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetHasTranscript

`func (o *Medium) SetHasTranscript(v bool)`

SetHasTranscript sets HasTranscript field to given value.

### HasHasTranscript

`func (o *Medium) HasHasTranscript() bool`

HasHasTranscript returns a boolean if a field has been set.

### GetThumbnailUrls

`func (o *Medium) GetThumbnailUrls() map[string]string`

GetThumbnailUrls returns the ThumbnailUrls field if non-nil, zero value otherwise.

### GetThumbnailUrlsOk

`func (o *Medium) GetThumbnailUrlsOk() (*map[string]string, bool)`

GetThumbnailUrlsOk returns a tuple with the ThumbnailUrls field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetThumbnailUrls

`func (o *Medium) SetThumbnailUrls(v map[string]string)`

SetThumbnailUrls sets ThumbnailUrls field to given value.

### HasThumbnailUrls

`func (o *Medium) HasThumbnailUrls() bool`

HasThumbnailUrls returns a boolean if a field has been set.

### SetThumbnailUrlsNil

`func (o *Medium) SetThumbnailUrlsNil(b bool)`

 SetThumbnailUrlsNil sets the value for ThumbnailUrls to be an explicit nil

### UnsetThumbnailUrls
`func (o *Medium) UnsetThumbnailUrls()`

UnsetThumbnailUrls ensures that no value is present for ThumbnailUrls, not even an explicit nil
### GetTranscripts

`func (o *Medium) GetTranscripts() []TranscriptSummary`

GetTranscripts returns the Transcripts field if non-nil, zero value otherwise.

### GetTranscriptsOk

`func (o *Medium) GetTranscriptsOk() (*[]TranscriptSummary, bool)`

GetTranscriptsOk returns a tuple with the Transcripts field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetTranscripts

`func (o *Medium) SetTranscripts(v []TranscriptSummary)`

SetTranscripts sets Transcripts field to given value.

### HasTranscripts

`func (o *Medium) HasTranscripts() bool`

HasTranscripts returns a boolean if a field has been set.

### GetSpeakers

`func (o *Medium) GetSpeakers() []Speaker`

GetSpeakers returns the Speakers field if non-nil, zero value otherwise.

### GetSpeakersOk

`func (o *Medium) GetSpeakersOk() (*[]Speaker, bool)`

GetSpeakersOk returns a tuple with the Speakers field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetSpeakers

`func (o *Medium) SetSpeakers(v []Speaker)`

SetSpeakers sets Speakers field to given value.

### HasSpeakers

`func (o *Medium) HasSpeakers() bool`

HasSpeakers returns a boolean if a field has been set.

### GetChannels

`func (o *Medium) GetChannels() []Channel`

GetChannels returns the Channels field if non-nil, zero value otherwise.

### GetChannelsOk

`func (o *Medium) GetChannelsOk() (*[]Channel, bool)`

GetChannelsOk returns a tuple with the Channels field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetChannels

`func (o *Medium) SetChannels(v []Channel)`

SetChannels sets Channels field to given value.

### HasChannels

`func (o *Medium) HasChannels() bool`

HasChannels returns a boolean if a field has been set.

### GetPlaylists

`func (o *Medium) GetPlaylists() []Playlist`

GetPlaylists returns the Playlists field if non-nil, zero value otherwise.

### GetPlaylistsOk

`func (o *Medium) GetPlaylistsOk() (*[]Playlist, bool)`

GetPlaylistsOk returns a tuple with the Playlists field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetPlaylists

`func (o *Medium) SetPlaylists(v []Playlist)`

SetPlaylists sets Playlists field to given value.

### HasPlaylists

`func (o *Medium) HasPlaylists() bool`

HasPlaylists returns a boolean if a field has been set.


[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


