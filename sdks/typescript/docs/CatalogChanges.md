
# CatalogChanges


## Properties

Name | Type
------------ | -------------
`checkpoint` | [Int64](Int64.md)
`mode` | string
`nextCursor` | string
`changes` | [Array&lt;CatalogChangesChangesInner&gt;](CatalogChangesChangesInner.md)

## Example

```typescript
import type { CatalogChanges } from '@ieasybooks/faqieh'

// TODO: Update the object below with actual values
const example = {
  "checkpoint": null,
  "mode": null,
  "nextCursor": null,
  "changes": null,
} satisfies CatalogChanges

console.log(example)

// Convert the instance to a JSON string
const exampleJSON: string = JSON.stringify(example)
console.log(exampleJSON)

// Parse the JSON string back to an object
const exampleParsed = JSON.parse(exampleJSON) as CatalogChanges
console.log(exampleParsed)
```

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


