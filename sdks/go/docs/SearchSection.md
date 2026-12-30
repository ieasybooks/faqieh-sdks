# SearchSection

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Results** | **[]map[string]interface{}** |  | 
**NextPage** | **NullableInt64** |  | 
**Facets** | Pointer to [**SearchSectionFacets**](SearchSectionFacets.md) |  | [optional] 

## Methods

### NewSearchSection

`func NewSearchSection(results []map[string]interface{}, nextPage NullableInt64, ) *SearchSection`

NewSearchSection instantiates a new SearchSection object
This constructor will assign default values to properties that have it defined,
and makes sure properties required by API are set, but the set of arguments
will change when the set of required properties is changed

### NewSearchSectionWithDefaults

`func NewSearchSectionWithDefaults() *SearchSection`

NewSearchSectionWithDefaults instantiates a new SearchSection object
This constructor will only assign default values to properties that have it defined,
but it doesn't guarantee that properties required by API are set

### GetResults

`func (o *SearchSection) GetResults() []map[string]interface{}`

GetResults returns the Results field if non-nil, zero value otherwise.

### GetResultsOk

`func (o *SearchSection) GetResultsOk() (*[]map[string]interface{}, bool)`

GetResultsOk returns a tuple with the Results field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetResults

`func (o *SearchSection) SetResults(v []map[string]interface{})`

SetResults sets Results field to given value.


### GetNextPage

`func (o *SearchSection) GetNextPage() int64`

GetNextPage returns the NextPage field if non-nil, zero value otherwise.

### GetNextPageOk

`func (o *SearchSection) GetNextPageOk() (*int64, bool)`

GetNextPageOk returns a tuple with the NextPage field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetNextPage

`func (o *SearchSection) SetNextPage(v int64)`

SetNextPage sets NextPage field to given value.


### SetNextPageNil

`func (o *SearchSection) SetNextPageNil(b bool)`

 SetNextPageNil sets the value for NextPage to be an explicit nil

### UnsetNextPage
`func (o *SearchSection) UnsetNextPage()`

UnsetNextPage ensures that no value is present for NextPage, not even an explicit nil
### GetFacets

`func (o *SearchSection) GetFacets() SearchSectionFacets`

GetFacets returns the Facets field if non-nil, zero value otherwise.

### GetFacetsOk

`func (o *SearchSection) GetFacetsOk() (*SearchSectionFacets, bool)`

GetFacetsOk returns a tuple with the Facets field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetFacets

`func (o *SearchSection) SetFacets(v SearchSectionFacets)`

SetFacets sets Facets field to given value.

### HasFacets

`func (o *SearchSection) HasFacets() bool`

HasFacets returns a boolean if a field has been set.


[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


