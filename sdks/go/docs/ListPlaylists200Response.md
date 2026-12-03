# ListPlaylists200Response

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Data** | [**[]Playlist**](Playlist.md) |  | 
**Pagination** | [**Pagination**](Pagination.md) |  | 

## Methods

### NewListPlaylists200Response

`func NewListPlaylists200Response(data []Playlist, pagination Pagination, ) *ListPlaylists200Response`

NewListPlaylists200Response instantiates a new ListPlaylists200Response object
This constructor will assign default values to properties that have it defined,
and makes sure properties required by API are set, but the set of arguments
will change when the set of required properties is changed

### NewListPlaylists200ResponseWithDefaults

`func NewListPlaylists200ResponseWithDefaults() *ListPlaylists200Response`

NewListPlaylists200ResponseWithDefaults instantiates a new ListPlaylists200Response object
This constructor will only assign default values to properties that have it defined,
but it doesn't guarantee that properties required by API are set

### GetData

`func (o *ListPlaylists200Response) GetData() []Playlist`

GetData returns the Data field if non-nil, zero value otherwise.

### GetDataOk

`func (o *ListPlaylists200Response) GetDataOk() (*[]Playlist, bool)`

GetDataOk returns a tuple with the Data field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetData

`func (o *ListPlaylists200Response) SetData(v []Playlist)`

SetData sets Data field to given value.


### GetPagination

`func (o *ListPlaylists200Response) GetPagination() Pagination`

GetPagination returns the Pagination field if non-nil, zero value otherwise.

### GetPaginationOk

`func (o *ListPlaylists200Response) GetPaginationOk() (*Pagination, bool)`

GetPaginationOk returns a tuple with the Pagination field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetPagination

`func (o *ListPlaylists200Response) SetPagination(v Pagination)`

SetPagination sets Pagination field to given value.



[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


