
# Playlist


## Properties

Name | Type
------------ | -------------
`revision` | string
`id` | [Int64](Int64.md)
`title` | string
`description` | string
`platform` | [Platform](Platform.md)
`platformId` | string
`dominantColor` | string
`publishedAt` | string
`sourceAvailable` | boolean
`sourceUnavailableAt` | string
`mediaCount` | [Int64](Int64.md)
`hoursCount` | [Int64](Int64.md)
`channelsCount` | [Int64](Int64.md)
`speakersCount` | [Int64](Int64.md)
`platformLabel` | string
`kind` | string
`kindLabel` | string
`category` | string
`categoryLabel` | string
`url` | string
`sourceUrl` | string
`thumbnailUrls` | { [key: string]: string; }
`speakers` | [Array&lt;Speaker&gt;](Speaker.md)
`channels` | [Array&lt;Channel&gt;](Channel.md)

## Example

```typescript
import type { Playlist } from '@ieasybooks/faqieh'

// TODO: Update the object below with actual values
const example = {
  "revision": null,
  "id": null,
  "title": null,
  "description": null,
  "platform": null,
  "platformId": null,
  "dominantColor": null,
  "publishedAt": null,
  "sourceAvailable": null,
  "sourceUnavailableAt": null,
  "mediaCount": null,
  "hoursCount": null,
  "channelsCount": null,
  "speakersCount": null,
  "platformLabel": null,
  "kind": null,
  "kindLabel": null,
  "category": null,
  "categoryLabel": null,
  "url": null,
  "sourceUrl": null,
  "thumbnailUrls": null,
  "speakers": null,
  "channels": null,
} satisfies Playlist

console.log(example)

// Convert the instance to a JSON string
const exampleJSON: string = JSON.stringify(example)
console.log(exampleJSON)

// Parse the JSON string back to an object
const exampleParsed = JSON.parse(exampleJSON) as Playlist
console.log(exampleParsed)
```

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


