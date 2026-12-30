# Created with Openapi Generator

<a id="cli"></a>
## Creating the library
Create a config.yaml file similar to what is below, then run the following powershell command to generate the library `java -jar "<path>/openapi-generator/modules/openapi-generator-cli/target/openapi-generator-cli.jar" generate -c config.yaml`

```yaml
generatorName: csharp
inputSpec: /home/runner/work/faqieh-sdks/faqieh-sdks/.cache/openapi.json
outputDir: out

# https://openapi-generator.tech/docs/generators/csharp
additionalProperties:
  packageGuid: '{94C38336-8FA8-4ECA-8C4E-8ADF27E52E79}'

# https://openapi-generator.tech/docs/integrations/#github-integration
# gitHost:
# gitUserId:
# gitRepoId:

# https://openapi-generator.tech/docs/globals
# globalProperties:

# https://openapi-generator.tech/docs/customization/#inline-schema-naming
# inlineSchemaOptions:

# https://openapi-generator.tech/docs/customization/#name-mapping
# modelNameMappings:
# nameMappings:

# https://openapi-generator.tech/docs/customization/#openapi-normalizer
# openapiNormalizer:

# templateDir: https://openapi-generator.tech/docs/templating/#modifying-templates

# releaseNote:
```

<a id="usage"></a>
## Using the library in your project

```cs
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.DependencyInjection;
using Faqieh.Api;
using Faqieh.Client;
using Faqieh.Model;
using Org.OpenAPITools.Extensions;

namespace YourProject
{
    public class Program
    {
        public static async Task Main(string[] args)
        {
            var host = CreateHostBuilder(args).Build();
            var api = host.Services.GetRequiredService<ICatalogApi>();
            IListCatalogChangesApiResponse apiResponse = await api.ListCatalogChangesAsync("todo");
            ListCatalogChanges200Response? model = apiResponse.Ok();
        }

        public static IHostBuilder CreateHostBuilder(string[] args) => Host.CreateDefaultBuilder(args)
          .ConfigureApi((context, options) =>
          {
              options.ConfigureJsonOptions((jsonOptions) =>
              {
                  // your custom converters if any
              });

              options.AddApiHttpClients(client =>
              {
                  // client configuration
              }, builder =>
              {
                  builder
                      .AddRetryPolicy(2)
                      .AddTimeoutPolicy(TimeSpan.FromSeconds(5))
                      .AddCircuitBreakerPolicy(10, TimeSpan.FromSeconds(30));
                      // add whatever middleware you prefer
                  }
              );
          });
    }
}
```
<a id="questions"></a>
## Questions

- What about HttpRequest failures and retries?
  Configure Polly in the IHttpClientBuilder
- How are tokens used?
  Tokens are provided by a TokenProvider class. The default is RateLimitProvider which will perform client side rate limiting.
  Other providers can be used with the UseProvider method.
- Does an HttpRequest throw an error when the server response is not Ok?
  It depends how you made the request. If the return type is ApiResponse<T> no error will be thrown, though the Content property will be null.
  StatusCode and ReasonPhrase will contain information about the error.
  If the return type is T, then it will throw. If the return type is TOrDefault, it will return null.
- How do I validate requests and process responses?
  Use the provided On and After partial methods in the api classes.

## Api Information
- appName: Faqieh Public API
- appVersion: 1.0.0
- appDescription: Public, read-only JSON API for browsing Faqieh&#39;s catalog of speakers, channels, playlists, media, and transcripts.  Resource responses are JSON wrapped in a &#x60;{ \&quot;data\&quot;: ... }&#x60; envelope. Collections additionally include a &#x60;pagination&#x60; object and RFC 5988 &#x60;Link&#x60; headers. Transcript downloads return files, errors use an &#x60;{ \&quot;error\&quot;: ... }&#x60; envelope, and a PDF that is still being prepared returns a JSON &#x60;status&#x60; object.  No authentication is required. Requests are rate limited per IP address: 300 per minute per controller (list/detail share an allowance). Media reads and playlist details with &#x60;embed&#x3D;download&amp;refresh&#x3D;1&#x60; use a separate 300 per minute per controller for background updates. The following operations have lower limits. - 60 searches per minute, shared across &#x60;/search&#x60;, catalog &#x60;q&#x60; searches,   transcript searches and the equivalent MCP tools. - 60 paginated transcript reads per minute, shared with MCP &#x60;get_transcript&#x60;. - 10 exports per minute, shared across &#x60;full&#x3D;true&#x60; and TXT/SRT/PDF downloads,   regardless of media ID, language or format. With &#x60;q&#x60;, transcript search   takes precedence over &#x60;full&#x3D;true&#x60; and uses the search/read allowances. Rate-limit responses include &#x60;Retry-After: 60&#x60;.  ## Conventions - **Pagination:** &#x60;?page&#x3D;&#x60; and &#x60;?per_page&#x3D;&#x60; (max 100). Search-mode   requests (any request with &#x60;q&#x60;) serve at most 100 pages: deeper   &#x60;page&#x60; values are clamped to 100, and &#x60;next_page&#x60; / &#x60;Link   rel&#x3D;\&quot;next\&quot;&#x60; stop at that boundary. Iterate with &#x60;next_page&#x60; or the   &#x60;Link&#x60; header rather than a self-incremented counter. - **Search:** &#x60;?q&#x3D;&#x60; (minimum 3 characters) on each collection, plus the   cross-type &#x60;/search&#x60; endpoint. - **Partial response:** &#x60;?fields&#x3D;a,b&#x60; returns only the listed attributes   (&#x60;id&#x60; is always included). - **Embedding:** &#x60;?embed&#x3D;speakers,channels&#x60; inlines related resources. - **Resource URLs:** &#x60;url&#x60; links to the localized Faqieh webpage for speakers,   channels, playlists, and media. Channels, playlists, and media also expose   &#x60;source_url&#x60; for the original source; it equals &#x60;url&#x60; when &#x60;platform&#x60; is   &#x60;faqieh&#x60;. Clients that used &#x60;url&#x60; for the source should use &#x60;source_url&#x60;.   Transcript summaries and details include the recording&#39;s webpage &#x60;url&#x60;;   transcript segments and transcript search hits include a timestamped &#x60;url&#x60;   pointing to the recording at the segment&#39;s start time. - **Localization:** &#x60;?locale&#x3D;ar|en&#x60; or the &#x60;Accept-Language&#x60; header   (default &#x60;ar&#x60;); affects labels and webpage URLs, not search relevance. 

## Build
This C# SDK is automatically generated by the [OpenAPI Generator](https://openapi-generator.tech) project.

- SDK version: 0.0.4
- Generator version: 7.25.0
- Build package: org.openapitools.codegen.languages.CSharpClientCodegen
