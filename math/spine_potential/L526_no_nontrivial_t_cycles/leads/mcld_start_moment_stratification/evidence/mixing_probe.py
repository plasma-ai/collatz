#!/usr/bin/env python3
"""Exact finite-population P5 probe: conductor divisibility and lag mixing.

The cohort is every odd x in [max_x/2,max_x).  We record p|c_nu both
unconditionally and conditional on L620's exact alpha_j<=1 survivor event at
the later endpoint.  Correlation ratios are stored as integer fractions.
This is a bounded census, not an asymptotic mixing theorem.
"""

from __future__ import annotations

import argparse
import json
from math import gcd
from pathlib import Path


def v2(n: int) -> int:
    return (n & -n).bit_length() - 1


def v3(n: int) -> int:
    out = 0
    while n % 3 == 0:
        n //= 3
        out += 1
    return out


def reduced(n: int, d: int) -> str:
    g = gcd(n, d)
    return f"{n // g}/{d // g}"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--max-x", type=int, required=True)
    ap.add_argument("--max-r", type=int, required=True)
    ap.add_argument("--max-lag", type=int, required=True)
    ap.add_argument("--primes", required=True)
    ap.add_argument("--json-out", type=Path, required=True)
    args = ap.parse_args()
    assert args.max_x & (args.max_x - 1) == 0 and args.max_x >= 1024
    primes = [int(x) for x in args.primes.split(",")]
    assert all(p >= 5 and p % 2 and p % 3 for p in primes)
    lo = args.max_x // 2
    starts = list(range(lo + (1 - lo % 2), args.max_x, 2))
    N = len(starts)

    # counts[p][mode][lag] = [trials,left,right,joint]
    counts = {p: {m: {lag: [0, 0, 0, 0] for lag in range(1, args.max_lag + 1)}
                  for m in ("all", "alpha_survivor")} for p in primes}
    one = {p: {m: [0, 0] for m in ("all", "alpha_survivor")} for p in primes}
    survivor_by_depth = [0] * args.max_r

    for start in starts:
        x, f_before, D = start, 0, 0
        C = E = None
        hits = {p: [] for p in primes}
        alive = []
        for i in range(args.max_r):
            s = v2(x + 1)
            u = (x + 1) >> s
            b = v3(u)
            c = u // pow(3, min(b, f_before))
            for p in primes:
                hits[p].append(c % p == 0)

            if i == 0:
                E = s
                C = pow(3, E)
            else:
                E += s
                C *= pow(3, s)
            y = pow(3, s) * u - 1
            d = v2(y)
            C -= (1 << D) * ((1 << d) - 1) * (1 << E)
            D += d
            alive.append(C >= 0)
            survivor_by_depth[i] += int(C >= 0)
            x = y >> d
            f_before += s

        for p in primes:
            hp = hits[p]
            for i, hit in enumerate(hp):
                one[p]["all"][0] += 1
                one[p]["all"][1] += int(hit)
                if alive[i]:
                    one[p]["alpha_survivor"][0] += 1
                    one[p]["alpha_survivor"][1] += int(hit)
            for lag in range(1, args.max_lag + 1):
                for i in range(args.max_r - lag):
                    j = i + lag
                    a, b = hp[i], hp[j]
                    for mode, admitted in (("all", True), ("alpha_survivor", alive[j])):
                        if not admitted:
                            continue
                        row = counts[p][mode][lag]
                        row[0] += 1
                        row[1] += int(a)
                        row[2] += int(b)
                        row[3] += int(a and b)

    result = {
        "parameters": {k: str(v) if isinstance(v, Path) else v for k, v in vars(args).items()},
        "population": N,
        "survivors_by_depth": survivor_by_depth,
        "primes": {},
    }
    print("[05-A/P5] exact finite conductor mixing census")
    print(f"bounds: odd x in [{lo},{args.max_x}), N={N}, r={args.max_r}, lag<={args.max_lag}")
    for p in primes:
        pp = {}
        for mode in ("all", "alpha_survivor"):
            trials, hits_count = one[p][mode]
            # Exact choice between candidate baselines 1/p and 1/(p-1).
            diff_p_num = abs(hits_count * p - trials)
            diff_p_den = trials * p
            diff_pm1_num = abs(hits_count * (p - 1) - trials)
            diff_pm1_den = trials * (p - 1)
            closer = "1/p" if diff_p_num * diff_pm1_den < diff_pm1_num * diff_p_den else "1/(p-1)"
            rows = []
            for lag, (t, left, right, joint) in counts[p][mode].items():
                ratio = reduced(joint * t, left * right) if left and right else None
                rows.append({"lag": lag, "trials": t, "left_hits": left,
                             "right_hits": right, "joint": joint,
                             "independence_ratio": ratio})
            pp[mode] = {"trials": trials, "hits": hits_count,
                        "frequency": reduced(hits_count, trials),
                        "closer_baseline": closer, "lags": rows}
        result["primes"][str(p)] = pp
        print(f"p={p:3d} all={pp['all']['frequency']} closer={pp['all']['closer_baseline']} "
              f"survivor={pp['alpha_survivor']['frequency']} "
              f"closer={pp['alpha_survivor']['closer_baseline']} "
              f"lag1_ratio={pp['alpha_survivor']['lags'][0]['independence_ratio']}")

    args.json_out.write_text(json.dumps(result, indent=2) + "\n")
    assert survivor_by_depth[0] > survivor_by_depth[-1] > 0
    # At least the larger primes should clearly select the 1/p baseline; this
    # anchor detects a swapped conductor predicate without overfitting every p.
    assert sum(result["primes"][str(p)]["all"]["closer_baseline"] == "1/p"
               for p in primes) >= len(primes) - 1
    print("RESULT: PASS (bounded one-point and lag statistics computed exactly)")


if __name__ == "__main__":
    main()
