# GetTranscript200Response

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Data** | [**TranscriptDetail**](TranscriptDetail.md) |  | 
**Meta** | Pointer to [**GetTranscript200ResponseMeta**](GetTranscript200ResponseMeta.md) |  | [optional] 
**Pagination** | Pointer to [**Pagination**](Pagination.md) |  | [optional] 

## Methods

### NewGetTranscript200Response

`func NewGetTranscript200Response(data TranscriptDetail, ) *GetTranscript200Response`

NewGetTranscript200Response instantiates a new GetTranscript200Response object
This constructor will assign default values to properties that have it defined,
and makes sure properties required by API are set, but the set of arguments
will change when the set of required properties is changed

### NewGetTranscript200ResponseWithDefaults

`func NewGetTranscript200ResponseWithDefaults() *GetTranscript200Response`

NewGetTranscript200ResponseWithDefaults instantiates a new GetTranscript200Response object
This constructor will only assign default values to properties that have it defined,
but it doesn't guarantee that properties required by API are set

### GetData

`func (o *GetTranscript200Response) GetData() TranscriptDetail`

GetData returns the Data field if non-nil, zero value otherwise.

### GetDataOk

`func (o *GetTranscript200Response) GetDataOk() (*TranscriptDetail, bool)`

GetDataOk returns a tuple with the Data field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetData

`func (o *GetTranscript200Response) SetData(v TranscriptDetail)`

SetData sets Data field to given value.


### GetMeta

`func (o *GetTranscript200Response) GetMeta() GetTranscript200ResponseMeta`

GetMeta returns the Meta field if non-nil, zero value otherwise.

### GetMetaOk

`func (o *GetTranscript200Response) GetMetaOk() (*GetTranscript200ResponseMeta, bool)`

GetMetaOk returns a tuple with the Meta field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetMeta

`func (o *GetTranscript200Response) SetMeta(v GetTranscript200ResponseMeta)`

SetMeta sets Meta field to given value.

### HasMeta

`func (o *GetTranscript200Response) HasMeta() bool`

HasMeta returns a boolean if a field has been set.

### GetPagination

`func (o *GetTranscript200Response) GetPagination() Pagination`

GetPagination returns the Pagination field if non-nil, zero value otherwise.

### GetPaginationOk

`func (o *GetTranscript200Response) GetPaginationOk() (*Pagination, bool)`

GetPaginationOk returns a tuple with the Pagination field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetPagination

`func (o *GetTranscript200Response) SetPagination(v Pagination)`

SetPagination sets Pagination field to given value.

### HasPagination

`func (o *GetTranscript200Response) HasPagination() bool`

HasPagination returns a boolean if a field has been set.


[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


