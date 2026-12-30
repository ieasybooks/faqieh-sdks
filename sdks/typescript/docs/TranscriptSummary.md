
# TranscriptSummary


## Properties

Name | Type
------------ | -------------
`language` | string
`updatedAt` | string
`url` | string
`segmentsCount` | [Int64](Int64.md)
`downloadUrls` | [DownloadUrls](DownloadUrls.md)

## Example

```typescript
import type { TranscriptSummary } from '@ieasybooks/faqieh'

// TODO: Update the object below with actual values
const example = {
  "language": null,
  "updatedAt": null,
  "url": null,
  "segmentsCount": null,
  "downloadUrls": null,
} satisfies TranscriptSummary

console.log(example)

// Convert the instance to a JSON string
const exampleJSON: string = JSON.stringify(example)
console.log(exampleJSON)

// Parse the JSON string back to an object
const exampleParsed = JSON.parse(exampleJSON) as TranscriptSummary
console.log(exampleParsed)
```

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


