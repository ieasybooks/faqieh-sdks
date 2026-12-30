# AudioDownload

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Bytes** | **int64** |  | 
**Checksum** | **NullableString** | Active Storage Base64-encoded MD5 when available. | 
**ContentType** | **string** | Audio MIME type, possibly with parameters. | 

## Methods

### NewAudioDownload

`func NewAudioDownload(bytes int64, checksum NullableString, contentType string, ) *AudioDownload`

NewAudioDownload instantiates a new AudioDownload object
This constructor will assign default values to properties that have it defined,
and makes sure properties required by API are set, but the set of arguments
will change when the set of required properties is changed

### NewAudioDownloadWithDefaults

`func NewAudioDownloadWithDefaults() *AudioDownload`

NewAudioDownloadWithDefaults instantiates a new AudioDownload object
This constructor will only assign default values to properties that have it defined,
but it doesn't guarantee that properties required by API are set

### GetBytes

`func (o *AudioDownload) GetBytes() int64`

GetBytes returns the Bytes field if non-nil, zero value otherwise.

### GetBytesOk

`func (o *AudioDownload) GetBytesOk() (*int64, bool)`

GetBytesOk returns a tuple with the Bytes field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetBytes

`func (o *AudioDownload) SetBytes(v int64)`

SetBytes sets Bytes field to given value.


### GetChecksum

`func (o *AudioDownload) GetChecksum() string`

GetChecksum returns the Checksum field if non-nil, zero value otherwise.

### GetChecksumOk

`func (o *AudioDownload) GetChecksumOk() (*string, bool)`

GetChecksumOk returns a tuple with the Checksum field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetChecksum

`func (o *AudioDownload) SetChecksum(v string)`

SetChecksum sets Checksum field to given value.


### SetChecksumNil

`func (o *AudioDownload) SetChecksumNil(b bool)`

 SetChecksumNil sets the value for Checksum to be an explicit nil

### UnsetChecksum
`func (o *AudioDownload) UnsetChecksum()`

UnsetChecksum ensures that no value is present for Checksum, not even an explicit nil
### GetContentType

`func (o *AudioDownload) GetContentType() string`

GetContentType returns the ContentType field if non-nil, zero value otherwise.

### GetContentTypeOk

`func (o *AudioDownload) GetContentTypeOk() (*string, bool)`

GetContentTypeOk returns a tuple with the ContentType field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetContentType

`func (o *AudioDownload) SetContentType(v string)`

SetContentType sets ContentType field to given value.



[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


