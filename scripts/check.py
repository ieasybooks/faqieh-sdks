"""Build installable packages and exercise them against the shared HTTP fixture."""
import os
from pathlib import Path
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tests"))
from fixture import Fixture


def run(*command, cwd=ROOT, env=None):
    print("+ " + " ".join(map(str, command)), flush=True)
    subprocess.run(list(map(str, command)), cwd=cwd, env=env, check=True)


def check(language):
    sdk = ROOT / "sdks" / language
    dist = ROOT / "dist" / language
    if dist.exists():
        shutil.rmtree(dist)
    dist.mkdir(parents=True, exist_ok=True)
    with Fixture() as fixture:
        env = dict(os.environ, FAQIEH_TEST_URL=fixture.url)
        if language == "python":
            venv = ROOT / ".cache/python"
            run("uv", "venv", "--clear", "--python", sys.executable, venv)
            python = venv / "bin/python"
            run("uv", "pip", "install", "--python", python, "build", "twine")
            run(python, "-m", "build", "--outdir", dist, sdk)
            run(python, "-m", "twine", "check", *dist.glob("*"))
            run("uv", "pip", "install", "--python", python, *dist.glob("*.whl"))
            run(python, ROOT / "tests/python.py", env=env)
        elif language == "ruby":
            gem = dist / "faqieh.gem"
            run("gem", "build", "faqieh.gemspec", "--output", gem, cwd=sdk)
            env.update(GEM_HOME=str(ROOT / ".cache/gems"), GEM_PATH=str(ROOT / ".cache/gems"))
            run("gem", "install", "--no-document", gem, env=env)
            run("ruby", ROOT / "tests/ruby.rb", env=env)
        elif language == "typescript":
            env = {key: value for key, value in env.items() if not key.lower().startswith("npm_config_")}
            run("npm", "install", "--ignore-scripts", "--no-audit", "--no-fund", cwd=sdk, env=env)
            run("npm", "run", "build", cwd=sdk, env=env)
            run("npm", "pack", "--ignore-scripts", "--pack-destination", dist, cwd=sdk, env=env)
            consumer = ROOT / ".cache/typescript-consumer"
            consumer.mkdir(exist_ok=True)
            (consumer / "package.json").write_text('{"private":true}')
            run("npm", "install", "--ignore-scripts", "--no-audit", "--no-fund", *dist.glob("*.tgz"), cwd=consumer, env=env)
            shutil.copyfile(ROOT / "tests/typescript.mjs", consumer / "test.mjs")
            run("node", "test.mjs", cwd=consumer, env=env)
        elif language == "rust":
            env["CARGO_TARGET_DIR"] = str(ROOT / ".cache/cargo-target")
            run("cargo", "test", "--manifest-path", ROOT / "tests/rust/Cargo.toml", env=env)
            run("cargo", "package", "--allow-dirty", cwd=sdk, env=env)
            version = (ROOT / "VERSION").read_text().strip()
            package = Path(env["CARGO_TARGET_DIR"]) / "package" / f"faqieh-{version}.crate"
            shutil.copyfile(package, dist / package.name)
        elif language == "csharp":
            run("dotnet", "run", "--project", ROOT / "tests/csharp/Contract.csproj", env=env)
            run("dotnet", "pack", sdk / "src/Faqieh/Faqieh.csproj", "-c", "Release", "-o", dist)
        elif language == "go":
            run("go", "test", "-race", "./...", cwd=ROOT / "tests/go", env=env)
            run("go", "vet", "./...", cwd=sdk)
        else:
            raise SystemExit("Unknown language: " + language)
        fixture.verify()
        print(f"{language}: package and all contract cases passed", flush=True)


if __name__ == "__main__":
    for language in sys.argv[1:] or ["python", "ruby", "typescript", "rust", "csharp", "go"]:
        check(language)
