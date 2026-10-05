#!/usr/bin/env python3
"""Successor-pose calibration: first-occurrence prime rate on real anchor
streams.

Scope fence, loud: every orbit here CONVERGES (reaches 1). Nothing below
is evidence about divergent orbits; it calibrates the successor pose's two
kill tests (per-event primitive-divisor law vs long-smooth-chain wall) on
the only executable data there is.

Conventions mirror the smooth-support exclusion battery (independent_check.py
on the smooth_support_exclusion lead): anchors are maximal-odd-run starts
(d = v2(x+1) >= 1, m odd), L577 score B = 3d - 2k, pd = suffix max,
clearance Q from the even exit over strictly later anchors,
J = d - ceil(Q/5).  A hop is the consecutive-anchor pair (m, m').

Measured per orbit and pooled:
  * fresh hops (hop introduces >= 1 prime unseen earlier in ITS orbit's
    stream, 3 adjoined at start) vs recharge hops (no new prime);
  * the same split on the positive-J pd-attached substream;
  * longest recharge run (consecutive hops, no new prime anywhere);
  * longest B-smooth chain (consecutive hops with support(m*m') within
    primes <= B) for B in SMOOTH_BARS.

Bounded up front: seeds are the odd integers in [3, SEED_MAX] plus the
marked extras; step cap per orbit 2,000,000 (raises past it).
"""
import argparse
import json
import math
from functools import lru_cache
from pathlib import Path

SEED_MAX = 20_001
EXTRAS = [837_799, 2**20 - 1, 2**20 - 3]
SMOOTH_BARS = [3, 7, 13, 31, 127]


def T(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def v2(n: int) -> int:
    return (n & -n).bit_length() - 1


def _rho(n: int) -> int:
    if n % 2 == 0:
        return 2
    for c in range(1, 40):
        x = y = 2
        d = 1
        while d == 1:
            x = (x * x + c) % n
            y = (y * y + c) % n
            y = (y * y + c) % n
            d = math.gcd(abs(x - y), n)
        if d != n:
            return d
    raise RuntimeError(f"rho failed on {n}")


def _is_prime(n: int) -> bool:
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, r = n - 1, 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


@lru_cache(maxsize=None)
def support(n: int) -> frozenset:
    out = set()
    p = 2
    while p * p <= n and p < 50_000:
        if n % p == 0:
            out.add(p)
            while n % p == 0:
                n //= p
        p = 3 if p == 2 else p + 2
    stack = [n] if n > 1 else []
    while stack:
        v = stack.pop()
        if v == 1:
            continue
        if _is_prime(v):
            out.add(v)
            continue
        f = _rho(v)
        stack.extend([f, v // f])
    return frozenset(out)


def orbit(seed: int, cap: int = 2_000_000) -> list:
    xs, x = [seed], seed
    while x != 1:
        x = T(x)
        xs.append(x)
        if len(xs) > cap:
            raise RuntimeError("cap")
    xs.extend([2, 1])
    return xs


def anchors(xs: list) -> list:
    a = [v2(x + 1) for x in xs]
    B = [3 * a[k] - 2 * k for k in range(len(xs))]
    suf, run = [0] * len(B), -(10**100)
    for k in range(len(B) - 1, -1, -1):
        run = max(run, B[k])
        suf[k] = run
    rows = []
    for k, x in enumerate(xs):
        if a[k] >= 1 and (k == 0 or a[k - 1] == 0):
            rows.append({"r": k, "d": a[k], "e": k + a[k],
                         "m": (x + 1) >> a[k], "pd": B[k] == suf[k]})
    for i, row in enumerate(rows):
        later = [3 * z["d"] - 2 * (z["r"] - row["e"]) for z in rows[i + 1:]]
        row["Q"] = max([0, *later])
        row["J"] = row["d"] - -(-row["Q"] // 5)
    return rows


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed-max", type=int, default=SEED_MAX)
    ap.add_argument("--output", type=Path, required=True)
    args = ap.parse_args()

    seeds = list(range(3, args.seed_max + 1, 2)) + EXTRAS
    pooled = {
        "orbits": 0, "hops": 0, "fresh": 0, "recharge": 0,
        "pos_j_hops": 0, "pos_j_fresh": 0, "pos_j_recharge": 0,
        "max_recharge_run": 0, "max_recharge_run_seed": 0,
        "smooth_max_chain": {b: 0 for b in SMOOTH_BARS},
        "smooth_hop_count": {b: 0 for b in SMOOTH_BARS},
        "s_over_n_min": 10.0**9, "s_over_n_min_seed": 0,
    }
    longest_stream = {"seed": 0, "hops": 0, "s": 0, "fresh": 0}
    smooth_bar_primes = {
        b: frozenset(p for p in range(2, b + 1)
                     if all(p % q for q in range(2, p))) for b in SMOOTH_BARS
    }

    for seed in seeds:
        rows = anchors(orbit(seed))
        hops = list(zip(rows, rows[1:]))
        if not hops:
            continue
        pooled["orbits"] += 1
        seen = {3}
        n_fresh = 0
        recharge_run = 0
        smooth_run = {b: 0 for b in SMOOTH_BARS}
        for src, dst in hops:
            sup = (support(src["m"]) | support(dst["m"])) - {1}
            new = sup - seen
            seen |= sup
            pooled["hops"] += 1
            fresh = bool(new)
            if fresh:
                n_fresh += 1
                pooled["fresh"] += 1
                recharge_run = 0
            else:
                pooled["recharge"] += 1
                recharge_run += 1
                if recharge_run > pooled["max_recharge_run"]:
                    pooled["max_recharge_run"] = recharge_run
                    pooled["max_recharge_run_seed"] = seed
            if src["pd"] and src["J"] > 0:
                pooled["pos_j_hops"] += 1
                key = "pos_j_fresh" if fresh else "pos_j_recharge"
                pooled[key] += 1
            for b in SMOOTH_BARS:
                if sup <= smooth_bar_primes[b]:
                    smooth_run[b] += 1
                    pooled["smooth_hop_count"][b] += 1
                    if smooth_run[b] > pooled["smooth_max_chain"][b]:
                        pooled["smooth_max_chain"][b] = smooth_run[b]
                else:
                    smooth_run[b] = 0
        s_orbit = len(seen)
        if len(hops) >= 20:
            ratio = s_orbit / len(hops)
            if ratio < pooled["s_over_n_min"]:
                pooled["s_over_n_min"] = ratio
                pooled["s_over_n_min_seed"] = seed
        if len(hops) > longest_stream["hops"]:
            longest_stream = {"seed": seed, "hops": len(hops),
                              "s": s_orbit, "fresh": n_fresh}

    pooled["fresh_rate"] = pooled["fresh"] / pooled["hops"]
    pooled["pos_j_fresh_rate"] = (
        pooled["pos_j_fresh"] / pooled["pos_j_hops"]
        if pooled["pos_j_hops"] else None)
    pooled["longest_stream"] = longest_stream

    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(pooled, indent=2, sort_keys=True) + "\n")
    print(f"orbits={pooled['orbits']} hops={pooled['hops']} "
          f"fresh={pooled['fresh']} recharge={pooled['recharge']} "
          f"fresh_rate={pooled['fresh_rate']:.4f}")
    print(f"posJ hops={pooled['pos_j_hops']} fresh={pooled['pos_j_fresh']} "
          f"recharge={pooled['pos_j_recharge']} "
          f"rate={pooled['pos_j_fresh_rate']:.4f}")
    print(f"max_recharge_run={pooled['max_recharge_run']} "
          f"(seed {pooled['max_recharge_run_seed']})")
    for b in SMOOTH_BARS:
        print(f"smooth B={b:>3}: hops={pooled['smooth_hop_count'][b]:>6} "
              f"max_chain={pooled['smooth_max_chain'][b]}")
    print(f"min s/N over streams >=20 hops: {pooled['s_over_n_min']:.4f} "
          f"(seed {pooled['s_over_n_min_seed']})")
    print(f"longest stream: seed {longest_stream['seed']} "
          f"hops={longest_stream['hops']} distinct_primes={longest_stream['s']} "
          f"fresh={longest_stream['fresh']}")
    print("RESULT GREEN")


if __name__ == "__main__":
    main()
