
# SearchSection


## Properties

Name | Type
------------ | -------------
`results` | Array&lt;object&gt;
`nextPage` | [Int64](Int64.md)
`facets` | [SearchSectionFacets](SearchSectionFacets.md)

## Example

```typescript
import type { SearchSection } from '@ieasybooks/faqieh'

// TODO: Update the object below with actual values
const example = {
  "results": null,
  "nextPage": null,
  "facets": null,
} satisfies SearchSection

console.log(example)

// Convert the instance to a JSON string
const exampleJSON: string = JSON.stringify(example)
console.log(exampleJSON)

// Parse the JSON string back to an object
const exampleParsed = JSON.parse(exampleJSON) as SearchSection
console.log(exampleParsed)
```

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


