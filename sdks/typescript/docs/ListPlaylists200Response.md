
# ListPlaylists200Response


## Properties

Name | Type
------------ | -------------
`data` | [Array&lt;Playlist&gt;](Playlist.md)
`pagination` | [Pagination](Pagination.md)

## Example

```typescript
import type { ListPlaylists200Response } from '@ieasybooks/faqieh'

// TODO: Update the object below with actual values
const example = {
  "data": null,
  "pagination": null,
} satisfies ListPlaylists200Response

console.log(example)

// Convert the instance to a JSON string
const exampleJSON: string = JSON.stringify(example)
console.log(exampleJSON)

// Parse the JSON string back to an object
const exampleParsed = JSON.parse(exampleJSON) as ListPlaylists200Response
console.log(exampleParsed)
```

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


