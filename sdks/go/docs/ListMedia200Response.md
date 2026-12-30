# ListMedia200Response

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Data** | [**[]Medium**](Medium.md) |  | 
**Meta** | Pointer to [**DownloadMeta**](DownloadMeta.md) |  | [optional] 
**Pagination** | [**Pagination**](Pagination.md) |  | 

## Methods

### NewListMedia200Response

`func NewListMedia200Response(data []Medium, pagination Pagination, ) *ListMedia200Response`

NewListMedia200Response instantiates a new ListMedia200Response object
This constructor will assign default values to properties that have it defined,
and makes sure properties required by API are set, but the set of arguments
will change when the set of required properties is changed

### NewListMedia200ResponseWithDefaults

`func NewListMedia200ResponseWithDefaults() *ListMedia200Response`

NewListMedia200ResponseWithDefaults instantiates a new ListMedia200Response object
This constructor will only assign default values to properties that have it defined,
but it doesn't guarantee that properties required by API are set

### GetData

`func (o *ListMedia200Response) GetData() []Medium`

GetData returns the Data field if non-nil, zero value otherwise.

### GetDataOk

`func (o *ListMedia200Response) GetDataOk() (*[]Medium, bool)`

GetDataOk returns a tuple with the Data field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetData

`func (o *ListMedia200Response) SetData(v []Medium)`

SetData sets Data field to given value.


### GetMeta

`func (o *ListMedia200Response) GetMeta() DownloadMeta`

GetMeta returns the Meta field if non-nil, zero value otherwise.

### GetMetaOk

`func (o *ListMedia200Response) GetMetaOk() (*DownloadMeta, bool)`

GetMetaOk returns a tuple with the Meta field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetMeta

`func (o *ListMedia200Response) SetMeta(v DownloadMeta)`

SetMeta sets Meta field to given value.

### HasMeta

`func (o *ListMedia200Response) HasMeta() bool`

HasMeta returns a boolean if a field has been set.

### GetPagination

`func (o *ListMedia200Response) GetPagination() Pagination`

GetPagination returns the Pagination field if non-nil, zero value otherwise.

### GetPaginationOk

`func (o *ListMedia200Response) GetPaginationOk() (*Pagination, bool)`

GetPaginationOk returns a tuple with the Pagination field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetPagination

`func (o *ListMedia200Response) SetPagination(v Pagination)`

SetPagination sets Pagination field to given value.



[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


