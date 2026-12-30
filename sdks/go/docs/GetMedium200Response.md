# GetMedium200Response

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Meta** | Pointer to [**DownloadMeta**](DownloadMeta.md) |  | [optional] 
**Data** | [**Medium**](Medium.md) |  | 

## Methods

### NewGetMedium200Response

`func NewGetMedium200Response(data Medium, ) *GetMedium200Response`

NewGetMedium200Response instantiates a new GetMedium200Response object
This constructor will assign default values to properties that have it defined,
and makes sure properties required by API are set, but the set of arguments
will change when the set of required properties is changed

### NewGetMedium200ResponseWithDefaults

`func NewGetMedium200ResponseWithDefaults() *GetMedium200Response`

NewGetMedium200ResponseWithDefaults instantiates a new GetMedium200Response object
This constructor will only assign default values to properties that have it defined,
but it doesn't guarantee that properties required by API are set

### GetMeta

`func (o *GetMedium200Response) GetMeta() DownloadMeta`

GetMeta returns the Meta field if non-nil, zero value otherwise.

### GetMetaOk

`func (o *GetMedium200Response) GetMetaOk() (*DownloadMeta, bool)`

GetMetaOk returns a tuple with the Meta field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetMeta

`func (o *GetMedium200Response) SetMeta(v DownloadMeta)`

SetMeta sets Meta field to given value.

### HasMeta

`func (o *GetMedium200Response) HasMeta() bool`

HasMeta returns a boolean if a field has been set.

### GetData

`func (o *GetMedium200Response) GetData() Medium`

GetData returns the Data field if non-nil, zero value otherwise.

### GetDataOk

`func (o *GetMedium200Response) GetDataOk() (*Medium, bool)`

GetDataOk returns a tuple with the Data field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetData

`func (o *GetMedium200Response) SetData(v Medium)`

SetData sets Data field to given value.



[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


