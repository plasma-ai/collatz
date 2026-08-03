#!/usr/bin/env python3
"""Exact guard for the repaired four-convention module declaration.

The output destination is positional and defaults beside this script.  The
``--pretend-r6-is-contentful`` input deliberately reinstates the refuted
module convention and must exit nonzero.
"""

from __future__ import annotations

import argparse
import json
from fractions import Fraction
from pathlib import Path


HERE = Path(__file__).resolve().parent


def strip_supported(value: int, primes: tuple[int, ...]) -> int:
    value = abs(value)
    for prime in primes:
        while value and value % prime == 0:
            value //= prime
    return value


def element(value: Fraction, primes: tuple[int, ...]) -> bool:
    return strip_supported(value.denominator, primes) == 1


def unit(value: Fraction, primes: tuple[int, ...]) -> bool:
    return element(value, primes) and strip_supported(value.numerator, primes) == 1


def prefix(seed: int, steps: int):
    x, a, rho = seed, 0, 0
    for k in range(steps + 1):
        yield k, a, rho, x
        if k == steps:
            break
        if x & 1:
            rho = 3 * rho + (1 << k)
            a += 1
            x = (3 * x + 1) // 2
        else:
            x //= 2


def run(page: Path, principal: Path, steps: int, mutate: bool) -> tuple[dict[str, object], int]:
    face = page.read_text(encoding="utf-8")
    proof = principal.read_text(encoding="utf-8")
    face_ok = (
        "`g_k·R_S²` (`R_{S_3}=Z[1/6]`" in face
        and "`R_{S_2}=Z[1/2]`)" in face
        and "`g_k·R_S²` — namely `g_k·Z[1/6]²` for `S_3` and" in proof
        and "`g_k·Z[1/2]²` for `S_2`" in proof
        and "object, the moving lattice `g_k·Z[1/6]²`" not in face
    )

    failures = 0
    rows = 0
    r6_constant = True
    r2_nonunit_seen = False
    for seed in (3, 27, 703):
        for k, a, rho, x in prefix(seed, steps):
            rows += 1
            det = Fraction(3**a, 1 << k)
            entries = (det, Fraction(rho, 1 << k), 1 / det, Fraction(-rho, 3**a))
            if (1 << k) * x != 3**a * seed + rho:
                failures += 1
            if not unit(det, (2, 3)) or not all(element(q, (2, 3)) for q in entries):
                r6_constant = False
            if a > 0 and not unit(det, (2,)):
                r2_nonunit_seen = True

    g11, g12, inv11, inv12 = Fraction(3, 2), Fraction(1, 2), Fraction(2, 3), Fraction(-1, 3)
    witness_r6 = unit(g11, (2, 3)) and all(element(q, (2, 3)) for q in (g12, inv11, inv12))
    witness_r2 = unit(g11, (2,)) and all(element(q, (2,)) for q in (g12, inv11, inv12))
    witness_ok = witness_r6 and not witness_r2
    mutation_fires = r6_constant and witness_ok
    ok = face_ok and failures == 0 and r6_constant and r2_nonunit_seen and witness_ok
    result = {
        "result": "PASS" if ok else "FAIL",
        "scope": "exact localization regression for the repaired face; no shortest-vector search",
        "page": str(page),
        "principal": str(principal),
        "face_literals_ok": face_ok,
        "prefix_rows": rows,
        "identity_failures": failures,
        "r6_lattice_constant": r6_constant,
        "r2_nonunit_seen": r2_nonunit_seen,
        "seed_3_k_1_witness": witness_ok,
        "mutation_fires": mutation_fires,
    }
    if mutate:
        result["result"] = "EXPECTED_MUTATION_CAUGHT" if mutation_fires else "MUTATION_MISSED"
        return result, 1 if mutation_fires else 0
    return result, 0 if ok else 1


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("output", nargs="?", type=Path, default=HERE / "wave7_repair_guard.json")
    parser.add_argument("--page", type=Path, default=HERE.parent / "_index.md")
    parser.add_argument("--principal", type=Path, default=HERE.parent / "receiver_dichotomy.md")
    parser.add_argument("--steps", type=int, default=24)
    parser.add_argument("--pretend-r6-is-contentful", action="store_true")
    args = parser.parse_args()
    result, status = run(args.page.resolve(), args.principal.resolve(), args.steps, args.pretend_r6_is_contentful)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"DICHOTOMY_REPAIR_GUARD {result['result']} output={args.output}")
    return status


if __name__ == "__main__":
    raise SystemExit(main())
