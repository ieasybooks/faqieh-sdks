"""Fetch the deployed public specification; commit only actual changes."""
from pathlib import Path
import subprocess
import urllib.request

from generate import prepare_spec

ROOT = Path(__file__).resolve().parents[1]
request = urllib.request.Request("https://faqieh.com/api-docs/openapi.yml", headers={
    "User-Agent": "Faqieh-SDK-Generator/1.0 (+https://github.com/ieasybooks/faqieh-sdks)",
    "Accept": "application/yaml, text/yaml, text/plain",
})
with urllib.request.urlopen(request, timeout=30) as response:
    source = response.read().decode()
spec = ROOT / "spec/openapi.yml"
prepared = prepare_spec(source)
assert prepared["openapi"].startswith("3.") and prepared["paths"], "Invalid public API specification"
if prepare_spec(spec.read_text()) == prepared:
    print("The deployed API specification has not changed.")
else:
    spec.write_text(source)
    subprocess.run(["git", "config", "user.name", "github-actions[bot]"], check=True)
    subprocess.run(["git", "config", "user.email", "41898282+github-actions[bot]@users.noreply.github.com"], check=True)
    subprocess.run(["git", "add", "spec/openapi.yml"], check=True)
    subprocess.run(["git", "commit", "-m", "Update the deployed public API specification"], check=True)
    subprocess.run(["git", "push", "origin", "HEAD:main"], check=True)
