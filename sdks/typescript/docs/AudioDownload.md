
# AudioDownload

Hosted audio metadata for audio_url, null for missing, empty or untyped audio. Verify the MIME type and byte count even when checksum is null. Verify MD5 only when present. Resume only if size, MIME type and checksum (including null) are unchanged and the server confirms the same strong ETag and requested byte range. Otherwise start a fresh transfer.

## Properties

Name | Type
------------ | -------------
`bytes` | [Int64](Int64.md)
`checksum` | string
`contentType` | string

## Example

```typescript
import type { AudioDownload } from '@ieasybooks/faqieh'

// TODO: Update the object below with actual values
const example = {
  "bytes": null,
  "checksum": null,
  "contentType": null,
} satisfies AudioDownload

console.log(example)

// Convert the instance to a JSON string
const exampleJSON: string = JSON.stringify(example)
console.log(exampleJSON)

// Parse the JSON string back to an object
const exampleParsed = JSON.parse(exampleJSON) as AudioDownload
console.log(exampleParsed)
```

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


