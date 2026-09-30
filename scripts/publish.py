"""Publish the tested archives. Existing versions are left untouched on retries."""
import json
import os
from pathlib import Path
import subprocess
import sys
import urllib.error
import urllib.request


def exists(url):
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Faqieh SDK releases"}), timeout=30):
            return True
    except urllib.error.HTTPError as error:
        if error.code == 404:
            return False
        raise


def publish(language, version, dist):
    if language == "ruby":
        if exists(f"https://rubygems.org/api/v2/rubygems/faqieh/versions/{version}.json"):
            return
        # RubyGems accepts the standard GEM_HOST_API_KEY environment variable.
        subprocess.run(["gem", "push", str(next(dist.glob("*.gem")))], check=True)
    elif language == "typescript":
        if exists(f"https://registry.npmjs.org/@ieasybooks%2ffaqieh/{version}"):
            return
        Path.home().joinpath(".npmrc").write_text("//registry.npmjs.org/:_authToken=${NODE_AUTH_TOKEN}\n")
        subprocess.run(["npm", "publish", str(next(dist.glob("*.tgz"))), "--access", "public"], check=True)
    elif language == "rust":
        if exists(f"https://crates.io/api/v1/crates/faqieh/{version}"):
            return
        # Publish from the exact verified .crate, not regenerated source.
        import tarfile
        import tempfile
        with tempfile.TemporaryDirectory() as directory:
            with tarfile.open(next(dist.glob("*.crate"))) as archive:
                archive.extractall(directory, filter="data")
            subprocess.run(["cargo", "publish", "--no-verify", "--allow-dirty", "--manifest-path", str(Path(directory) / f"faqieh-{version}/Cargo.toml")], check=True)
    elif language == "csharp":
        subprocess.run(["dotnet", "nuget", "push", str(next(dist.glob("*.nupkg"))), "--api-key", os.environ["NUGET_API_KEY"], "--source", "https://api.nuget.org/v3/index.json", "--skip-duplicate"], check=True)
    else:
        raise ValueError(language)


if __name__ == "__main__":
    publish(sys.argv[1], sys.argv[2], Path("dist") / sys.argv[1])
