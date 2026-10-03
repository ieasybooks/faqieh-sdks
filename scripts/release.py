"""Select repeatable 0.0.x releases and tag the tested generated sources."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import urllib.error
import urllib.request

ROOT = Path(__file__).resolve().parents[1]


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT, text=True).strip()


def fingerprint():
    # Ignore README/CI/test-only changes. Client inputs determine releases.
    from generate import prepare_spec
    digest = hashlib.sha256(json.dumps(prepare_spec((ROOT / "spec/openapi.yml").read_text()), sort_keys=True).encode())
    paths = [ROOT / "scripts/generate.py", ROOT / "scripts/customize.py", ROOT / "PACKAGE_LICENSE"]
    paths += sorted((ROOT / "config").glob("*.json")) + sorted((ROOT / "overlays").rglob("*"))
    if (ROOT / "LICENSE").exists():
        paths.append(ROOT / "LICENSE")
    for path in paths:
        if path.is_file():
            digest.update(str(path.relative_to(ROOT)).encode())
            digest.update(path.read_bytes())
    return digest.hexdigest()


def select_version(tags, previous, current):
    versions = sorted([int(tag[5:]) for tag in tags if re.fullmatch(r"v0\.0\.\d+", tag)])
    if not versions:
        return "0.0.1"
    patch = versions[-1]
    return f"0.0.{patch if previous == current else patch + 1}"


def release_info(tag):
    request = urllib.request.Request(
        f"https://api.github.com/repos/ieasybooks/faqieh-sdks/releases/tags/{tag}",
        headers={"Authorization": "Bearer " + os.environ["GH_TOKEN"], "Accept": "application/vnd.github+json"},
    )
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            return json.load(response)
    except urllib.error.HTTPError as error:
        if error.code == 404:
            return None
        raise


def select():
    digest = fingerprint()
    tags = git("tag", "--list", "v0.0.*").splitlines()
    tags = sorted((tag for tag in tags if re.fullmatch(r"v0\.0\.\d+", tag)), key=lambda tag: int(tag[5:]))
    previous = json.loads(git("show", f"{tags[-1]}:.sdk-release.json")) if tags else {}
    release = release_info(tags[-1]) if tags else None
    if tags and previous.get("fingerprint") != digest:
        if release is None or release["draft"]:
            raise SystemExit(f"Finish or retry {tags[-1]} before releasing different SDK inputs")
    version = select_version(tags, previous.get("fingerprint"), digest)
    needed = True
    if f"v{version}" in tags:
        needed = release is None or release["draft"]
    (ROOT / "VERSION").write_text(version + "\n")
    (ROOT / ".sdk-release.json").write_text(json.dumps({"version": version, "fingerprint": digest, "source": git("rev-parse", "HEAD")}, indent=2) + "\n")
    outputs = {"version": version, "tag": f"v{version}", "source": git("rev-parse", "HEAD"), "needed": str(needed).lower()}
    if "GITHUB_OUTPUT" in os.environ:
        with open(os.environ["GITHUB_OUTPUT"], "a") as file:
            for key, value in outputs.items():
                file.write(f"{key}={value}\n")
    print(json.dumps(outputs))


def verify_sources():
    files = json.loads((ROOT / ".cache/generated-files.json").read_text())
    for path, expected in files.items():
        assert hashlib.sha256((ROOT / path).read_bytes()).hexdigest() == expected, f"Build modified generated source: {path}"
    print(f"Verified {len(files)} generated source files after package builds.")
    return files


def stage():
    version = (ROOT / "VERSION").read_text().strip()
    tag = f"v{version}"
    metadata = json.loads((ROOT / ".sdk-release.json").read_text())
    if tag in git("tag").splitlines():
        assert json.loads(git("show", f"{tag}:.sdk-release.json"))["fingerprint"] == metadata["fingerprint"]
    else:
        git("config", "user.name", "github-actions[bot]")
        git("config", "user.email", "41898282+github-actions[bot]@users.noreply.github.com")
        files = verify_sources()
        # Include generated sources only, never node_modules, obj/bin, or target.
        git("add", "--force", *files.keys(), "VERSION", ".sdk-release.json")
        git("commit", "-m", f"Release SDKs {tag}")
        git("tag", tag)
    # Both refs are pushed atomically. Go versions use the module-directory prefix.
    go_tag = f"sdks/go/{tag}"
    if go_tag not in git("tag").splitlines():
        git("tag", go_tag, tag)
    assert git("rev-parse", tag) == git("rev-parse", go_tag)
    git("push", "--atomic", "origin", f"refs/tags/{tag}", f"refs/tags/{go_tag}")
    exists = subprocess.run(["gh", "release", "view", tag], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL).returncode == 0
    if not exists:
        subprocess.run(["gh", "release", "create", tag, "--draft", "--verify-tag", "--title", f"Faqieh SDKs {tag}", "--generate-notes"], check=True)


def update_latest():
    tag = "v" + (ROOT / "VERSION").read_text().strip()
    info = release_info(tag)
    if info is None or info["draft"] or info["prerelease"]:
        raise SystemExit(f"Publish {tag} before updating the latest reference")
    # Release snapshots are separate children of main, so this generated branch
    # must be replaced. Immutable version tags remain untouched.
    git("push", "--force", "origin", f"refs/tags/{tag}:refs/heads/latest")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=["select", "verify", "stage", "latest"])
    args = parser.parse_args()
    {"select": select, "verify": verify_sources, "stage": stage, "latest": update_latest}[args.command]()
