
# Channel


## Properties

Name | Type
------------ | -------------
`id` | [Int64](Int64.md)
`name` | string
`description` | string
`platform` | [Platform](Platform.md)
`platformId` | string
`sourceAvailable` | boolean
`sourceUnavailableAt` | string
`mediaCount` | [Int64](Int64.md)
`hoursCount` | [Int64](Int64.md)
`playlistsCount` | [Int64](Int64.md)
`speakersCount` | [Int64](Int64.md)
`platformLabel` | string
`url` | string
`sourceUrl` | string
`profileUrls` | { [key: string]: string; }
`coverUrl` | string
`speakers` | [Array&lt;Speaker&gt;](Speaker.md)

## Example

```typescript
import type { Channel } from '@ieasybooks/faqieh'

// TODO: Update the object below with actual values
const example = {
  "id": null,
  "name": null,
  "description": null,
  "platform": null,
  "platformId": null,
  "sourceAvailable": null,
  "sourceUnavailableAt": null,
  "mediaCount": null,
  "hoursCount": null,
  "playlistsCount": null,
  "speakersCount": null,
  "platformLabel": null,
  "url": null,
  "sourceUrl": null,
  "profileUrls": null,
  "coverUrl": null,
  "speakers": null,
} satisfies Channel

console.log(example)

// Convert the instance to a JSON string
const exampleJSON: string = JSON.stringify(example)
console.log(exampleJSON)

// Parse the JSON string back to an object
const exampleParsed = JSON.parse(exampleJSON) as Channel
console.log(exampleParsed)
```

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


