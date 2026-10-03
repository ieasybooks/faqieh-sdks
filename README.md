# Faqieh SDKs

Clients generated from [Faqieh's public API](https://faqieh.com/api-docs/openapi.yml).

| Language | Install | API reference |
| --- | --- | --- |
| Python | `pip install faqieh` | [Docs](https://github.com/ieasybooks/faqieh-sdks/tree/latest/sdks/python/docs) |
| Ruby | `gem install faqieh` | [Docs](https://github.com/ieasybooks/faqieh-sdks/tree/latest/sdks/ruby/docs) |
| TypeScript / JavaScript | `npm install @ieasybooks/faqieh` | [Docs](https://github.com/ieasybooks/faqieh-sdks/tree/latest/sdks/typescript/docs) |
| Rust | `cargo add faqieh` | [Docs](https://github.com/ieasybooks/faqieh-sdks/tree/latest/sdks/rust/docs) |
| C# | `dotnet add package Faqieh` | [Docs](https://github.com/ieasybooks/faqieh-sdks/tree/latest/sdks/csharp/docs) |
| Go | `go get github.com/ieasybooks/faqieh-sdks/sdks/go` | [Docs](https://github.com/ieasybooks/faqieh-sdks/tree/latest/sdks/go/docs) |

[Release notes](https://github.com/ieasybooks/faqieh-sdks/releases/latest) · [MIT license](LICENSE)

- **Pagination:** follow `pagination.next_page` to fetch additional pages.
- **Transcript downloads:** check the response status before saving. `200` contains the file; `202` means the PDF is being prepared.
- **TypeScript integers:** fields use `number | bigint`. Use `bigint` for IDs above JavaScript's safe integer range, for example `9007199254740993n`.
