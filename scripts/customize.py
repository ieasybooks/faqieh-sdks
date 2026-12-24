"""Small, checked adaptations of upstream generator output."""
from collections import Counter
import json
from pathlib import Path
import re
import shutil

ROOT = Path(__file__).resolve().parents[1]


def replace(path, old, new):
    text = path.read_text()
    if text.count(old) != 1:
        raise ValueError(f"Generator output changed: {path}: {old!r}")
    path.write_text(text.replace(old, new))


# Generators default to the spec's long introduction or a placeholder, and
# crates.io rejects descriptions over 1,000 characters.
DESCRIPTION = "Client for the Faqieh public API"


def customize(language, destination, array_params=()):
    license_id = (ROOT / "PACKAGE_LICENSE").read_text().strip()
    if language == "go":
        replace(destination / "go.mod", "module github.com/ieasybooks/faqieh-sdks", "module github.com/ieasybooks/faqieh-sdks/sdks/go")
        replace(destination / "README.md", 'import faqieh "github.com/ieasybooks/faqieh-sdks"', 'import faqieh "github.com/ieasybooks/faqieh-sdks/sdks/go"')
        patched_docs = 0
        for model_file in sorted(destination.glob("model_*.go")):
            consts = re.findall(r'^\t([A-Z0-9_]+)\s+([A-Za-z0-9_]+)\s*=\s*"([^"]+)"$', model_file.read_text(), flags=re.M)
            if not consts:
                continue
            type_names = {type_name for _, type_name, _ in consts}
            if len(type_names) != 1:
                raise ValueError(f"Unexpected Go enum definitions in {model_file}: {type_names}")
            doc_path = destination / "docs" / f"{next(iter(type_names))}.md"
            text = doc_path.read_text()
            for const_name, _, wire_value in consts:
                pattern = rf'^\* `([A-Z0-9_]+)` \(value: `"{re.escape(wire_value)}"`\)$'
                text, count = re.subn(pattern, f'* `{const_name}` (value: `"{wire_value}"`)', text, flags=re.M)
                if count != 1:
                    raise ValueError(f"Generator output changed: {doc_path}: {wire_value!r}")
            doc_path.write_text(text)
            patched_docs += 1
        if patched_docs == 0:
            raise ValueError("Generator output changed: no Go enum docs found")
    elif language == "ruby":
        replace(destination / "lib/faqieh/api_client.rb", "request.options.params_encoder = config.params_encoder if config.params_encoder", "request.options.params_encoder = config.params_encoder || Faraday::FlatParamsEncoder")
    elif language == "python":
        replace(destination / "pyproject.toml", '{name = "OpenAPI Generator Community",email = "team@openapitools.org"}', '{name = "iEasyBooks"}')
        replace(destination / "pyproject.toml", 'description = "Faqieh Public API"', f'description = "{DESCRIPTION}"')
        if license_id:
            replace(destination / "pyproject.toml", '[project]\n', f'[project]\nlicense = "{license_id}"\nlicense-files = ["LICENSE"]\n')
    elif language == "csharp":
        manifest = destination / "src/Faqieh/Faqieh.csproj"
        replace(manifest, "<Authors>OpenAPI</Authors>", "<Authors>iEasyBooks</Authors>")
        replace(manifest, "<Company>OpenAPI</Company>", "<Company>iEasyBooks</Company>")
        replace(manifest, "<Copyright>No Copyright</Copyright>", "<PackageProjectUrl>https://faqieh.com</PackageProjectUrl>")
        replace(manifest, "<Description>A library generated from a OpenAPI doc</Description>", f"<Description>{DESCRIPTION}</Description>")
        if license_id:
            replace(manifest, "</Project>", '  <ItemGroup>\n    <None Include="../../LICENSE" Pack="true" PackagePath="" />\n  </ItemGroup>\n\n</Project>')
        patched_wires = []
        pattern = re.compile(r'parseQueryStringLocalVar\["([^"]+\[\])"\] = ClientUtils\.ParameterToString\(([^)]+)\);')
        for api_file in sorted((destination / "src/Faqieh/Api").glob("*Api.cs")):
            source = api_file.read_text()
            def _repeat(match):
                wire, expr = match.group(1), match.group(2)
                patched_wires.append(wire)
                return f'foreach (var item in {expr}) parseQueryStringLocalVar.Add("{wire}", ClientUtils.ParameterToString(item));'
            updated, count = pattern.subn(_repeat, source)
            if count:
                api_file.write_text(updated)
        if Counter(patched_wires) != Counter(array_params):
            raise ValueError(f"Generator output changed: C# array query params {Counter(patched_wires)} != {Counter(array_params)}")
        replace(destination / "src/Faqieh/Client/ClientUtils.cs", "return dateOnly.ToString(format);", 'return dateOnly.ToString("yyyy-MM-dd", System.Globalization.CultureInfo.InvariantCulture);')
    elif language == "rust":
        manifest = destination / "Cargo.toml"
        replace(manifest, 'license = "Unlicense"\n', '')
        text, count = re.subn(r'^description = ".*"$', f'description = "{DESCRIPTION}"', manifest.read_text(), flags=re.M)
        if count != 1:
            raise ValueError(f"Generator output changed: {manifest}: description")
        manifest.write_text(text)
        replace(manifest, 'authors = ["OpenAPI Generator team and contributors"]', 'authors = ["iEasyBooks"]\nrepository = "https://github.com/ieasybooks/faqieh-sdks"')
        replace(manifest, 'edition = "2021"', 'edition = "2021"\ninclude = ["src/**/*.rs", "Cargo.toml", "README.md", "LICENSE"]' + (f'\nlicense = "{license_id}"' if license_id else ''))
        total_params = 0
        for api_file in sorted((destination / "src/apis").glob("*_api.rs")):
            source = api_file.read_text()
            expected = len(re.findall(r"^pub struct \w+Params\b", source, flags=re.M))
            if not expected:
                continue
            updated, count = re.subn(
                r"#\[derive\(Clone, Debug\)\]\n(pub struct \w+Params\b)",
                r"#[derive(Clone, Debug, Default)]\n\1",
                source,
                flags=re.M,
            )
            if count != expected:
                raise ValueError(f"Generator output changed: {api_file}: expected {expected} *Params derives, patched {count}")
            api_file.write_text(updated)
            total_params += count
        if total_params == 0:
            raise ValueError("Generator output changed: no Rust *Params structs found")
    elif language == "typescript":
        manifest = destination / "package.json"
        package = json.loads(manifest.read_text())
        package.update(author="iEasyBooks", description=DESCRIPTION, files=["dist", "README.md"], publishConfig={"access": "public"})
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
