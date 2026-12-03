# TranscriptSearchResult

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Id** | **int64** |  | 
**Url** | **string** | Localized Faqieh webpage URL with t set to the segment&#39;s start time in seconds. | 
**Content** | Pointer to **NullableString** |  | [optional] 
**HighlightedContent** | Pointer to **NullableString** | Content with &#x60;&lt;mark&gt;&#x60; tags around query matches, as rendered by the web UI. Null when the segment is not part of a search result (for example plain transcript listings). | [optional] 
**StartTime** | Pointer to **float32** |  | [optional] 
**EndTime** | Pointer to **float32** |  | [optional] 
**FormattedTimestamp** | Pointer to **string** |  | [optional] 
**TranscriptId** | **int64** |  | 
**Language** | **string** |  | 
**MediumId** | **int64** |  | 
**MediumTitle** | **string** |  | 
**MediumUrl** | **string** |  | 
**TranscriptUrl** | **string** |  | 

## Methods

### NewTranscriptSearchResult

`func NewTranscriptSearchResult(id int64, url string, transcriptId int64, language string, mediumId int64, mediumTitle string, mediumUrl string, transcriptUrl string, ) *TranscriptSearchResult`

NewTranscriptSearchResult instantiates a new TranscriptSearchResult object
This constructor will assign default values to properties that have it defined,
and makes sure properties required by API are set, but the set of arguments
will change when the set of required properties is changed

### NewTranscriptSearchResultWithDefaults

`func NewTranscriptSearchResultWithDefaults() *TranscriptSearchResult`

NewTranscriptSearchResultWithDefaults instantiates a new TranscriptSearchResult object
This constructor will only assign default values to properties that have it defined,
but it doesn't guarantee that properties required by API are set

### GetId

`func (o *TranscriptSearchResult) GetId() int64`

GetId returns the Id field if non-nil, zero value otherwise.

### GetIdOk

`func (o *TranscriptSearchResult) GetIdOk() (*int64, bool)`

GetIdOk returns a tuple with the Id field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetId

`func (o *TranscriptSearchResult) SetId(v int64)`

SetId sets Id field to given value.


### GetUrl

`func (o *TranscriptSearchResult) GetUrl() string`

GetUrl returns the Url field if non-nil, zero value otherwise.

### GetUrlOk

`func (o *TranscriptSearchResult) GetUrlOk() (*string, bool)`

GetUrlOk returns a tuple with the Url field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetUrl

`func (o *TranscriptSearchResult) SetUrl(v string)`

SetUrl sets Url field to given value.


### GetContent

`func (o *TranscriptSearchResult) GetContent() string`

GetContent returns the Content field if non-nil, zero value otherwise.

### GetContentOk

`func (o *TranscriptSearchResult) GetContentOk() (*string, bool)`

GetContentOk returns a tuple with the Content field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetContent

`func (o *TranscriptSearchResult) SetContent(v string)`

SetContent sets Content field to given value.

### HasContent

`func (o *TranscriptSearchResult) HasContent() bool`

HasContent returns a boolean if a field has been set.

### SetContentNil

`func (o *TranscriptSearchResult) SetContentNil(b bool)`

 SetContentNil sets the value for Content to be an explicit nil

### UnsetContent
`func (o *TranscriptSearchResult) UnsetContent()`

UnsetContent ensures that no value is present for Content, not even an explicit nil
### GetHighlightedContent

`func (o *TranscriptSearchResult) GetHighlightedContent() string`

GetHighlightedContent returns the HighlightedContent field if non-nil, zero value otherwise.

### GetHighlightedContentOk

`func (o *TranscriptSearchResult) GetHighlightedContentOk() (*string, bool)`

GetHighlightedContentOk returns a tuple with the HighlightedContent field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetHighlightedContent

`func (o *TranscriptSearchResult) SetHighlightedContent(v string)`

SetHighlightedContent sets HighlightedContent field to given value.

### HasHighlightedContent

`func (o *TranscriptSearchResult) HasHighlightedContent() bool`

HasHighlightedContent returns a boolean if a field has been set.

### SetHighlightedContentNil

`func (o *TranscriptSearchResult) SetHighlightedContentNil(b bool)`

 SetHighlightedContentNil sets the value for HighlightedContent to be an explicit nil

### UnsetHighlightedContent
`func (o *TranscriptSearchResult) UnsetHighlightedContent()`

UnsetHighlightedContent ensures that no value is present for HighlightedContent, not even an explicit nil
### GetStartTime

`func (o *TranscriptSearchResult) GetStartTime() float32`

GetStartTime returns the StartTime field if non-nil, zero value otherwise.

### GetStartTimeOk

`func (o *TranscriptSearchResult) GetStartTimeOk() (*float32, bool)`

GetStartTimeOk returns a tuple with the StartTime field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetStartTime

`func (o *TranscriptSearchResult) SetStartTime(v float32)`

SetStartTime sets StartTime field to given value.

### HasStartTime

`func (o *TranscriptSearchResult) HasStartTime() bool`

HasStartTime returns a boolean if a field has been set.

### GetEndTime

`func (o *TranscriptSearchResult) GetEndTime() float32`

GetEndTime returns the EndTime field if non-nil, zero value otherwise.

### GetEndTimeOk

`func (o *TranscriptSearchResult) GetEndTimeOk() (*float32, bool)`

GetEndTimeOk returns a tuple with the EndTime field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetEndTime

`func (o *TranscriptSearchResult) SetEndTime(v float32)`

SetEndTime sets EndTime field to given value.

### HasEndTime

`func (o *TranscriptSearchResult) HasEndTime() bool`

HasEndTime returns a boolean if a field has been set.

### GetFormattedTimestamp

`func (o *TranscriptSearchResult) GetFormattedTimestamp() string`

GetFormattedTimestamp returns the FormattedTimestamp field if non-nil, zero value otherwise.

### GetFormattedTimestampOk

`func (o *TranscriptSearchResult) GetFormattedTimestampOk() (*string, bool)`

GetFormattedTimestampOk returns a tuple with the FormattedTimestamp field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetFormattedTimestamp

`func (o *TranscriptSearchResult) SetFormattedTimestamp(v string)`

SetFormattedTimestamp sets FormattedTimestamp field to given value.

### HasFormattedTimestamp

`func (o *TranscriptSearchResult) HasFormattedTimestamp() bool`

HasFormattedTimestamp returns a boolean if a field has been set.

### GetTranscriptId

`func (o *TranscriptSearchResult) GetTranscriptId() int64`

GetTranscriptId returns the TranscriptId field if non-nil, zero value otherwise.

### GetTranscriptIdOk

`func (o *TranscriptSearchResult) GetTranscriptIdOk() (*int64, bool)`

GetTranscriptIdOk returns a tuple with the TranscriptId field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetTranscriptId

`func (o *TranscriptSearchResult) SetTranscriptId(v int64)`

SetTranscriptId sets TranscriptId field to given value.


### GetLanguage

`func (o *TranscriptSearchResult) GetLanguage() string`

GetLanguage returns the Language field if non-nil, zero value otherwise.

### GetLanguageOk

`func (o *TranscriptSearchResult) GetLanguageOk() (*string, bool)`

GetLanguageOk returns a tuple with the Language field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetLanguage

`func (o *TranscriptSearchResult) SetLanguage(v string)`

SetLanguage sets Language field to given value.


### GetMediumId

`func (o *TranscriptSearchResult) GetMediumId() int64`

GetMediumId returns the MediumId field if non-nil, zero value otherwise.

### GetMediumIdOk

`func (o *TranscriptSearchResult) GetMediumIdOk() (*int64, bool)`

GetMediumIdOk returns a tuple with the MediumId field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetMediumId

`func (o *TranscriptSearchResult) SetMediumId(v int64)`

SetMediumId sets MediumId field to given value.


### GetMediumTitle

`func (o *TranscriptSearchResult) GetMediumTitle() string`

GetMediumTitle returns the MediumTitle field if non-nil, zero value otherwise.

### GetMediumTitleOk

`func (o *TranscriptSearchResult) GetMediumTitleOk() (*string, bool)`

GetMediumTitleOk returns a tuple with the MediumTitle field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetMediumTitle

`func (o *TranscriptSearchResult) SetMediumTitle(v string)`

SetMediumTitle sets MediumTitle field to given value.


### GetMediumUrl

`func (o *TranscriptSearchResult) GetMediumUrl() string`

GetMediumUrl returns the MediumUrl field if non-nil, zero value otherwise.

### GetMediumUrlOk

`func (o *TranscriptSearchResult) GetMediumUrlOk() (*string, bool)`

GetMediumUrlOk returns a tuple with the MediumUrl field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetMediumUrl

`func (o *TranscriptSearchResult) SetMediumUrl(v string)`

SetMediumUrl sets MediumUrl field to given value.


### GetTranscriptUrl

`func (o *TranscriptSearchResult) GetTranscriptUrl() string`

GetTranscriptUrl returns the TranscriptUrl field if non-nil, zero value otherwise.

### GetTranscriptUrlOk

`func (o *TranscriptSearchResult) GetTranscriptUrlOk() (*string, bool)`

GetTranscriptUrlOk returns a tuple with the TranscriptUrl field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetTranscriptUrl

`func (o *TranscriptSearchResult) SetTranscriptUrl(v string)`

SetTranscriptUrl sets TranscriptUrl field to given value.



[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


