#!/usr/bin/env python3
"""Exact character-expansion audit of S-11 at two recorded rungs."""

from __future__ import annotations

import argparse
import hashlib
import json
import math
from pathlib import Path

RUNGS = (
    {"name": "(19,12)", "A": 19, "K": 12, "P": 1705},
    {"name": "(27,17)", "A": 27, "K": 17, "P": 1001140},
)


def factor(n: int) -> dict[int, int]:
    ans: dict[int, int] = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            ans[p] = ans.get(p, 0) + 1
            n //= p
        p = 3 if p == 2 else p + 2
    if n > 1:
        ans[n] = ans.get(n, 0) + 1
    return ans


def order_mod_prime(a: int, p: int) -> int:
    order = p - 1
    for ell in factor(order):
        while order % ell == 0 and pow(a, order // ell, p) == 1:
            order //= ell
    return order


def legendre(n: int, p: int) -> int:
    r = pow(n % p, (p - 1) // 2, p)
    if r == 0:
        return 0
    return 1 if r == 1 else -1


def census(d: int, active: list[int], v_min: int, v_max: int, max_candidates: int):
    p, q = active
    rows = []
    mutation_fires = False
    for v in range(v_min, v_max + 1):
        # Strict head inequality 2^v y < D.
        limit = (d - 1) // (1 << v)
        if limit > max_candidates:
            raise RuntimeError(
                f"candidate limit {limit} exceeds --max-candidates={max_candidates}"
            )
        u = sp = sq = spq = 0
        cells = {"++": 0, "+-": 0, "-+": 0, "--": 0}
        for y in range(1, limit + 1, 2):
            if math.gcd(y, d) != 1:
                continue
            cp, cq = legendre(y, p), legendre(y, q)
            assert cp in (-1, 1) and cq in (-1, 1)
            u += 1
            sp += cp
            sq += cq
            spq += cp * cq
            cells[("+" if cp == 1 else "-") + ("+" if cq == 1 else "-")] += 1

        reconstructed: dict[str, int] = {}
        without_mixed: dict[str, float] = {}
        for key in cells:
            ep = 1 if key[0] == "+" else -1
            eq = 1 if key[1] == "+" else -1
            numerator = u + ep * sp + eq * sq + ep * eq * spq
            assert numerator % 4 == 0
            reconstructed[key] = numerator // 4
            without_mixed[key] = (u + ep * sp + eq * sq) / 4
            mutation_fires |= without_mixed[key] != cells[key]
        assert reconstructed == cells
        rows.append(
            {
                "v": v,
                "limit": limit,
                "odd_unit_count": u,
                "character_sums": {str(p): sp, str(q): sq, f"{p}*{q}": spq},
                "exact_sign_cells": cells,
                "reconstructed_sign_cells": reconstructed,
                "mutation_without_mixed": without_mixed,
            }
        )
    return rows, mutation_fires


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--output", required=True)
    ap.add_argument("--base-v-min", type=int, required=True)
    ap.add_argument("--base-v-max", type=int, required=True)
    ap.add_argument("--next-v-min", type=int, required=True)
    ap.add_argument("--next-v-max", type=int, required=True)
    ap.add_argument("--max-candidates", type=int, required=True)
    args = ap.parse_args()

    ranges = (
        (args.base_v_min, args.base_v_max),
        (args.next_v_min, args.next_v_max),
    )
    results = []
    killed = True
    for spec, (v_min, v_max) in zip(RUNGS, ranges):
        if not (1 <= v_min <= v_max <= 40):
            raise SystemExit("invalid explicit v range")
        d = abs((1 << spec["A"]) - 3 ** spec["K"])
        fs = factor(d)
        assert all(e == 1 for e in fs.values())
        locals_ = []
        for prime in fs:
            order = order_mod_prime(2, prime)
            locals_.append(
                {"prime": prime, "order": order, "index": (prime - 1) // order}
            )
        active = [row["prime"] for row in locals_ if row["index"] == 2]
        assert len(active) == 2
        mixed_conductor = math.prod(active)
        p_max = max(fs)
        period_from_locals = math.lcm(*(row["order"] for row in locals_))
        assert period_from_locals == spec["P"]
        local_order_product = math.prod(row["order"] for row in locals_)
        compatibility = local_order_product // period_from_locals
        assert compatibility == 1

        report_boundary = math.log2(d) - 0.25 * math.log2(p_max)
        termwise_boundary = math.log2(d) - 0.25 * math.log2(mixed_conductor)
        deep = math.log2(spec["P"])
        rows, mutation_fires = census(
            d, active, v_min, v_max, args.max_candidates
        )
        rung_kill = mixed_conductor > p_max and mutation_fires
        killed &= rung_kill
        results.append(
            {
                **spec,
                "D": d,
                "factorization": {str(k): v for k, v in fs.items()},
                "local_data": locals_,
                "compatibility_factor": compatibility,
                "active_quadratic_primes": active,
                "mixed_character_conductor": mixed_conductor,
                "largest_prime_factor": p_max,
                "mixed_over_pmax": mixed_conductor / p_max,
                "boundaries_ignoring_epsilon": {
                    "survey_pmax_vstar": report_boundary,
                    "termwise_mixed_conductor_vstar": termwise_boundary,
                    "deep_log2P": deep,
                    "survey_gap_to_deep": deep - report_boundary,
                    "termwise_gap_to_deep": deep - termwise_boundary,
                    "survey_overstates_depth_bits": report_boundary - termwise_boundary,
                },
                "census_bounds": {"v_min": v_min, "v_max": v_max},
                "census": rows,
                "mutation_drop_mixed_fires": mutation_fires,
                "boundary_transfer_killed": rung_kill,
            }
        )

    data = {
        "probe": "S-11 per-factor Burgess boundary audit",
        "arithmetic": "exact integers except displayed base-2 logarithms",
        "max_candidates": args.max_candidates,
        "logical_test": (
            "The exact membership expansion contains a nonzero product character. "
            "Ordinary termwise Burgess uses that character's primitive conductor."
        ),
        "rungs": results,
        "verdict": "FALSIFIED_AS_PROBED" if killed else "SURVIVED",
    }
    payload = json.dumps(data, indent=2, sort_keys=True) + "\n"
    Path(args.output).write_text(payload)
    for row in results:
        b = row["boundaries_ignoring_epsilon"]
        print(
            f"rung={row['name']} D={row['D']} factors={row['factorization']} "
            f"local={row['local_data']} active={row['active_quadratic_primes']}"
        )
        print(
            f"  pmax={row['largest_prime_factor']} mixed_q={row['mixed_character_conductor']} "
            f"survey_v*={b['survey_pmax_vstar']:.6f} "
            f"termwise_v*={b['termwise_mixed_conductor_vstar']:.6f} "
            f"deep={b['deep_log2P']:.6f} overstatement={b['survey_overstates_depth_bits']:.6f}"
        )
        print(
            f"  mixed-term mutation fires={row['mutation_drop_mixed_fires']} "
            f"cells={len(row['census']) * 4}"
        )
    print(f"json_sha256={hashlib.sha256(payload.encode()).hexdigest()}")
    print(f"VERDICT={data['verdict']}")
    return 0 if killed else 1


if __name__ == "__main__":
    raise SystemExit(main())

