"""Small, checked adaptations of upstream generator output."""
import json
from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parents[1]


def replace(path, old, new):
    text = path.read_text()
    if text.count(old) != 1:
        raise ValueError(f"Generator output changed: {path}: {old!r}")
    path.write_text(text.replace(old, new))


def customize(language, destination):
    license_id = (ROOT / "PACKAGE_LICENSE").read_text().strip()
    if language == "go":
        replace(destination / "go.mod", "module github.com/ieasybooks/faqieh-sdks", "module github.com/ieasybooks/faqieh-sdks/sdks/go")
        replace(destination / "README.md", 'import faqieh "github.com/ieasybooks/faqieh-sdks"', 'import faqieh "github.com/ieasybooks/faqieh-sdks/sdks/go"')
    elif language == "ruby":
        replace(destination / "lib/faqieh/api_client.rb", "request.options.params_encoder = config.params_encoder if config.params_encoder", "request.options.params_encoder = config.params_encoder || Faraday::FlatParamsEncoder")
    elif language == "python":
        replace(destination / "pyproject.toml", '{name = "OpenAPI Generator Community",email = "team@openapitools.org"}', '{name = "iEasyBooks"}')
        if license_id:
            replace(destination / "pyproject.toml", '[project]\n', f'[project]\nlicense = "{license_id}"\nlicense-files = ["LICENSE"]\n')
    elif language == "csharp":
        manifest = destination / "src/Faqieh/Faqieh.csproj"
        replace(manifest, "<Authors>OpenAPI</Authors>", "<Authors>iEasyBooks</Authors>")
        replace(manifest, "<Company>OpenAPI</Company>", "<Company>iEasyBooks</Company>")
        replace(manifest, "<Copyright>No Copyright</Copyright>", "<PackageProjectUrl>https://faqieh.com</PackageProjectUrl>")
        if license_id:
            replace(manifest, "</Project>", '  <ItemGroup>\n    <None Include="../../LICENSE" Pack="true" PackagePath="" />\n  </ItemGroup>\n\n</Project>')
        for wire, name in [("speaker_ids[]", "speakerIds"), ("channel_ids[]", "channelIds"), ("playlist_ids[]", "playlistIds")]:
            replace(destination / "src/Faqieh/Api/SearchApi.cs", f'parseQueryStringLocalVar["{wire}"] = ClientUtils.ParameterToString({name}.Value);', f'foreach (var item in {name}.Value) parseQueryStringLocalVar.Add("{wire}", ClientUtils.ParameterToString(item));')
        replace(destination / "src/Faqieh/Client/ClientUtils.cs", "return dateOnly.ToString(format);", 'return dateOnly.ToString("yyyy-MM-dd", System.Globalization.CultureInfo.InvariantCulture);')
    elif language == "rust":
        manifest = destination / "Cargo.toml"
        replace(manifest, 'license = "Unlicense"\n', '')
        replace(manifest, 'authors = ["OpenAPI Generator team and contributors"]', 'authors = ["iEasyBooks"]\nrepository = "https://github.com/ieasybooks/faqieh-sdks"')
        replace(manifest, 'edition = "2021"', 'edition = "2021"\ninclude = ["src/**/*.rs", "Cargo.toml", "README.md", "LICENSE"]' + (f'\nlicense = "{license_id}"' if license_id else ''))
    elif language == "typescript":
        manifest = destination / "package.json"
        package = json.loads(manifest.read_text())
        package.update(author="iEasyBooks", description="Client for the Faqieh public API", files=["dist", "README.md"], publishConfig={"access": "public"})
        package["dependencies"] = {"lossless-json": "4.3.1"}
        package["devDependencies"] = {"typescript": "5.9.3"}
        package["repository"]["directory"] = "sdks/typescript"
        manifest.write_text(json.dumps(package, indent=2) + "\n")
        for name in ["tsconfig.json", "tsconfig.esm.json"]:
            path = destination / name
            config = json.loads(path.read_text())
            config.setdefault("compilerOptions", {})["target"] = "ES2020"
            config["compilerOptions"]["moduleResolution"] = "node"
            path.write_text(json.dumps(config, indent=2) + "\n")
        runtime = destination / "src/runtime.ts"
        runtime.write_text('import { parse } from "lossless-json";\n' + runtime.read_text())
        replace(runtime, "return this.transformer(await this.raw.json());", "return this.transformer(parse(await this.raw.text(), undefined, value => {\n            const number = Number(value);\n            return /^-?\\d+$/.test(value) && !Number.isSafeInteger(number) ? BigInt(value) : number;\n        }));")
        shutil.copyfile(ROOT / "overlays/typescript/Int64.ts", destination / "src/models/Int64.ts")
