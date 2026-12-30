
# GetTranscript200Response


## Properties

Name | Type
------------ | -------------
`data` | [TranscriptDetail](TranscriptDetail.md)
`meta` | [GetTranscript200ResponseMeta](GetTranscript200ResponseMeta.md)
`pagination` | [Pagination](Pagination.md)

## Example

```typescript
import type { GetTranscript200Response } from '@ieasybooks/faqieh'

// TODO: Update the object below with actual values
const example = {
  "data": null,
  "meta": null,
  "pagination": null,
} satisfies GetTranscript200Response

console.log(example)

// Convert the instance to a JSON string
const exampleJSON: string = JSON.stringify(example)
console.log(exampleJSON)

// Parse the JSON string back to an object
const exampleParsed = JSON.parse(exampleJSON) as GetTranscript200Response
console.log(exampleParsed)
```

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


