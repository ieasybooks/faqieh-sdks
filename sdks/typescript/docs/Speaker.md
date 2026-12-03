
# Speaker


## Properties

Name | Type
------------ | -------------
`id` | [Int64](Int64.md)
`name` | string
`bio` | string
`url` | string
`countries` | [Array&lt;SpeakerCountriesInner&gt;](SpeakerCountriesInner.md)
`channelsCount` | [Int64](Int64.md)
`mediaCount` | [Int64](Int64.md)
`playlistsCount` | [Int64](Int64.md)
`hoursCount` | [Int64](Int64.md)
`socialLinks` | { [key: string]: string; }
`imageUrls` | { [key: string]: string; }
`channels` | [Array&lt;Channel&gt;](Channel.md)

## Example

```typescript
import type { Speaker } from '@ieasybooks/faqieh'

// TODO: Update the object below with actual values
const example = {
  "id": null,
  "name": null,
  "bio": null,
  "url": null,
  "countries": null,
  "channelsCount": null,
  "mediaCount": null,
  "playlistsCount": null,
  "hoursCount": null,
  "socialLinks": null,
  "imageUrls": null,
  "channels": null,
} satisfies Speaker

console.log(example)

// Convert the instance to a JSON string
const exampleJSON: string = JSON.stringify(example)
console.log(exampleJSON)

// Parse the JSON string back to an object
const exampleParsed = JSON.parse(exampleJSON) as Speaker
console.log(exampleParsed)
```

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


