#!/usr/bin/env python3
"""Planted mutations for the 61.6 RESOLVE fresh driver, plus the two
coverage-gap mutations the CONVERGE record named on the inherited driver
(interval_fiber and the H1 surrogate itself, untouched by the attack's own
mutation set). Every mutant must exit nonzero with a printed FAIL line."""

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
    p.add_argument("--output-dir", type=Path, required=True)
    p.add_argument("--fresh-driver", type=Path, required=True)
    p.add_argument("--attack-driver", type=Path, required=True)
    return p.parse_args()


FRESH_MUTATIONS = {
    "fresh_interval_off_by_one": (
        "hi = min(hi, ell - 1 - index)",
        "hi = min(hi, ell - index)",
    ),
    "fresh_h1_surrogate": (
        "return all(tail), 3 ** sum(tail) > 1 << period",
        "return any(tail), 3 ** sum(tail) > 1 << period",
    ),
    "fresh_filter_inverted": (
        "if c % previous_modulus in current",
        "if c % previous_modulus not in current",
    ),
    "fresh_drop_block": (
        "u = (5 * d3 - c3 + m2 - 1) // m2",
        "u = (4 * d3 - c3 + m2 - 1) // m2",
    ),
}

ATTACK_MUTATIONS = {
    "attack_interval_off_by_one": (
        "hi = min(hi, ell - 1 - index)",
        "hi = min(hi, ell - index)",
    ),
    "attack_h1_surrogate_content": (
        "h1 = all(tail)",
        "h1 = any(tail)",
    ),
}


def run_mutant(python: Path, script: Path, args: list[str], out: Path, name: str) -> dict:
    proc = subprocess.run(
        [str(python), str(script), *args],
        text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
    )
    (out / f"{name}.stdout").write_text(proc.stdout)
    killed = proc.returncode != 0 and "FAIL" in proc.stdout
    return {
        "mutation": name,
        "exit": proc.returncode,
        "killed": killed,
        "first_failure": next(
            (l for l in proc.stdout.splitlines() if l.startswith("FAIL ")), None
        ),
    }


def main() -> int:
    ns = parse_args()
    out = ns.output_dir.resolve()
    out.mkdir(parents=True, exist_ok=True)
    rows = []
    all_killed = True
    fresh_src = ns.fresh_driver.read_text()
    attack_src = ns.attack_driver.read_text()
    with tempfile.TemporaryDirectory(prefix="resolve_fresh_mutations_") as tmp:
        temp = Path(tmp)
        for name, (old, new) in FRESH_MUTATIONS.items():
            if fresh_src.count(old) != 1:
                rows.append({"mutation": name, "status": "HARNESS ERROR",
                             "match_count": fresh_src.count(old)})
                all_killed = False
                continue
            mutated = temp / f"{name}.py"
            mutated.write_text(fresh_src.replace(old, new))
            row = run_mutant(
                ns.python.resolve(), mutated,
                ["--root", str((ns.root or default_root()).resolve()),
                 "--output-dir", str(out / name), "--quick"],
                out, name,
            )
            rows.append(row)
            all_killed &= row["killed"]
        for name, (old, new) in ATTACK_MUTATIONS.items():
            if attack_src.count(old) != 1:
                rows.append({"mutation": name, "status": "HARNESS ERROR",
                             "match_count": attack_src.count(old)})
                all_killed = False
                continue
            mutated = temp / f"{name}.py"
            mutated.write_text(attack_src.replace(old, new))
            row = run_mutant(
                ns.python.resolve(), mutated,
                ["--root", str((ns.root or default_root()).resolve()),
                 "--output-dir", str(out / name), "--quick",
                 "--brute-height", "8", "--continuation-terms", "12",
                 "--deep-samples", "8"],
                out, name,
            )
            rows.append(row)
            all_killed &= row["killed"]
    result = {"mutations": rows, "all_killed": all_killed}
    (out / "fresh_mutations.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))
    return 0 if all_killed else 1


if __name__ == "__main__":
    raise SystemExit(main())
