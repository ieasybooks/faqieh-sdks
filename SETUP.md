# Launch setup

All six SDKs use the [MIT license](LICENSE). Generation and package tests work now; public publishing is disabled.

Package names checked during setup: `faqieh` on PyPI, RubyGems, and crates.io; `Faqieh` on NuGet; `@ieasybooks/faqieh` on npm. They are not reserved until the first publish.

## 1. Connect the registries

Use the existing GitHub environment **release** in [this repository's settings](https://github.com/ieasybooks/faqieh-sdks/settings/environments).

| Registry | One-time setup |
| --- | --- |
| [PyPI](https://pypi.org/manage/account/publishing/) | Add a **pending trusted publisher**: project `faqieh`, owner `ieasybooks`, repository `faqieh-sdks`, workflow `release.yml`, environment `release`. No PyPI token secret. |
| [RubyGems](https://rubygems.org/profile/api_keys) | Create a push API key and add it as environment secret `RUBYGEMS_AUTH_TOKEN`. |
| [npm](https://www.npmjs.com/settings/ieasybooks/packages) | Ensure you can publish under the `ieasybooks` organization. Add a publishing token with permission to bypass 2FA for CI as environment secret `NPM_TOKEN`. |
| [crates.io](https://crates.io/settings/tokens) | Create a token permitted to publish the `faqieh` crate, including its first version. Add environment secret `CARGO_REGISTRY_TOKEN`. |
| [NuGet](https://learn.microsoft.com/en-us/nuget/nuget-org/trusted-publishing) | Create a trusted publishing policy: repository owner `ieasybooks`, repository `faqieh-sdks`, workflow `release.yml`, environment `release`. Allow first publication and new versions of `Faqieh`. Add your NuGet username (not email) as secret `NUGET_USER`. No stored API key. |
| Go | No registry account or token. Git tags publish the module once this repository is public. |

Use accounts owned by you/iEasyBooks. Limit tokens to these packages where the registry allows it, and renew expiring tokens. The Python workflow follows Tahweel's trusted-publishing setup; Ruby follows Phlex Icons' token setup.

NuGet policies for private repositories may need reactivation after seven days without publishing. Check the policy is active when launching.

## 2. Connect app deployments

The app's `Kamal Run` workflow includes the SDK dispatch step from [PR #390](https://github.com/ieasybooks/faqieh-web-app/pull/390).

Create a fine-grained GitHub token scoped only to `ieasybooks/faqieh-sdks`, with **Contents: read and write** (required by GitHub's repository-dispatch API). Store it as `SDKS_DISPATCH_TOKEN` in the app repository's **faqieh** environment.

Successful `deploy` and `redeploy` runs then notify this repository. A missing token or dispatch failure does not fail deployment. Local deployments and rollbacks are picked up by the daily spec check; **Run workflow** in this repository checks immediately.

## 3. Launch when ready

1. Make **only this SDK repository** public; the app can remain private.
2. Complete the registry setup above.
3. Set the repository Actions variable `PUBLISH_PACKAGES` to `true`.
4. Run **SDK checks and releases** from the Actions tab on `main`.

The first public version is `0.0.1`. No tags or registry releases are made during private staging. Checks build packages on the runner without depending on Actions artifact storage.

## Retrying a partial release

Fix the registry credentials/configuration, then rerun the failed workflow or run it again with unchanged client inputs. It reuses the same version and skips packages already published. A new client version is blocked while the previous GitHub release is still a draft.

The GitHub release becomes public after all registries succeed. Registry uploads are independent: some packages and the Go tag may already be available if another registry fails.
