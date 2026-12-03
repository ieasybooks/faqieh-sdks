
# ErrorError


## Properties

Name | Type
------------ | -------------
`status` | [Int64](Int64.md)
`code` | string
`message` | string
`documentationUrl` | string

## Example

```typescript
import type { ErrorError } from '@ieasybooks/faqieh'

// TODO: Update the object below with actual values
const example = {
  "status": null,
  "code": null,
  "message": null,
  "documentationUrl": null,
} satisfies ErrorError

console.log(example)

// Convert the instance to a JSON string
const exampleJSON: string = JSON.stringify(example)
console.log(exampleJSON)

// Parse the JSON string back to an object
const exampleParsed = JSON.parse(exampleJSON) as ErrorError
console.log(exampleParsed)
```

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


