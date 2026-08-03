#!/usr/bin/env python3
"""Exact check that SUPPLY-ZERO's weak bound is attained exactly on
`1 <= N <= v_2(n)`.

The output destination is positional and defaults beside this script.  The
mutation flag reinstates the single-point sharpness reading and must exit
nonzero.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent


def dictionary(seed: int, clock: int) -> tuple[int, int, int, int, int]:
    x = seed
    ones = 0
    for _ in range(clock):
        if x % 2:
            x = (3 * x + 1) // 2
            ones += 1
        else:
            x //= 2
    modulus = 3**ones
    q = (x + 1) % modulus
    k = (x + 1 - q) // modulus
    h = (1 << clock) * k - seed
    return x, ones, q, k, h


def v2(n: int) -> int:
    v = 0
    while n % 2 == 0:
        n //= 2
        v += 1
    return v


def run(page: Path, n_max: int, clock_max: int,
        single_point: bool) -> tuple[dict[str, object], int]:
    text = page.read_text(encoding="utf-8")
    flat = " ".join(text.split())
    face_ok = (
        "attained exactly on the family" in flat
        and "`1 <= N <= v_2(n)`" in flat
        and "carry pairwise distinct 2-valuations" in flat
    )

    weak_violations = 0
    equality: set[tuple[int, int]] = set()
    predicted: set[tuple[int, int]] = set()
    family_identity_failures = 0
    valuation_failures = 0
    pairs = 0
    for n in range(1, n_max + 1):
        for clock in range(1, clock_max + 1):
            pairs += 1
            x, ones, q, k, h = dictionary(n, clock)
            if not (0 <= k and k * (1 << clock) <= n + (1 << clock)):
                weak_violations += 1
            if h == (1 << clock):    # equality reads h_N = 2^N exactly
                equality.add((n, clock))
            if 1 <= clock <= v2(n):
                predicted.add((n, clock))
                if not (ones == 0 and q == 0 and k == n // (1 << clock) + 1):
                    family_identity_failures += 1
            else:
                # off the family a first odd letter exists at e0 < clock;
                # the conductor C = 2^clock*(x+1) - 3^ones*n - 2^clock has
                # 2-valuation exactly e0 (pairwise distinct valuations)
                carry = (1 << clock) * x - 3**ones * n
                if carry:
                    e0 = v2(n)  # the first odd letter of n sits at v2(n)
                    if v2(carry) != e0:
                        valuation_failures += 1

    exact_family = equality == predicted
    single_point_reading = equality == {(2, 1)}
    ok = (
        face_ok
        and weak_violations == 0
        and exact_family
        and family_identity_failures == 0
        and valuation_failures == 0
    )
    result: dict[str, object] = {
        "result": "PASS" if ok else "FAIL",
        "scope": "finite sweep for the equality family; the two proof steps are on the page",
        "page": str(page),
        "face_literals_ok": face_ok,
        "pairs": pairs,
        "weak_violations": weak_violations,
        "equality_pairs": len(equality),
        "predicted_pairs": len(predicted),
        "exact_family": exact_family,
        "family_identity_failures": family_identity_failures,
        "valuation_failures": valuation_failures,
        "least_member": [2, 1],
        "single_point_reading_true": single_point_reading,
    }
    if single_point:
        caught = not single_point_reading
        result["result"] = "EXPECTED_MUTATION_CAUGHT" if caught else "MUTATION_MISSED"
        return result, 1 if caught else 0
    return result, 0 if ok else 1


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("output", nargs="?", type=Path,
                        default=HERE / "supply_zero_equality_family.json")
    parser.add_argument("--page", type=Path, default=HERE.parent / "_index.md")
    parser.add_argument("--n-max", type=int, default=1500)
    parser.add_argument("--clock-max", type=int, default=12)
    parser.add_argument("--claim-single-point", action="store_true",
                        help="mutation: assert the weak bound is attained only "
                             "at (2,1); must exit 1")
    args = parser.parse_args()
    result, status = run(args.page, args.n_max, args.clock_max,
                         args.claim_single_point)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(f"SUPPLY_ZERO_EQUALITY_FAMILY {result['result']} "
          f"pairs={result['pairs']} equality={result['equality_pairs']} "
          f"exact_family={result['exact_family']}")
    return status


if __name__ == "__main__":
    raise SystemExit(main())
