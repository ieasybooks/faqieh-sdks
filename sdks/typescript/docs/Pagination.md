
# Pagination

Page metadata. Collection and default transcript responses include the full set; transcript search responses include only `next_page`. In search mode `total_pages` is capped at 100 and `next_page` is null on the last served page, while `total_count` (and the `X-Total-Count` header) keep the full hit count — so `total_pages` can be smaller than `ceil(total_count / per_page)` on deep result sets.

## Properties

Name | Type
------------ | -------------
`currentPage` | [Int64](Int64.md)
`perPage` | [Int64](Int64.md)
`totalCount` | [Int64](Int64.md)
`totalPages` | [Int64](Int64.md)
`nextPage` | [Int64](Int64.md)
`prevPage` | [Int64](Int64.md)

## Example

```typescript
import type { Pagination } from '@ieasybooks/faqieh'

// TODO: Update the object below with actual values
const example = {
  "currentPage": null,
  "perPage": null,
  "totalCount": null,
  "totalPages": null,
  "nextPage": null,
  "prevPage": null,
} satisfies Pagination

console.log(example)

// Convert the instance to a JSON string
const exampleJSON: string = JSON.stringify(example)
console.log(exampleJSON)

// Parse the JSON string back to an object
const exampleParsed = JSON.parse(exampleJSON) as Pagination
console.log(exampleParsed)
```

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


