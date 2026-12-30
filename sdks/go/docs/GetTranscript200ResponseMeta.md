# GetTranscript200ResponseMeta

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**AudioVersion** | **NullableString** |  | 
**UpdatedAt** | **time.Time** |  | 

## Methods

### NewGetTranscript200ResponseMeta

`func NewGetTranscript200ResponseMeta(audioVersion NullableString, updatedAt time.Time, ) *GetTranscript200ResponseMeta`

NewGetTranscript200ResponseMeta instantiates a new GetTranscript200ResponseMeta object
This constructor will assign default values to properties that have it defined,
and makes sure properties required by API are set, but the set of arguments
will change when the set of required properties is changed

### NewGetTranscript200ResponseMetaWithDefaults

`func NewGetTranscript200ResponseMetaWithDefaults() *GetTranscript200ResponseMeta`

NewGetTranscript200ResponseMetaWithDefaults instantiates a new GetTranscript200ResponseMeta object
This constructor will only assign default values to properties that have it defined,
but it doesn't guarantee that properties required by API are set

### GetAudioVersion

`func (o *GetTranscript200ResponseMeta) GetAudioVersion() string`

GetAudioVersion returns the AudioVersion field if non-nil, zero value otherwise.

### GetAudioVersionOk

`func (o *GetTranscript200ResponseMeta) GetAudioVersionOk() (*string, bool)`

GetAudioVersionOk returns a tuple with the AudioVersion field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetAudioVersion

`func (o *GetTranscript200ResponseMeta) SetAudioVersion(v string)`

SetAudioVersion sets AudioVersion field to given value.


### SetAudioVersionNil

`func (o *GetTranscript200ResponseMeta) SetAudioVersionNil(b bool)`

 SetAudioVersionNil sets the value for AudioVersion to be an explicit nil

### UnsetAudioVersion
`func (o *GetTranscript200ResponseMeta) UnsetAudioVersion()`

UnsetAudioVersion ensures that no value is present for AudioVersion, not even an explicit nil
### GetUpdatedAt

`func (o *GetTranscript200ResponseMeta) GetUpdatedAt() time.Time`

GetUpdatedAt returns the UpdatedAt field if non-nil, zero value otherwise.

### GetUpdatedAtOk

`func (o *GetTranscript200ResponseMeta) GetUpdatedAtOk() (*time.Time, bool)`

GetUpdatedAtOk returns a tuple with the UpdatedAt field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetUpdatedAt

`func (o *GetTranscript200ResponseMeta) SetUpdatedAt(v time.Time)`

SetUpdatedAt sets UpdatedAt field to given value.



[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


