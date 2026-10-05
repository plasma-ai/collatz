#!/usr/bin/env python3
"""Exact check that the "`3 ∉ S`, right" bullet's congruence lattice is
`g_k·Z[1/2]²` — the repaired face declaration names the object the bullet
already used.

The output destination is positional and defaults beside this script.  The
mutation flag reads the constant `Z[1/6]` module as the bullet's object and
must exit nonzero.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent


def prefix_rows(seed: int, steps: int):
    """(k, a_k, rho_k, x_k) along the shortcut orbit."""
    rows = []
    x = seed
    ones = 0
    for k in range(1, steps + 1):
        if x % 2:
            x = (3 * x + 1) // 2
            ones += 1
        else:
            x //= 2
        rho = (1 << k) * x - 3**ones * seed
        rows.append((k, ones, rho, x))
    return rows


def run(page: Path, use_r6: bool) -> tuple[dict[str, object], int]:
    text = page.read_text(encoding="utf-8")
    flat = " ".join(text.split())
    face_ok = (
        "names the object this bullet already used" in flat
        and "2^k x ≡ ρ_k y (mod 3^{a_k}Z[1/2])" in flat
    )

    rows = 0
    congruence_mismatches = 0
    covolume_failures = 0
    rho_residue_failures = 0
    identity_failures = 0
    for seed in (3, 7, 27, 703):
        for k, a, rho, x in prefix_rows(seed, 8):
            rows += 1
            if (1 << k) * x != 3**a * seed + rho:
                identity_failures += 1
            if a == 0:
                continue
            modulus = 3**a
            if (rho - (1 << k) * x) % modulus:
                rho_residue_failures += 1
            solutions = 0
            for xr in range(modulus):
                for yr in range(modulus):
                    face_congruence = ((1 << k) * xr - rho * yr) % modulus == 0
                    bullet_congruence = (xr - x * yr) % modulus == 0
                    r6_membership = True    # every pair: the R6 module is everything
                    lhs = r6_membership if use_r6 else face_congruence
                    if lhs != bullet_congruence:
                        congruence_mismatches += 1
                    if face_congruence:
                        solutions += 1
            if solutions != modulus:
                covolume_failures += 1

    ok = (
        face_ok
        and rows > 0
        and identity_failures == 0
        and rho_residue_failures == 0
        and congruence_mismatches == 0
        and covolume_failures == 0
    )
    result: dict[str, object] = {
        "result": "PASS" if ok else "FAIL",
        "scope": "residue-level coincidence of the face module and the bullet lattice",
        "page": str(page),
        "face_literals_ok": face_ok,
        "prefix_rows": rows,
        "identity_failures": identity_failures,
        "rho_residue_failures": rho_residue_failures,
        "congruence_mismatches": congruence_mismatches,
        "covolume_failures": covolume_failures,
    }
    if use_r6:
        caught = congruence_mismatches > 0
        result["result"] = "EXPECTED_MUTATION_CAUGHT" if caught else "MUTATION_MISSED"
        return result, 1 if caught else 0
    return result, 0 if ok else 1


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("output", nargs="?", type=Path,
                        default=HERE / "module_consistency.json")
    parser.add_argument("--page", type=Path, default=HERE.parent / "_index.md")
    parser.add_argument("--use-r6-module", action="store_true",
                        help="mutation: read the constant Z[1/6] module as the "
                             "bullet's lattice; must exit 1")
    args = parser.parse_args()
    result, status = run(args.page, args.use_r6_module)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(f"MODULE_CONSISTENCY {result['result']} rows={result['prefix_rows']} "
          f"mismatches={result['congruence_mismatches']}")
    return status


if __name__ == "__main__":
    raise SystemExit(main())
