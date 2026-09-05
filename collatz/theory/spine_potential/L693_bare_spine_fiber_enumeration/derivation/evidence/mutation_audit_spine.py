#!/usr/bin/env python3
"""Plant content mutations in scratch copies of spine_existence.py and require
every mutated process to exit nonzero with a printed FAIL line."""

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


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser()
    p.add_argument("--python", type=interpreter, required=True)
    p.add_argument("--output-dir", type=Path, required=True)
    p.add_argument("--k-scan", type=int, default=400)
    p.add_argument("--spectrum-scan", type=int, default=400)
    p.add_argument("--samples", type=int, default=20)
    return p.parse_args()


MUTATIONS = {
    # the band's upper endpoint: Q == Q0 must fail if the inequality slackens
    "band_upper": (
        "    hi = q0 * pow3(k) <= (q0 + 1) * (1 << a)",
        "    hi = q0 * pow3(k) <= (q0 + 2) * (1 << a)",
    ),
    # the band's lower endpoint
    "band_lower": (
        "    lo = (q0 + 2) * (1 << a) < (q0 + 1) * pow3(k)",
        "    lo = (q0 + 3) * (1 << a) < (q0 + 1) * pow3(k)",
    ),
    # A(K) = floor(K log2 3): off by one breaks the whole rung family
    "floor_log": (
        "    return pow3(k).bit_length() - 1",
        "    return pow3(k).bit_length()",
    ),
    # the lift-count boundary r < S
    "lift_boundary": (
        "    return q + (1 if r < s else 0)",
        "    return q + (1 if r <= s else 0)",
    ),
    # the cross-rung compatibility direction
    "compatibility": (
        "            if cand % below in current",
        "            if cand % below not in current",
    ),
    # the canonical numerator: the reading is NOT the naive seed residue mod D
    "canonical_numerator": (
        "    return (d * (seed % m)) % m % d",
        "    return (seed % m) % d",
    ),
    # the upper end of the Lemma-1 translate window
    "translate_window": (
        "        hi = min(hi, ell - 1 - index)",
        "        hi = min(hi, ell - index)",
    ),
    # the claimed fibre on the negative side
    "negative_fiber": (
        "EXPECTED_NEGATIVE_FIBER = (-6, -5, -4, -3, -2, -1)",
        "EXPECTED_NEGATIVE_FIBER = (-7, -6, -5, -4, -3, -2, -1)",
    ),
}


def main() -> int:
    ns = parse_args()
    out = ns.output_dir.resolve()
    out.mkdir(parents=True, exist_ok=True)
    source = Path(__file__).with_name("spine_existence.py")
    original = source.read_text()
    rows = []
    all_killed = True
    with tempfile.TemporaryDirectory(prefix="lstar_mutations_") as tmp:
        temp = Path(tmp)
        for name, (old, new) in MUTATIONS.items():
            count = original.count(old)
            if count != 1:
                rows.append({"mutation": name, "status": "HARNESS ERROR", "match_count": count})
                all_killed = False
                continue
            mutated = temp / f"{name}.py"
            mutated.write_text(original.replace(old, new))
            proc = subprocess.run(
                [
                    str(ns.python.resolve()), str(mutated),
                    "--output-dir", str(out / name),
                    "--k-scan", str(ns.k_scan),
                    "--spectrum-scan", str(ns.spectrum_scan),
                    "--samples", str(ns.samples),
                ],
                text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
            )
            (out / f"{name}.stdout").write_text(proc.stdout)
            killed = proc.returncode != 0 and "FAIL" in proc.stdout
            rows.append({
                "mutation": name,
                "exit": proc.returncode,
                "killed": killed,
                "first_failure": next(
                    (line for line in proc.stdout.splitlines() if line.startswith("FAIL ")), None
                ),
            })
            all_killed &= killed
    result = {"mutations": rows, "all_killed": all_killed}
    path = out / "mutations.json"
    path.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))
    print(f"artifact: {path}")
    return 0 if all_killed else 1


if __name__ == "__main__":
    raise SystemExit(main())
