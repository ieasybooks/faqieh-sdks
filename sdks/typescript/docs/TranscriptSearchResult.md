
# TranscriptSearchResult

Segment hit returned by the global /search endpoint when types includes `transcripts`. Carries enough context (`medium_id`, `medium_title`, `medium_url`, `transcript_id`, `language`, `transcript_url`) for a client to navigate back to the medium or fetch the surrounding transcript. Use `url` for a timestamped Faqieh webpage link; `medium_url` and `transcript_url` are API endpoints.

## Properties

Name | Type
------------ | -------------
`id` | [Int64](Int64.md)
`url` | string
`content` | string
`highlightedContent` | string
`startTime` | number
`endTime` | number
`formattedTimestamp` | string
`transcriptId` | [Int64](Int64.md)
`language` | string
`mediumId` | [Int64](Int64.md)
`mediumTitle` | string
`mediumUrl` | string
`transcriptUrl` | string

## Example

```typescript
import type { TranscriptSearchResult } from '@ieasybooks/faqieh'

// TODO: Update the object below with actual values
const example = {
  "id": null,
  "url": null,
  "content": null,
  "highlightedContent": null,
  "startTime": null,
  "endTime": null,
  "formattedTimestamp": null,
  "transcriptId": null,
  "language": null,
  "mediumId": null,
  "mediumTitle": null,
  "mediumUrl": null,
  "transcriptUrl": null,
} satisfies TranscriptSearchResult

console.log(example)

// Convert the instance to a JSON string
const exampleJSON: string = JSON.stringify(example)
console.log(exampleJSON)

// Parse the JSON string back to an object
const exampleParsed = JSON.parse(exampleJSON) as TranscriptSearchResult
console.log(exampleParsed)
```

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


