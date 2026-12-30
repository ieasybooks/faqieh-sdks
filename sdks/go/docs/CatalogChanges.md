# CatalogChanges

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Checkpoint** | **int64** |  | 
**Mode** | **string** |  | 
**NextCursor** | **NullableString** |  | 
**Changes** | [**[]CatalogChangesChangesInner**](CatalogChangesChangesInner.md) |  | 

## Methods

### NewCatalogChanges

`func NewCatalogChanges(checkpoint int64, mode string, nextCursor NullableString, changes []CatalogChangesChangesInner, ) *CatalogChanges`

NewCatalogChanges instantiates a new CatalogChanges object
This constructor will assign default values to properties that have it defined,
and makes sure properties required by API are set, but the set of arguments
will change when the set of required properties is changed

### NewCatalogChangesWithDefaults

`func NewCatalogChangesWithDefaults() *CatalogChanges`

NewCatalogChangesWithDefaults instantiates a new CatalogChanges object
This constructor will only assign default values to properties that have it defined,
but it doesn't guarantee that properties required by API are set

### GetCheckpoint

`func (o *CatalogChanges) GetCheckpoint() int64`

GetCheckpoint returns the Checkpoint field if non-nil, zero value otherwise.

### GetCheckpointOk

`func (o *CatalogChanges) GetCheckpointOk() (*int64, bool)`

GetCheckpointOk returns a tuple with the Checkpoint field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetCheckpoint

`func (o *CatalogChanges) SetCheckpoint(v int64)`

SetCheckpoint sets Checkpoint field to given value.


### GetMode

`func (o *CatalogChanges) GetMode() string`

GetMode returns the Mode field if non-nil, zero value otherwise.

### GetModeOk

`func (o *CatalogChanges) GetModeOk() (*string, bool)`

GetModeOk returns a tuple with the Mode field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetMode

`func (o *CatalogChanges) SetMode(v string)`

SetMode sets Mode field to given value.


### GetNextCursor

`func (o *CatalogChanges) GetNextCursor() string`

GetNextCursor returns the NextCursor field if non-nil, zero value otherwise.

### GetNextCursorOk

`func (o *CatalogChanges) GetNextCursorOk() (*string, bool)`

GetNextCursorOk returns a tuple with the NextCursor field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetNextCursor

`func (o *CatalogChanges) SetNextCursor(v string)`

SetNextCursor sets NextCursor field to given value.


### SetNextCursorNil

`func (o *CatalogChanges) SetNextCursorNil(b bool)`

 SetNextCursorNil sets the value for NextCursor to be an explicit nil

### UnsetNextCursor
`func (o *CatalogChanges) UnsetNextCursor()`

UnsetNextCursor ensures that no value is present for NextCursor, not even an explicit nil
### GetChanges

`func (o *CatalogChanges) GetChanges() []CatalogChangesChangesInner`

GetChanges returns the Changes field if non-nil, zero value otherwise.

### GetChangesOk

`func (o *CatalogChanges) GetChangesOk() (*[]CatalogChangesChangesInner, bool)`

GetChangesOk returns a tuple with the Changes field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetChanges

`func (o *CatalogChanges) SetChanges(v []CatalogChangesChangesInner)`

SetChanges sets Changes field to given value.



[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


