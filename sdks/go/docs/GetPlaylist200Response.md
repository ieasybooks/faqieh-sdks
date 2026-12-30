# GetPlaylist200Response

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Meta** | Pointer to [**DownloadMeta**](DownloadMeta.md) |  | [optional] 
**Data** | [**Playlist**](Playlist.md) |  | 

## Methods

### NewGetPlaylist200Response

`func NewGetPlaylist200Response(data Playlist, ) *GetPlaylist200Response`

NewGetPlaylist200Response instantiates a new GetPlaylist200Response object
This constructor will assign default values to properties that have it defined,
and makes sure properties required by API are set, but the set of arguments
will change when the set of required properties is changed

### NewGetPlaylist200ResponseWithDefaults

`func NewGetPlaylist200ResponseWithDefaults() *GetPlaylist200Response`

NewGetPlaylist200ResponseWithDefaults instantiates a new GetPlaylist200Response object
This constructor will only assign default values to properties that have it defined,
but it doesn't guarantee that properties required by API are set

### GetMeta

`func (o *GetPlaylist200Response) GetMeta() DownloadMeta`

GetMeta returns the Meta field if non-nil, zero value otherwise.

### GetMetaOk

`func (o *GetPlaylist200Response) GetMetaOk() (*DownloadMeta, bool)`

GetMetaOk returns a tuple with the Meta field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetMeta

`func (o *GetPlaylist200Response) SetMeta(v DownloadMeta)`

SetMeta sets Meta field to given value.

### HasMeta

`func (o *GetPlaylist200Response) HasMeta() bool`

HasMeta returns a boolean if a field has been set.

### GetData

`func (o *GetPlaylist200Response) GetData() Playlist`

GetData returns the Data field if non-nil, zero value otherwise.

### GetDataOk

`func (o *GetPlaylist200Response) GetDataOk() (*Playlist, bool)`

GetDataOk returns a tuple with the Data field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetData

`func (o *GetPlaylist200Response) SetData(v Playlist)`

SetData sets Data field to given value.



[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


