# Faqieh SDKs

Python, Ruby, TypeScript/JavaScript, Rust, C#, and Go clients generated from [Faqieh's public API](https://faqieh.com/api-docs/openapi.yml).

**Private staging: packages are not published yet.** See [launch setup](SETUP.md).

All six SDKs use the [MIT license](LICENSE).

| Language | Package after launch |
| --- | --- |
| Python | `pip install faqieh` |
| Ruby | `gem install faqieh` |
| TypeScript / JavaScript | `npm install @ieasybooks/faqieh` |
| Rust | `cargo add faqieh` |
| C# | `dotnet add package Faqieh` |
| Go | `go get github.com/ieasybooks/faqieh-sdks/sdks/go` |

## Develop

```sh
mise install
mise run generate
mise run test:automation
mise run test             # All six clients; builds installable packages
mise run test python      # One language
```

Generated code and API docs appear in `sdks/`. Edit the spec, generator configs, or generation adjustments; never edit generated files. Release tags include all generated sources.

The generated [`latest` branch](https://github.com/ieasybooks/faqieh-sdks/tree/latest/sdks) follows the latest completed release, providing stable links to each SDK's API reference. Do not edit this branch.

The tests exercise every public route, Arabic and array queries, dates, large IDs, pagination, HTTP errors, binary downloads, and pending PDFs.

Pagination is explicit: follow `pagination.next_page`. For downloads, inspect the response status before saving: `200` is a file; `202` means the PDF is preparing. Use Python/Ruby's `with_http_info`, TypeScript's `Raw`, Go's returned HTTP response, Rust's response, or C#'s typed response.

TypeScript uses `number | bigint` for integers and returns `bigint` above JavaScript's safe integer range. Pass large IDs as bigint literals, such as `9007199254740993n`.

## Releases

After launch, client changes publish one shared version: **0.0.1 → 0.0.2 → 0.0.3**. All six checks pass before publishing. Retries reuse the version; completed packages are skipped. Go uses `sdks/go/v0.0.x` tags.

Deployment notifications and a daily check sync the live spec. CI/docs-only changes do not bump SDK versions. Publishing stays disabled while this repository is private or `PUBLISH_PACKAGES` is not `true`.
