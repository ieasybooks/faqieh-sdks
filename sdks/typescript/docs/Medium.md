
# Medium


## Properties

Name | Type
------------ | -------------
`revision` | string
`playlistPosition` | [Int64](Int64.md)
`download` | [AudioDownload](AudioDownload.md)
`id` | [Int64](Int64.md)
`title` | string
`description` | string
`platform` | [Platform](Platform.md)
`platformId` | string
`audioUrl` | string
`audioVersion` | string
`duration` | [Int64](Int64.md)
`publishedAt` | string
`sourceAvailable` | boolean
`sourceUnavailableAt` | string
`speakersCount` | [Int64](Int64.md)
`channelsCount` | [Int64](Int64.md)
`playlistsCount` | [Int64](Int64.md)
`platformLabel` | string
`url` | string
`sourceUrl` | string
`durationLabel` | string
`hasAudio` | boolean
`hasTranscript` | boolean
`thumbnailUrls` | { [key: string]: string; }
`transcripts` | [Array&lt;TranscriptSummary&gt;](TranscriptSummary.md)
`speakers` | [Array&lt;Speaker&gt;](Speaker.md)
`channels` | [Array&lt;Channel&gt;](Channel.md)
`playlists` | [Array&lt;Playlist&gt;](Playlist.md)

## Example

```typescript
import type { Medium } from '@ieasybooks/faqieh'

// TODO: Update the object below with actual values
const example = {
  "revision": null,
  "playlistPosition": null,
  "download": null,
  "id": null,
  "title": null,
  "description": null,
  "platform": null,
  "platformId": null,
  "audioUrl": null,
  "audioVersion": null,
  "duration": null,
  "publishedAt": null,
  "sourceAvailable": null,
  "sourceUnavailableAt": null,
  "speakersCount": null,
  "channelsCount": null,
  "playlistsCount": null,
  "platformLabel": null,
  "url": null,
  "sourceUrl": null,
  "durationLabel": null,
  "hasAudio": null,
  "hasTranscript": null,
  "thumbnailUrls": null,
  "transcripts": null,
  "speakers": null,
  "channels": null,
  "playlists": null,
} satisfies Medium

console.log(example)

// Convert the instance to a JSON string
const exampleJSON: string = JSON.stringify(example)
console.log(exampleJSON)

// Parse the JSON string back to an object
const exampleParsed = JSON.parse(exampleJSON) as Medium
console.log(exampleParsed)
```

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


