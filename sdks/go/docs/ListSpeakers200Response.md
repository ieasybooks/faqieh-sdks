# ListSpeakers200Response

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Data** | [**[]Speaker**](Speaker.md) |  | 
**Pagination** | [**Pagination**](Pagination.md) |  | 

## Methods

### NewListSpeakers200Response

`func NewListSpeakers200Response(data []Speaker, pagination Pagination, ) *ListSpeakers200Response`

NewListSpeakers200Response instantiates a new ListSpeakers200Response object
This constructor will assign default values to properties that have it defined,
and makes sure properties required by API are set, but the set of arguments
will change when the set of required properties is changed

### NewListSpeakers200ResponseWithDefaults

`func NewListSpeakers200ResponseWithDefaults() *ListSpeakers200Response`

NewListSpeakers200ResponseWithDefaults instantiates a new ListSpeakers200Response object
This constructor will only assign default values to properties that have it defined,
but it doesn't guarantee that properties required by API are set

### GetData

`func (o *ListSpeakers200Response) GetData() []Speaker`

GetData returns the Data field if non-nil, zero value otherwise.

### GetDataOk

`func (o *ListSpeakers200Response) GetDataOk() (*[]Speaker, bool)`

GetDataOk returns a tuple with the Data field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetData

`func (o *ListSpeakers200Response) SetData(v []Speaker)`

SetData sets Data field to given value.


### GetPagination

`func (o *ListSpeakers200Response) GetPagination() Pagination`

GetPagination returns the Pagination field if non-nil, zero value otherwise.

### GetPaginationOk

`func (o *ListSpeakers200Response) GetPaginationOk() (*Pagination, bool)`

GetPaginationOk returns a tuple with the Pagination field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetPagination

`func (o *ListSpeakers200Response) SetPagination(v Pagination)`

SetPagination sets Pagination field to given value.



[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


