#!/usr/bin/env python3
"""Plant content mutations in a scratch copy and require fail-closed exits."""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import tempfile
from pathlib import Path


def interpreter(arg: str) -> Path:
    """Resolve --python through PATH so a bare `python3` works; a real
    path is used as given."""
    hit = shutil.which(arg)
    return Path(hit) if hit is not None else Path(arg)


def default_root() -> Path:
    """The repository root, found from this file's own location so the
    canonical bare invocation `python3 evidence/main.py` runs with no
    arguments (the fleet battery's evidence-leg contract); called only
    when --root is not supplied, so relocated copies with explicit --root
    never walk."""
    p = Path(__file__).resolve().parent
    while p != p.parent:
        if (p / "collatz" / "lemmas.md").exists():
            return p
        p = p.parent
    raise AssertionError(f"repository root not found above {__file__}")


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser()
    p.add_argument("--python", type=interpreter, required=True)
    p.add_argument("--root", type=Path, default=None)
    p.add_argument("--output-dir", type=Path, default=Path(__file__).with_name("output") / "mutations")
    return p.parse_args()


MUTATIONS = {
    "spine_length": ("EXPECTED_IMPORTED_SPINE_LEN = 9", "EXPECTED_IMPORTED_SPINE_LEN = 8"),
    "exception_census": (
        "EXPECTED_EXCEPTIONAL_READING_COUNT = 0",
        "EXPECTED_EXCEPTIONAL_READING_COUNT = 1",
    ),
    "lift_boundary": (
        "return q + (1 if reading < s else 0)",
        "return q + (1 if reading <= s else 0)",
    ),
    "compatibility_filter": (
        "if candidate % previous_modulus in current",
        "if candidate % previous_modulus not in current",
    ),
    "h1_witness": (
        "EXPECTED_WITNESS_SIGNATURE = (True, True, False, True)",
        "EXPECTED_WITNESS_SIGNATURE = (True, True, True, True)",
    ),
}


def main() -> int:
    ns = parse_args()
    out = ns.output_dir.resolve()
    out.mkdir(parents=True, exist_ok=True)
    source = Path(__file__).with_name("main.py")
    original = source.read_text()
    rows = []
    all_killed = True
    with tempfile.TemporaryDirectory(prefix="bare_spine_mutations_") as tmp:
        temp = Path(tmp)
        for name, (old, new) in MUTATIONS.items():
            count = original.count(old)
            if count != 1:
                rows.append({"mutation": name, "status": "HARNESS ERROR", "match_count": count})
                all_killed = False
                continue
            mutated = temp / f"{name}.py"
            mutated.write_text(original.replace(old, new))
            run_out = out / name
            proc = subprocess.run(
                [
                    str(ns.python.resolve()),
                    str(mutated),
                    "--root",
                    str((ns.root or default_root()).resolve()),
                    "--output-dir",
                    str(run_out),
                    "--quick",
                    "--brute-height",
                    "8",
                    "--continuation-terms",
                    "12",
                    "--deep-samples",
                    "8",
                ],
                text=True,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
            )
            (out / f"{name}.stdout").write_text(proc.stdout)
            killed = proc.returncode != 0 and "FAIL" in proc.stdout
            rows.append(
                {
                    "mutation": name,
                    "exit": proc.returncode,
                    "killed": killed,
                    "first_failure": next(
                        (line for line in proc.stdout.splitlines() if line.startswith("FAIL ")),
                        None,
                    ),
                }
            )
            all_killed &= killed
    result = {"mutations": rows, "all_killed": all_killed}
    path = out / "mutations.json"
    path.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))
    print(f"artifact: {path}")
    return 0 if all_killed else 1


if __name__ == "__main__":
    raise SystemExit(main())
