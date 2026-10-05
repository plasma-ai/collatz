#!/usr/bin/env python3
"""Bounded exact checks for the adaptive channel and local countermodel."""

from __future__ import annotations

import argparse
import json
from math import gcd, isqrt
from pathlib import Path


def v2(n: int) -> int:
    return (n & -n).bit_length() - 1


def v3(n: int) -> int:
    k = 0
    while n % 3 == 0:
        n //= 3
        k += 1
    return k


def step(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def orbit_to_one(seed: int, step_cap: int) -> list[int]:
    xs = [seed]
    while xs[-1] != 1:
        if len(xs) - 1 >= step_cap:
            raise RuntimeError(f"step cap {step_cap} hit at seed {seed}")
        xs.append(step(xs[-1]))
    return xs


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed-max", type=int, required=True)
    ap.add_argument("--step-cap", type=int, required=True)
    ap.add_argument("--V-max", type=int, required=True)
    ap.add_argument("--local-n-max", type=int, required=True)
    ap.add_argument("--output", type=Path, required=True)
    args = ap.parse_args()
    if min(args.seed_max, args.step_cap, args.V_max, args.local_n_max) < 1:
        raise SystemExit("all bounds must be positive")

    selected = [27, 703, 26623, 2**20 - 1, 908577341]
    seeds = sorted(set(range(1, args.seed_max + 1)).union(selected))
    checks = {
        "adaptive_partition": True,
        "adaptive_charge": True,
        "adaptive_mantissa": True,
        "adaptive_next_scale": True,
        "adaptive_cofactor": True,
        "local_family_hop": True,
        "local_family_kappa_half_mantissa": True,
        "local_family_depth_not_shallow": True,
    }
    counts = {
        "sampled_hops": 0,
        "adaptive_gap": 0,
        "adaptive_mantissa": 0,
        "adaptive_both_impossible_by_definition": 0,
        "local_models": 0,
    }
    failures: list[dict[str, int | str]] = []
    local_examples: list[dict[str, int]] = []

    for seed in seeds:
        xs = orbit_to_one(seed, args.step_cap)
        dep = [v2(x + 1) for x in xs]
        score = [3 * dep[k] - 2 * k for k in range(len(xs))]
        suffix = score[:]
        for k in range(len(suffix) - 2, -1, -1):
            suffix[k] = max(suffix[k], suffix[k + 1])
        d3 = [suffix[k] + 2 * k for k in range(len(xs))]
        pd = [score[k] == suffix[k] for k in range(len(xs))]
        anchors = [
            k
            for k in range(len(xs))
            if dep[k] >= 1 and (k == 0 or dep[k - 1] == 0)
        ]
        for r, rp in zip(anchors, anchors[1:]):
            if not pd[r]:
                continue
            d, dp = dep[r], dep[rp]
            e = r + d
            if e >= len(xs):
                continue
            q = d3[e]
            V = (q + 4) // 5
            if V > args.V_max:
                continue
            g = rp - e
            m = (xs[r] + 1) >> d
            mp = (xs[rp] + 1) >> dp
            A = 3**d * m
            L0 = A.bit_length() - 1
            h = isqrt(L0)
            gap = g > h
            mantissa = not gap
            counts["sampled_hops"] += 1
            counts["adaptive_gap" if gap else "adaptive_mantissa"] += 1
            checks["adaptive_partition"] &= gap != mantissa
            if mantissa:
                charge = 3 * dp <= 2 * h + 5 * V
                mant = mp**3 * 2 ** (5 * (h + V)) > A**3
                next_scale = (2**dp * mp) * 2**h > A
                cof = gcd(m, mp) < 2**h
                checks["adaptive_charge"] &= charge
                checks["adaptive_mantissa"] &= mant
                checks["adaptive_next_scale"] &= next_scale
                checks["adaptive_cofactor"] &= cof
                if not all((charge, mant, next_scale, cof)) and len(failures) < 20:
                    failures.append(
                        {
                            "kind": "adaptive",
                            "seed": seed,
                            "r": r,
                            "A": A,
                            "h": h,
                            "g": g,
                            "V": V,
                        }
                    )

    # Infinite algebraic family (the script checks only its bounded prefix).
    for n in range(4, args.local_n_max + 1, 2):
        dp, g, mp = 2 * n, 3 * n, 2**n + 5
        A = mp * 2 ** (dp + g) - (2**g - 1)
        d = v3(A)
        m = A // 3**d
        x = 2**d * m - 1
        exit_value = 3**d * m - 1
        xp = exit_value >> g
        hop = (
            d >= 1
            and m % 2 == 1
            and v2(x + 1) == d
            and v2(exit_value) == g
            and v2(xp + 1) == dp
            and mp * 2 ** (dp + g) == 3**d * m + (2**g - 1)
        )
        khalf_mantissa = 2 ** (2 * g) <= A
        # Since x'+1 < 2^(3n+1), dp/log2(x'+1) > 2n/(3n+1)>1/2.
        nonshallow = (
            xp + 1 == mp * 2**dp
            and xp + 1 < 2 ** (3 * n + 1)
            and 2 * dp > 3 * n + 1
        )
        checks["local_family_hop"] &= hop
        checks["local_family_kappa_half_mantissa"] &= khalf_mantissa
        checks["local_family_depth_not_shallow"] &= nonshallow
        counts["local_models"] += 1
        if len(local_examples) < 5:
            local_examples.append(
                {
                    "n": n,
                    "d": d,
                    "d_prime": dp,
                    "g": g,
                    "m_prime": mp,
                    "A_bits": A.bit_length(),
                }
            )

    checks["domains_nonempty"] = (
        counts["sampled_hops"] > 10_000
        and counts["adaptive_gap"] > 0
        and counts["adaptive_mantissa"] > 0
        and counts["local_models"] > 10
    )
    ok = all(checks.values())
    out = {
        "formulation": (
            "Adaptive h=floor(sqrt(floor(log2 A))) channel consequences, "
            "plus a bounded prefix of an infinite local fixed-kappa "
            "non-shallow family."
        ),
        "bounds": {
            "seed_max": args.seed_max,
            "selected_large_seeds": selected,
            "step_cap": args.step_cap,
            "V_max": args.V_max,
            "local_n_max": args.local_n_max,
        },
        "checks": checks,
        "counts": counts,
        "local_examples": local_examples,
        "failures": failures,
        "all_pass": ok,
    }
    args.output.write_text(json.dumps(out, indent=2, sort_keys=True) + "\n")
    for name, good in checks.items():
        print(f"{'PASS' if good else 'FAIL'} check {name}")
    print("COUNTS", json.dumps(counts, sort_keys=True))
    print("LOCAL_EXAMPLES", json.dumps(local_examples, sort_keys=True))
    print("PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
