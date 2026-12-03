
# TranscriptSegment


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

## Example

```typescript
import type { TranscriptSegment } from '@ieasybooks/faqieh'

// TODO: Update the object below with actual values
const example = {
  "id": null,
  "url": null,
  "content": null,
  "highlightedContent": null,
  "startTime": null,
  "endTime": null,
  "formattedTimestamp": null,
} satisfies TranscriptSegment

console.log(example)

// Convert the instance to a JSON string
const exampleJSON: string = JSON.stringify(example)
console.log(exampleJSON)

// Parse the JSON string back to an object
const exampleParsed = JSON.parse(exampleJSON) as TranscriptSegment
console.log(exampleParsed)
```

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


