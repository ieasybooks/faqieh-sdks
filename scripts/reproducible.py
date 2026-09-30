"""Ensure identical generation inputs produce identical source files."""
import hashlib
from pathlib import Path
import subprocess
import sys


def snapshot():
    return {str(path): hashlib.sha256(path.read_bytes()).hexdigest()
            for path in Path("sdks").rglob("*") if path.is_file()}


before = snapshot()
subprocess.run([sys.executable, "scripts/generate.py"], check=True)
after = snapshot()
changes = [path for path in before.keys() | after.keys() if before.get(path) != after.get(path)]
assert not changes, f"Non-reproducible generator output: {changes}"
print(f"Generation is reproducible across {len(after)} files.")
