# TranscriptDetail

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Language** | **string** |  | 
**MediumId** | **int64** |  | 
**Url** | **string** | Localized Faqieh webpage URL for the recording containing this transcript. | 
**SegmentsCount** | **int64** |  | 
**DownloadUrls** | [**DownloadUrls**](DownloadUrls.md) |  | 
**Segments** | [**[]TranscriptSegment**](TranscriptSegment.md) |  | 

## Methods

### NewTranscriptDetail

`func NewTranscriptDetail(language string, mediumId int64, url string, segmentsCount int64, downloadUrls DownloadUrls, segments []TranscriptSegment, ) *TranscriptDetail`

NewTranscriptDetail instantiates a new TranscriptDetail object
This constructor will assign default values to properties that have it defined,
and makes sure properties required by API are set, but the set of arguments
will change when the set of required properties is changed

### NewTranscriptDetailWithDefaults

`func NewTranscriptDetailWithDefaults() *TranscriptDetail`

NewTranscriptDetailWithDefaults instantiates a new TranscriptDetail object
This constructor will only assign default values to properties that have it defined,
but it doesn't guarantee that properties required by API are set

### GetLanguage

`func (o *TranscriptDetail) GetLanguage() string`

GetLanguage returns the Language field if non-nil, zero value otherwise.

### GetLanguageOk

`func (o *TranscriptDetail) GetLanguageOk() (*string, bool)`

GetLanguageOk returns a tuple with the Language field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetLanguage

`func (o *TranscriptDetail) SetLanguage(v string)`

SetLanguage sets Language field to given value.


### GetMediumId

`func (o *TranscriptDetail) GetMediumId() int64`

GetMediumId returns the MediumId field if non-nil, zero value otherwise.

### GetMediumIdOk

`func (o *TranscriptDetail) GetMediumIdOk() (*int64, bool)`

GetMediumIdOk returns a tuple with the MediumId field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetMediumId

`func (o *TranscriptDetail) SetMediumId(v int64)`

SetMediumId sets MediumId field to given value.


### GetUrl

`func (o *TranscriptDetail) GetUrl() string`

GetUrl returns the Url field if non-nil, zero value otherwise.

### GetUrlOk

`func (o *TranscriptDetail) GetUrlOk() (*string, bool)`

GetUrlOk returns a tuple with the Url field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetUrl

`func (o *TranscriptDetail) SetUrl(v string)`

SetUrl sets Url field to given value.


### GetSegmentsCount

`func (o *TranscriptDetail) GetSegmentsCount() int64`

GetSegmentsCount returns the SegmentsCount field if non-nil, zero value otherwise.

### GetSegmentsCountOk

`func (o *TranscriptDetail) GetSegmentsCountOk() (*int64, bool)`

GetSegmentsCountOk returns a tuple with the SegmentsCount field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetSegmentsCount

`func (o *TranscriptDetail) SetSegmentsCount(v int64)`

SetSegmentsCount sets SegmentsCount field to given value.


### GetDownloadUrls

`func (o *TranscriptDetail) GetDownloadUrls() DownloadUrls`

GetDownloadUrls returns the DownloadUrls field if non-nil, zero value otherwise.

### GetDownloadUrlsOk

`func (o *TranscriptDetail) GetDownloadUrlsOk() (*DownloadUrls, bool)`

GetDownloadUrlsOk returns a tuple with the DownloadUrls field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetDownloadUrls

`func (o *TranscriptDetail) SetDownloadUrls(v DownloadUrls)`

SetDownloadUrls sets DownloadUrls field to given value.


### GetSegments

`func (o *TranscriptDetail) GetSegments() []TranscriptSegment`

GetSegments returns the Segments field if non-nil, zero value otherwise.

### GetSegmentsOk

`func (o *TranscriptDetail) GetSegmentsOk() (*[]TranscriptSegment, bool)`

GetSegmentsOk returns a tuple with the Segments field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetSegments

`func (o *TranscriptDetail) SetSegments(v []TranscriptSegment)`

SetSegments sets Segments field to given value.



[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


