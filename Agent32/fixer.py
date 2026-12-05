from pathlib import Path
import difflib
import shutil
import subprocess
import sys

PATCHES = [
    {
        "name": "safe_greet_none",
        "old": 'def greet(name):\n    return "Hello, " + name.strip()',
        "new": 'def greet(name):\n    if name is None:\n        name = ""\n    return "Hello, " + name.strip()',
        "description": "Guard against None before calling strip().",
    },
    {
        "name": "safe_average_empty",
        "old": 'def average(values):\n    return sum(values) / len(values)',
        "new": 'def average(values):\n    if not values:\n        raise ValueError("values must not be empty")\n    return sum(values) / len(values)',
        "description": "Raise a clear ValueError for an empty sequence.",
    },
]

def propose_patches(source: str) -> list[dict]:
    proposals = []
    for patch in PATCHES:
        matches = source.count(patch["old"])
        if matches == 1:
            proposals.append(patch)
        elif matches > 1:
            # Avoid applying a pattern when the target fragment is ambiguous.
            continue
    return proposals

def make_diff(source: str, patch: dict, filename: str = "target.py") -> str:
    updated = source.replace(patch["old"], patch["new"], 1)
    return "".join(difflib.unified_diff(
        source.splitlines(True),
        updated.splitlines(True),
        fromfile=f"{filename} (before)",
        tofile=f"{filename} (proposed)",
    ))

def apply_patches(path: Path, proposals: list[dict]) -> list[str]:
    source = path.read_text(encoding="utf-8")
    applied = []
    for patch in proposals:
        if patch["old"] not in source:
            continue
        backup = path.with_suffix(path.suffix + ".bak")
        if not backup.exists():
            shutil.copy2(path, backup)
        source = source.replace(patch["old"], patch["new"], 1)
        applied.append(patch["name"])
    if applied:
        path.write_text(source, encoding="utf-8")
    return applied

def run_tests(test_dir: Path) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, "-m", "unittest", "discover", "-s", str(test_dir), "-v"],
        text=True, capture_output=True
    )
