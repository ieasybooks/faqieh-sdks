# /// script
# requires-python = ">=3.12"
# dependencies = ["PyYAML==6.0.3"]
# ///
"""Generate all SDKs from the checked-in public spec. Never edit SDK files."""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import urllib.request

import yaml
from customize import customize

ROOT = Path(__file__).resolve().parents[1]
GENERATOR = "7.25.0"
SHA256 = "2c5b8f0cd4d992c61684be9393f9f7a74f631067ac793414f919f51330700359"
LANGUAGES = ("python", "ruby", "typescript", "rust", "csharp", "go")


def prepare_spec(source):
    spec = yaml.safe_load(source)
    spec["servers"] = [{"url": "https://faqieh.com/api/v1"}]

    def normalize(value):
        if isinstance(value, dict):
            # Rails uses 64-bit IDs; unspecified integers become int32 in some SDKs.
            if value.get("type") == "integer":
                value.setdefault("format", "int64")
            # Go emits DisallowUnknownFields() for additionalProperties: false,
            # breaking older clients whenever the API adds a field or facet.
            if value.get("additionalProperties") is False:
                value.pop("additionalProperties")
            for child in value.values():
                normalize(child)
        elif isinstance(value, list):
            for child in value:
                normalize(child)

    normalize(spec)
    # Keep Playlist response classifications as nullable strings so new taxonomy
    # values never fail strict enum decoding; request params keep strict enums.
    playlist_properties = spec["components"]["schemas"]["Playlist"]["properties"]
    for field in ("kind", "category"):
        assert field in playlist_properties, f"Missing Playlist.{field} property"
        playlist_properties[field].pop("enum", None)
    # TXT/SRT and PDF are file downloads; none should be JSON/string-decoded.
    for path in spec["paths"].values():
        for operation in path.values():
            if isinstance(operation, dict) and operation.get("operationId") == "downloadTranscript":
                for media in operation["responses"]["200"]["content"].values():
                    media["schema"] = {"type": "string", "format": "binary"}
    return spec


def array_query_params(spec):
    params = []
    components = spec.get("components", {}).get("parameters", {})
    for path_item in spec.get("paths", {}).values():
        if not isinstance(path_item, dict):
            continue
        shared = path_item.get("parameters", [])
        for method, operation in path_item.items():
            if method.startswith("x-") or not isinstance(operation, dict):
                continue
            for raw in [*shared, *operation.get("parameters", [])]:
                param = raw
                if isinstance(param, dict) and "$ref" in param:
                    param = components[param["$ref"].rsplit("/", 1)[-1]]
                if isinstance(param, dict) and param.get("in") == "query" and param.get("name", "").endswith("[]"):
                    params.append(param["name"])
    return params


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("languages", nargs="*", choices=LANGUAGES)
    args = parser.parse_args()
    cache = ROOT / ".cache"
    cache.mkdir(exist_ok=True)
    jar = cache / f"openapi-generator-cli-{GENERATOR}.jar"
    if not jar.exists():
        urllib.request.urlretrieve(
            f"https://github.com/OpenAPITools/openapi-generator/releases/download/v{GENERATOR}/{jar.name}", jar
        )
    if hashlib.sha256(jar.read_bytes()).hexdigest() != SHA256:
        raise SystemExit("OpenAPI Generator checksum mismatch")
    prepared = prepare_spec((ROOT / "spec/openapi.yml").read_text())
    array_params = array_query_params(prepared)
    spec = cache / "openapi.json"
    spec.write_text(json.dumps(prepared, indent=2) + "\n")
    version = (ROOT / "VERSION").read_text().strip()
    license_id = (ROOT / "PACKAGE_LICENSE").read_text().strip()
    for language in args.languages or LANGUAGES:
        config = json.loads((ROOT / f"config/{language}.json").read_text())
        config["additionalProperties"].update(
            packageVersion=version, gemVersion=version, npmVersion=version
        )
        if language == "rust":
            mappings = config.setdefault("parameterNameMappings", {})
            for name in sorted(set(array_params)):
                mappings.setdefault(name, name[:-2])
        if license_id:
            config["additionalProperties"].update(licenseName=license_id, gemLicense=license_id, licenseId=license_id)
        config_path = cache / f"{language}.json"
        config_path.write_text(json.dumps(config))
        destination = ROOT / "sdks" / language
        if destination.exists():
            shutil.rmtree(destination)
        subprocess.run([
            "java", "-jar", str(jar), "generate", "-i", str(spec),
            "-c", str(config_path), "-o", str(destination),
            "--global-property", "apiTests=false,modelTests=false",
        ], check=True, stdout=subprocess.DEVNULL)
        print(f"Generated {language} {version}", flush=True)
        # Generator scaffolding must not install unrelated workflows or push scripts.
        for path in [destination / ".github", destination / ".travis.yml",
                     destination / "git_push.sh", destination / ".openapi-generator",
                     destination / ".openapi-generator-ignore"]:
            if path.is_dir():
                shutil.rmtree(path)
            else:
                path.unlink(missing_ok=True)
        customize(language, destination, array_params=array_params)
        if (ROOT / "LICENSE").exists():
            shutil.copyfile(ROOT / "LICENSE", destination / "LICENSE")
    if not args.languages:
        files = {str(path.relative_to(ROOT)): hashlib.sha256(path.read_bytes()).hexdigest()
                 for path in (ROOT / "sdks").rglob("*") if path.is_file()}
        (cache / "generated-files.json").write_text(json.dumps(files, sort_keys=True))


if __name__ == "__main__":
    main()
