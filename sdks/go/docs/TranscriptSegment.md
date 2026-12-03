# TranscriptSegment

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Id** | **int64** |  | 
**Url** | Pointer to **string** | Localized Faqieh webpage URL with t set to the segment&#39;s start time in seconds. | [optional] 
**Content** | Pointer to **NullableString** |  | [optional] 
**HighlightedContent** | Pointer to **NullableString** | Content with &#x60;&lt;mark&gt;&#x60; tags around query matches, as rendered by the web UI. Null when the segment is not part of a search result (for example plain transcript listings). | [optional] 
**StartTime** | Pointer to **float32** |  | [optional] 
**EndTime** | Pointer to **float32** |  | [optional] 
**FormattedTimestamp** | Pointer to **string** |  | [optional] 

## Methods

### NewTranscriptSegment

`func NewTranscriptSegment(id int64, ) *TranscriptSegment`

NewTranscriptSegment instantiates a new TranscriptSegment object
This constructor will assign default values to properties that have it defined,
and makes sure properties required by API are set, but the set of arguments
will change when the set of required properties is changed

### NewTranscriptSegmentWithDefaults

`func NewTranscriptSegmentWithDefaults() *TranscriptSegment`

NewTranscriptSegmentWithDefaults instantiates a new TranscriptSegment object
This constructor will only assign default values to properties that have it defined,
but it doesn't guarantee that properties required by API are set

### GetId

`func (o *TranscriptSegment) GetId() int64`

GetId returns the Id field if non-nil, zero value otherwise.

### GetIdOk

`func (o *TranscriptSegment) GetIdOk() (*int64, bool)`

GetIdOk returns a tuple with the Id field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetId

`func (o *TranscriptSegment) SetId(v int64)`

SetId sets Id field to given value.


### GetUrl

`func (o *TranscriptSegment) GetUrl() string`

GetUrl returns the Url field if non-nil, zero value otherwise.

### GetUrlOk

`func (o *TranscriptSegment) GetUrlOk() (*string, bool)`

GetUrlOk returns a tuple with the Url field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetUrl

`func (o *TranscriptSegment) SetUrl(v string)`

SetUrl sets Url field to given value.

### HasUrl

`func (o *TranscriptSegment) HasUrl() bool`

HasUrl returns a boolean if a field has been set.

### GetContent

`func (o *TranscriptSegment) GetContent() string`

GetContent returns the Content field if non-nil, zero value otherwise.

### GetContentOk

`func (o *TranscriptSegment) GetContentOk() (*string, bool)`

GetContentOk returns a tuple with the Content field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetContent

`func (o *TranscriptSegment) SetContent(v string)`

SetContent sets Content field to given value.

### HasContent

`func (o *TranscriptSegment) HasContent() bool`

HasContent returns a boolean if a field has been set.

### SetContentNil

`func (o *TranscriptSegment) SetContentNil(b bool)`

 SetContentNil sets the value for Content to be an explicit nil

### UnsetContent
`func (o *TranscriptSegment) UnsetContent()`

UnsetContent ensures that no value is present for Content, not even an explicit nil
### GetHighlightedContent

`func (o *TranscriptSegment) GetHighlightedContent() string`

GetHighlightedContent returns the HighlightedContent field if non-nil, zero value otherwise.

### GetHighlightedContentOk

`func (o *TranscriptSegment) GetHighlightedContentOk() (*string, bool)`

GetHighlightedContentOk returns a tuple with the HighlightedContent field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetHighlightedContent

`func (o *TranscriptSegment) SetHighlightedContent(v string)`

SetHighlightedContent sets HighlightedContent field to given value.

### HasHighlightedContent

`func (o *TranscriptSegment) HasHighlightedContent() bool`

HasHighlightedContent returns a boolean if a field has been set.

### SetHighlightedContentNil

`func (o *TranscriptSegment) SetHighlightedContentNil(b bool)`

 SetHighlightedContentNil sets the value for HighlightedContent to be an explicit nil

### UnsetHighlightedContent
`func (o *TranscriptSegment) UnsetHighlightedContent()`

UnsetHighlightedContent ensures that no value is present for HighlightedContent, not even an explicit nil
### GetStartTime

`func (o *TranscriptSegment) GetStartTime() float32`

GetStartTime returns the StartTime field if non-nil, zero value otherwise.

### GetStartTimeOk

`func (o *TranscriptSegment) GetStartTimeOk() (*float32, bool)`

GetStartTimeOk returns a tuple with the StartTime field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetStartTime

`func (o *TranscriptSegment) SetStartTime(v float32)`

SetStartTime sets StartTime field to given value.

### HasStartTime

`func (o *TranscriptSegment) HasStartTime() bool`

HasStartTime returns a boolean if a field has been set.

### GetEndTime

`func (o *TranscriptSegment) GetEndTime() float32`

GetEndTime returns the EndTime field if non-nil, zero value otherwise.

### GetEndTimeOk

`func (o *TranscriptSegment) GetEndTimeOk() (*float32, bool)`

GetEndTimeOk returns a tuple with the EndTime field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetEndTime

`func (o *TranscriptSegment) SetEndTime(v float32)`

SetEndTime sets EndTime field to given value.

### HasEndTime

`func (o *TranscriptSegment) HasEndTime() bool`

HasEndTime returns a boolean if a field has been set.

### GetFormattedTimestamp

`func (o *TranscriptSegment) GetFormattedTimestamp() string`

GetFormattedTimestamp returns the FormattedTimestamp field if non-nil, zero value otherwise.

### GetFormattedTimestampOk

`func (o *TranscriptSegment) GetFormattedTimestampOk() (*string, bool)`

GetFormattedTimestampOk returns a tuple with the FormattedTimestamp field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetFormattedTimestamp

`func (o *TranscriptSegment) SetFormattedTimestamp(v string)`

SetFormattedTimestamp sets FormattedTimestamp field to given value.

### HasFormattedTimestamp

`func (o *TranscriptSegment) HasFormattedTimestamp() bool`

HasFormattedTimestamp returns a boolean if a field has been set.


[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


