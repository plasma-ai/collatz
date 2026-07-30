#!/usr/bin/env python3
"""Exact bounded probe of the sampled-hop channel dichotomy.

At a pd anchor r with clearance Q_r <= 5V, write
    x_r+1 = 2^d m,
    A = 3^d m = x_{e(r)}+1,
and let g,d',m' be the next-anchor hop data.  The lead asserts

    3d' <= 2g+5V,
    m' > A * 2^(-(5/3)(g+V)).

The second inequality is checked without logarithms as
    m'^3 * 2^(5(g+V)) > A^3.

For rational kappa in {1/3,2/5,1/2}, the corresponding exact two-channel
disjunction is also checked.  V is chosen minimally, ceil(Q/5); survival at
this strongest admissible V implies survival for all larger admissible V.
"""

from __future__ import annotations

import argparse
import json
from collections import defaultdict
from pathlib import Path


def v2(n: int) -> int:
    return (n & -n).bit_length() - 1


def step(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def orbit_to_one(seed: int, step_cap: int) -> list[int]:
    xs = [seed]
    while xs[-1] != 1:
        if len(xs) - 1 >= step_cap:
            raise RuntimeError(f"step cap {step_cap} hit at seed {seed}")
        xs.append(step(xs[-1]))
    return xs


def channel_check(kappa: str, g: int, V: int, A: int, mp: int) -> tuple[bool, bool]:
    """Return (gap_channel, mantissa_channel), exactly."""
    if kappa == "1/3":
        gap = 2 ** (3 * g) > A
        mantissa = mp**9 * 2 ** (15 * V) > A**4
    elif kappa == "2/5":
        gap = 2 ** (5 * g) > A**2
        mantissa = mp**3 * 2 ** (5 * V) > A
    elif kappa == "1/2":
        gap = 2 ** (2 * g) > A
        mantissa = mp**6 * 2 ** (10 * V) > A
    else:
        raise ValueError(kappa)
    return gap, mantissa


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed-max", type=int, required=True)
    ap.add_argument("--step-cap", type=int, required=True)
    ap.add_argument("--V-max", type=int, required=True)
    ap.add_argument("--output", type=Path, required=True)
    args = ap.parse_args()
    selected = [27, 703, 26623, 2**20 - 1, 908577341]
    seeds = sorted(set(range(1, args.seed_max + 1)).union(selected))

    checks = {
        "hop_identity": True,
        "clearance_charge": True,
        "strict_plus_carry": True,
        "display_5_over_3": True,
        "dichotomy_kappa_1_over_3": True,
        "dichotomy_kappa_2_over_5": True,
        "dichotomy_kappa_1_over_2": True,
    }
    controls = {
        "coefficient_5_over_3_to_4_over_3_fails": False,
        "drop_positive_carry_fails": False,
    }
    counts = {
        "seeds": len(seeds),
        "sampled_hops": 0,
        "Q_zero": 0,
        "V_0": 0,
        "V_1": 0,
        "V_2": 0,
        "V_3": 0,
    }
    hist: dict[str, dict[str, int]] = defaultdict(
        lambda: {"gap_only": 0, "mantissa_only": 0, "both": 0, "neither": 0}
    )
    failures: list[dict[str, object]] = []
    mutations: list[dict[str, object]] = []

    for seed in seeds:
        xs = orbit_to_one(seed, args.step_cap)
        n = len(xs)
        dep = [v2(x + 1) for x in xs]
        score = [3 * dep[k] - 2 * k for k in range(n)]
        suffix = score[:]
        for k in range(n - 2, -1, -1):
            suffix[k] = max(suffix[k], suffix[k + 1])
        d3 = [suffix[k] + 2 * k for k in range(n)]
        pd = [score[k] == suffix[k] for k in range(n)]
        anchors = [
            k for k in range(n)
            if dep[k] >= 1 and (k == 0 or dep[k - 1] == 0)
        ]

        for r, rp in zip(anchors, anchors[1:]):
            if not pd[r]:
                continue
            d, dp = dep[r], dep[rp]
            e = r + d
            if e >= n:
                continue
            q = d3[e]
            V = (q + 4) // 5
            if V > args.V_max:
                continue
            g = rp - e
            m = (xs[r] + 1) >> d
            mp = (xs[rp] + 1) >> dp
            A = 3**d * m
            counts["sampled_hops"] += 1
            counts["Q_zero"] += int(q == 0)
            counts[f"V_{V}"] = counts.get(f"V_{V}", 0) + 1

            hop_ok = mp * 2 ** (dp + g) == A + (2**g - 1)
            charge_ok = 3 * dp <= 2 * g + 5 * V
            carry_ok = mp * 2 ** (dp + g) > A
            display_ok = mp**3 * 2 ** (5 * (g + V)) > A**3
            checks["hop_identity"] &= hop_ok
            checks["clearance_charge"] &= charge_ok
            checks["strict_plus_carry"] &= carry_ok
            checks["display_5_over_3"] &= display_ok

            row_failed = not (hop_ok and charge_ok and carry_ok and display_ok)
            for kap in ("1/3", "2/5", "1/2"):
                gap, mantissa = channel_check(kap, g, V, A, mp)
                good = gap or mantissa
                checks[
                    {
                        "1/3": "dichotomy_kappa_1_over_3",
                        "2/5": "dichotomy_kappa_2_over_5",
                        "1/2": "dichotomy_kappa_1_over_2",
                    }[kap]
                ] &= good
                if kap == "1/2":
                    key = (
                        "both" if gap and mantissa
                        else "gap_only" if gap
                        else "mantissa_only" if mantissa
                        else "neither"
                    )
                    # Bit-length bins keep the output compact and exact.
                    b = (A.bit_length() - 1) // 8
                    hist[f"bits_{8*b:03d}_{8*b+7:03d}"][key] += 1
                row_failed |= not good

            # The report's decisive coefficient mutation.
            mut_4_3 = mp**3 * 2 ** (4 * (g + V)) > A**3
            if not mut_4_3:
                controls["coefficient_5_over_3_to_4_over_3_fails"] = True
                if len(mutations) < 10:
                    mutations.append(
                        {"kind": "4/3", "seed": seed, "r": r, "Q": q,
                         "V": V, "d": d, "d_prime": dp, "g": g,
                         "m_prime": mp, "A": A}
                    )
            # Removing the positive Mersenne carry changes the exact hop
            # equality to mp*2^(d'+g)=A, which must be detected.
            if mp * 2 ** (dp + g) != A:
                controls["drop_positive_carry_fails"] = True
            if row_failed and len(failures) < 20:
                failures.append(
                    {"seed": seed, "r": r, "Q": q, "V": V, "d": d,
                     "d_prime": dp, "g": g, "m": m, "m_prime": mp, "A": A}
                )

    checks["domain_nonempty"] = counts["sampled_hops"] > 10_000
    ok = all(checks.values()) and all(controls.values())
    out = {
        "formulation": "At pd anchors with Q<=5V, "
        "m'^3*2^(5(g+V))>A^3 and the kappa channel dichotomy.",
        "bounds": {
            "seed_max": args.seed_max,
            "selected_large_seeds": selected,
            "step_cap": args.step_cap,
            "V_max": args.V_max,
        },
        "checks": checks,
        "mutation_controls": controls,
        "counts": counts,
        "kappa_one_half_channel_histogram_by_A_bit_bin": dict(sorted(hist.items())),
        "mutation_witnesses": mutations,
        "failures": failures,
        "all_pass": ok,
    }
    args.output.write_text(json.dumps(out, indent=2, sort_keys=True) + "\n")
    for name, good in checks.items():
        print(f"{'PASS' if good else 'FAIL'} check {name}")
    for name, fired in controls.items():
        print(f"{'PASS' if fired else 'FAIL'} mutation {name}")
    print("COUNTS", json.dumps(counts, sort_keys=True))
    print("CHANNEL_HISTOGRAM", json.dumps(dict(sorted(hist.items())), sort_keys=True))
    print("MUTATION_WITNESSES", json.dumps(mutations[:5], sort_keys=True))
    print("PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
