
# SearchSectionFacets

Present only with `?facets=true`, and only on the filterable sections (`media`, `playlists`, `transcripts`). `playlists` appears only on `media` and `transcripts`.

## Properties

Name | Type
------------ | -------------
`speakers` | [Array&lt;FacetOption&gt;](FacetOption.md)
`playlists` | [Array&lt;FacetOption&gt;](FacetOption.md)
`channels` | [Array&lt;FacetOption&gt;](FacetOption.md)
`kinds` | [Array&lt;EnumFacetOption&gt;](EnumFacetOption.md)
`categories` | [Array&lt;EnumFacetOption&gt;](EnumFacetOption.md)

## Example

```typescript
import type { SearchSectionFacets } from '@ieasybooks/faqieh'

// TODO: Update the object below with actual values
const example = {
  "speakers": null,
  "playlists": null,
  "channels": null,
  "kinds": null,
  "categories": null,
} satisfies SearchSectionFacets

console.log(example)

// Convert the instance to a JSON string
const exampleJSON: string = JSON.stringify(example)
console.log(exampleJSON)

// Parse the JSON string back to an object
const exampleParsed = JSON.parse(exampleJSON) as SearchSectionFacets
console.log(exampleParsed)
```

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


