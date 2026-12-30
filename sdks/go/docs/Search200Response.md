# Search200Response

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Query** | **string** |  | 
**Data** | [**map[string]SearchSection**](SearchSection.md) |  | 

## Methods

### NewSearch200Response

`func NewSearch200Response(query string, data map[string]SearchSection, ) *Search200Response`

NewSearch200Response instantiates a new Search200Response object
This constructor will assign default values to properties that have it defined,
and makes sure properties required by API are set, but the set of arguments
will change when the set of required properties is changed

### NewSearch200ResponseWithDefaults

`func NewSearch200ResponseWithDefaults() *Search200Response`

NewSearch200ResponseWithDefaults instantiates a new Search200Response object
This constructor will only assign default values to properties that have it defined,
but it doesn't guarantee that properties required by API are set

### GetQuery

`func (o *Search200Response) GetQuery() string`

GetQuery returns the Query field if non-nil, zero value otherwise.

### GetQueryOk

`func (o *Search200Response) GetQueryOk() (*string, bool)`

GetQueryOk returns a tuple with the Query field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetQuery

`func (o *Search200Response) SetQuery(v string)`

SetQuery sets Query field to given value.


### GetData

`func (o *Search200Response) GetData() map[string]SearchSection`

GetData returns the Data field if non-nil, zero value otherwise.

### GetDataOk

`func (o *Search200Response) GetDataOk() (*map[string]SearchSection, bool)`

GetDataOk returns a tuple with the Data field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetData

`func (o *Search200Response) SetData(v map[string]SearchSection)`

SetData sets Data field to given value.



[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


