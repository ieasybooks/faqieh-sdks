# ListChannels200Response

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Data** | [**[]Channel**](Channel.md) |  | 
**Pagination** | [**Pagination**](Pagination.md) |  | 

## Methods

### NewListChannels200Response

`func NewListChannels200Response(data []Channel, pagination Pagination, ) *ListChannels200Response`

NewListChannels200Response instantiates a new ListChannels200Response object
This constructor will assign default values to properties that have it defined,
and makes sure properties required by API are set, but the set of arguments
will change when the set of required properties is changed

### NewListChannels200ResponseWithDefaults

`func NewListChannels200ResponseWithDefaults() *ListChannels200Response`

NewListChannels200ResponseWithDefaults instantiates a new ListChannels200Response object
This constructor will only assign default values to properties that have it defined,
but it doesn't guarantee that properties required by API are set

### GetData

`func (o *ListChannels200Response) GetData() []Channel`

GetData returns the Data field if non-nil, zero value otherwise.

### GetDataOk

`func (o *ListChannels200Response) GetDataOk() (*[]Channel, bool)`

GetDataOk returns a tuple with the Data field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetData

`func (o *ListChannels200Response) SetData(v []Channel)`

SetData sets Data field to given value.


### GetPagination

`func (o *ListChannels200Response) GetPagination() Pagination`

GetPagination returns the Pagination field if non-nil, zero value otherwise.

### GetPaginationOk

`func (o *ListChannels200Response) GetPaginationOk() (*Pagination, bool)`

GetPaginationOk returns a tuple with the Pagination field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetPagination

`func (o *ListChannels200Response) SetPagination(v Pagination)`

SetPagination sets Pagination field to given value.



[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


