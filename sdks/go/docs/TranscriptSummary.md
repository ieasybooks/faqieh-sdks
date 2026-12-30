# TranscriptSummary

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Language** | **string** |  | 
**UpdatedAt** | Pointer to **time.Time** | With embed&#x3D;download, the transcript version with microsecond precision. | [optional] 
**Url** | **string** | Localized Faqieh webpage URL for the recording containing this transcript. | 
**SegmentsCount** | Pointer to **int64** |  | [optional] 
**DownloadUrls** | [**DownloadUrls**](DownloadUrls.md) |  | 

## Methods

### NewTranscriptSummary

`func NewTranscriptSummary(language string, url string, downloadUrls DownloadUrls, ) *TranscriptSummary`

NewTranscriptSummary instantiates a new TranscriptSummary object
This constructor will assign default values to properties that have it defined,
and makes sure properties required by API are set, but the set of arguments
will change when the set of required properties is changed

### NewTranscriptSummaryWithDefaults

`func NewTranscriptSummaryWithDefaults() *TranscriptSummary`

NewTranscriptSummaryWithDefaults instantiates a new TranscriptSummary object
This constructor will only assign default values to properties that have it defined,
but it doesn't guarantee that properties required by API are set

### GetLanguage

`func (o *TranscriptSummary) GetLanguage() string`

GetLanguage returns the Language field if non-nil, zero value otherwise.

### GetLanguageOk

`func (o *TranscriptSummary) GetLanguageOk() (*string, bool)`

GetLanguageOk returns a tuple with the Language field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetLanguage

`func (o *TranscriptSummary) SetLanguage(v string)`

SetLanguage sets Language field to given value.


### GetUpdatedAt

`func (o *TranscriptSummary) GetUpdatedAt() time.Time`

GetUpdatedAt returns the UpdatedAt field if non-nil, zero value otherwise.

### GetUpdatedAtOk

`func (o *TranscriptSummary) GetUpdatedAtOk() (*time.Time, bool)`

GetUpdatedAtOk returns a tuple with the UpdatedAt field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetUpdatedAt

`func (o *TranscriptSummary) SetUpdatedAt(v time.Time)`

SetUpdatedAt sets UpdatedAt field to given value.

### HasUpdatedAt

`func (o *TranscriptSummary) HasUpdatedAt() bool`

HasUpdatedAt returns a boolean if a field has been set.

### GetUrl

`func (o *TranscriptSummary) GetUrl() string`

GetUrl returns the Url field if non-nil, zero value otherwise.

### GetUrlOk

`func (o *TranscriptSummary) GetUrlOk() (*string, bool)`

GetUrlOk returns a tuple with the Url field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetUrl

`func (o *TranscriptSummary) SetUrl(v string)`

SetUrl sets Url field to given value.


### GetSegmentsCount

`func (o *TranscriptSummary) GetSegmentsCount() int64`

GetSegmentsCount returns the SegmentsCount field if non-nil, zero value otherwise.

### GetSegmentsCountOk

`func (o *TranscriptSummary) GetSegmentsCountOk() (*int64, bool)`

GetSegmentsCountOk returns a tuple with the SegmentsCount field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetSegmentsCount

`func (o *TranscriptSummary) SetSegmentsCount(v int64)`

SetSegmentsCount sets SegmentsCount field to given value.

### HasSegmentsCount

`func (o *TranscriptSummary) HasSegmentsCount() bool`

HasSegmentsCount returns a boolean if a field has been set.

### GetDownloadUrls

`func (o *TranscriptSummary) GetDownloadUrls() DownloadUrls`

GetDownloadUrls returns the DownloadUrls field if non-nil, zero value otherwise.

### GetDownloadUrlsOk

`func (o *TranscriptSummary) GetDownloadUrlsOk() (*DownloadUrls, bool)`

GetDownloadUrlsOk returns a tuple with the DownloadUrls field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetDownloadUrls

`func (o *TranscriptSummary) SetDownloadUrls(v DownloadUrls)`

SetDownloadUrls sets DownloadUrls field to given value.



[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


