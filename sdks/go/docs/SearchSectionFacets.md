# SearchSectionFacets

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Speakers** | [**[]FacetOption**](FacetOption.md) |  | 
**Playlists** | Pointer to [**[]FacetOption**](FacetOption.md) |  | [optional] 
**Channels** | [**[]FacetOption**](FacetOption.md) |  | 

## Methods

### NewSearchSectionFacets

`func NewSearchSectionFacets(speakers []FacetOption, channels []FacetOption, ) *SearchSectionFacets`

NewSearchSectionFacets instantiates a new SearchSectionFacets object
This constructor will assign default values to properties that have it defined,
and makes sure properties required by API are set, but the set of arguments
will change when the set of required properties is changed

### NewSearchSectionFacetsWithDefaults

`func NewSearchSectionFacetsWithDefaults() *SearchSectionFacets`

NewSearchSectionFacetsWithDefaults instantiates a new SearchSectionFacets object
This constructor will only assign default values to properties that have it defined,
but it doesn't guarantee that properties required by API are set

### GetSpeakers

`func (o *SearchSectionFacets) GetSpeakers() []FacetOption`

GetSpeakers returns the Speakers field if non-nil, zero value otherwise.

### GetSpeakersOk

`func (o *SearchSectionFacets) GetSpeakersOk() (*[]FacetOption, bool)`

GetSpeakersOk returns a tuple with the Speakers field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetSpeakers

`func (o *SearchSectionFacets) SetSpeakers(v []FacetOption)`

SetSpeakers sets Speakers field to given value.


### GetPlaylists

`func (o *SearchSectionFacets) GetPlaylists() []FacetOption`

GetPlaylists returns the Playlists field if non-nil, zero value otherwise.

### GetPlaylistsOk

`func (o *SearchSectionFacets) GetPlaylistsOk() (*[]FacetOption, bool)`

GetPlaylistsOk returns a tuple with the Playlists field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetPlaylists

`func (o *SearchSectionFacets) SetPlaylists(v []FacetOption)`

SetPlaylists sets Playlists field to given value.

### HasPlaylists

`func (o *SearchSectionFacets) HasPlaylists() bool`

HasPlaylists returns a boolean if a field has been set.

### GetChannels

`func (o *SearchSectionFacets) GetChannels() []FacetOption`

GetChannels returns the Channels field if non-nil, zero value otherwise.

### GetChannelsOk

`func (o *SearchSectionFacets) GetChannelsOk() (*[]FacetOption, bool)`

GetChannelsOk returns a tuple with the Channels field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetChannels

`func (o *SearchSectionFacets) SetChannels(v []FacetOption)`

SetChannels sets Channels field to given value.



[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


