# DownloadMeta

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Checkpoint** | **int64** | Initialize an empty library from the first response. Advance an existing checkpoint only through catalog changes. | 
**PlaylistVersion** | Pointer to **string** | Live version of ordered membership, positions and hosted audio on playlist media pages. | [optional] 

## Methods

### NewDownloadMeta

`func NewDownloadMeta(checkpoint int64, ) *DownloadMeta`

NewDownloadMeta instantiates a new DownloadMeta object
This constructor will assign default values to properties that have it defined,
and makes sure properties required by API are set, but the set of arguments
will change when the set of required properties is changed

### NewDownloadMetaWithDefaults

`func NewDownloadMetaWithDefaults() *DownloadMeta`

NewDownloadMetaWithDefaults instantiates a new DownloadMeta object
This constructor will only assign default values to properties that have it defined,
but it doesn't guarantee that properties required by API are set

### GetCheckpoint

`func (o *DownloadMeta) GetCheckpoint() int64`

GetCheckpoint returns the Checkpoint field if non-nil, zero value otherwise.

### GetCheckpointOk

`func (o *DownloadMeta) GetCheckpointOk() (*int64, bool)`

GetCheckpointOk returns a tuple with the Checkpoint field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetCheckpoint

`func (o *DownloadMeta) SetCheckpoint(v int64)`

SetCheckpoint sets Checkpoint field to given value.


### GetPlaylistVersion

`func (o *DownloadMeta) GetPlaylistVersion() string`

GetPlaylistVersion returns the PlaylistVersion field if non-nil, zero value otherwise.

### GetPlaylistVersionOk

`func (o *DownloadMeta) GetPlaylistVersionOk() (*string, bool)`

GetPlaylistVersionOk returns a tuple with the PlaylistVersion field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetPlaylistVersion

`func (o *DownloadMeta) SetPlaylistVersion(v string)`

SetPlaylistVersion sets PlaylistVersion field to given value.

### HasPlaylistVersion

`func (o *DownloadMeta) HasPlaylistVersion() bool`

HasPlaylistVersion returns a boolean if a field has been set.


[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


