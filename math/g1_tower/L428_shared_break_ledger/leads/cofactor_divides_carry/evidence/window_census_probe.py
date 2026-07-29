#!/usr/bin/env python3
"""Bounded exact probe of the schedule-local compounded-carry law.

Tier-0 formulation under test.  For an anchor stream

    m_{i+1} 2^(d_{i+1}+g_i) = 3^d_i m_i + (2^g_i-1),

and every window i,...,i+r-1, define

    D = sum d_j,  A = sum(d_{j+1}+g_j),
    C_0 = 0,
    C_{t+1} = 3^d_{i+t} C_t + 2^A_t (2^g_{i+t}-1).

Then m_{i+r} 2^A = 3^D m_i + C_r, C_r > 0, and
gcd(m_i,m_{i+r}) divides C_r.  The exact schedule-size test used here is

    C_r <= 2^8 3^D 2^A.

The script also identifies consecutive positive-clearance pd-anchor windows
("financed windows"), verifies the first-attainer identity there, and measures
the largest prime recurring in the endpoint mantissas against C_r.  These
measurements are evidence only on the explicitly bounded domain.

All pass/fail decisions use integers.  Floats appear only in descriptive
summary fields.  Standard library only.
"""

from __future__ import annotations

import argparse
import json
import math
from functools import lru_cache
from math import gcd
from pathlib import Path


def v2(n: int) -> int:
    if n <= 0:
        raise ValueError("v2 expects a positive integer")
    return (n & -n).bit_length() - 1


def anchor_stream(seed: int, hop_cap: int) -> tuple[list[dict[str, int]], bool]:
    """Return anchors through first 1, or a bounded prefix if hop_cap fires."""
    x = seed
    while x % 2 == 0:
        x //= 2
    anchors: list[dict[str, int]] = []
    clock = 0
    capped = False
    for _ in range(hop_cap + 1):
        d = v2(x + 1)
        m = (x + 1) >> d
        anchors.append({"x": x, "d": d, "m": m, "clock": clock})
        if x == 1:
            break
        even_exit = 3**d * m - 1
        g = v2(even_exit)
        anchors[-1]["g"] = g
        clock += d + g
        x = even_exit >> g
    else:
        capped = True
    if anchors[-1]["x"] != 1:
        capped = True
    return anchors, capped


def window_data(anchors: list[dict[str, int]], i: int, j: int) -> dict[str, int]:
    """Exact telescope on anchor indices i < j."""
    D = A = C = 0
    terms: list[int] = []
    for k in range(i, j):
        d = anchors[k]["d"]
        g = anchors[k]["g"]
        alpha = anchors[k + 1]["d"] + g
        # Updating this way is the exact unrolling of the hop identities.
        C = 3**d * C + 2**A * (2**g - 1)
        D += d
        A += alpha
    # Independent explicit-sum regeneration, used as a check.
    for k in range(i, j):
        d_after = sum(anchors[t]["d"] for t in range(k + 1, j))
        a_before = sum(
            anchors[t + 1]["d"] + anchors[t]["g"] for t in range(i, k)
        )
        terms.append(3**d_after * 2**a_before * (2 ** anchors[k]["g"] - 1))
    return {
        "D": D,
        "A": A,
        "C": C,
        "C_sum": sum(terms),
        "drop_first": C - terms[0],
        "drop_last": C - terms[-1],
    }


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    small = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
    for p in small:
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        s += 1
        d //= 2
    # Deterministic for n < 2^64; the fallback bases remain a strong
    # deterministic check on the modest endpoint gcds in this bounded run.
    bases = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)
    for a in bases:
        if a % n == 0:
            continue
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def pollard_rho(n: int) -> int:
    if n % 2 == 0:
        return 2
    if n % 3 == 0:
        return 3
    for c in range(1, 64):
        x = y = 2
        d = 1
        for _ in range(200_000):
            x = (x * x + c) % n
            y = (y * y + c) % n
            y = (y * y + c) % n
            d = gcd(abs(x - y), n)
            if d != 1:
                break
        if 1 < d < n:
            return d
    raise RuntimeError(f"deterministic Pollard-rho cap hit for {n}")


@lru_cache(maxsize=None)
def largest_prime_factor(n: int) -> int:
    if n < 2:
        return 1
    if is_prime(n):
        return n
    d = pollard_rho(n)
    return max(largest_prime_factor(d), largest_prime_factor(n // d))


def percentile(values: list[int], q: float) -> int | None:
    if not values:
        return None
    xs = sorted(values)
    return xs[min(len(xs) - 1, int(q * (len(xs) - 1)))]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed-max", type=int, required=True)
    ap.add_argument("--hop-cap", type=int, required=True)
    ap.add_argument("--window-max", type=int, required=True)
    ap.add_argument("--output", type=Path, required=True)
    args = ap.parse_args()
    if min(args.seed_max, args.hop_cap, args.window_max) < 1:
        raise SystemExit("all bounds must be positive")

    selected = [27, 703, 26623, 2**20 - 1, 908577341]
    seeds = sorted(set(range(1, args.seed_max + 1)).union(selected))
    checks = {
        "hop_identity": True,
        "explicit_sum_matches_recurrence": True,
        "window_identity": True,
        "carry_positive": True,
        "gcd_divides_carry": True,
        "exact_schedule_size_bound": True,
        "first_attainer_on_financed_windows": True,
    }
    controls = {
        "drop_one_term_breaks_identity": False,
        "drop_one_term_breaks_divisibility_somewhere": False,
        "flip_carry_sign_breaks_identity": False,
    }
    counts = {
        "seeds": len(seeds),
        "capped_seeds": 0,
        "anchor_hops": 0,
        "windows": 0,
        "financed_windows": 0,
        "financed_with_recurring_prime": 0,
        "financed_coprime_endpoints": 0,
    }
    failures: list[dict[str, object]] = []
    margins: list[int] = []
    carry_bit_margins: list[int] = []
    top_financed: list[dict[str, object]] = []

    for seed in seeds:
        anchors, capped = anchor_stream(seed, args.hop_cap)
        counts["capped_seeds"] += int(capped)
        if len(anchors) < 2:
            continue
        counts["anchor_hops"] += len(anchors) - 1

        # Hop-level source identity.
        for k in range(len(anchors) - 1):
            d, m, g = anchors[k]["d"], anchors[k]["m"], anchors[k]["g"]
            dp, mp = anchors[k + 1]["d"], anchors[k + 1]["m"]
            if mp * 2 ** (dp + g) != 3**d * m + (2**g - 1):
                checks["hop_identity"] = False
                failures.append({"kind": "hop", "seed": seed, "k": k})

        # Every r <= window_max window: the durable replacement for the
        # survey's ephemeral 8,683-window check.
        for i in range(len(anchors) - 1):
            for j in range(i + 1, min(len(anchors), i + args.window_max + 1)):
                w = window_data(anchors, i, j)
                counts["windows"] += 1
                mi, mj = anchors[i]["m"], anchors[j]["m"]
                lhs = mj * 2 ** w["A"]
                rhs = 3 ** w["D"] * mi + w["C"]
                checks["explicit_sum_matches_recurrence"] &= w["C"] == w["C_sum"]
                checks["window_identity"] &= lhs == rhs
                checks["carry_positive"] &= w["C"] > 0
                checks["gcd_divides_carry"] &= w["C"] % gcd(mi, mj) == 0
                checks["exact_schedule_size_bound"] &= (
                    w["C"] <= 256 * 3 ** w["D"] * 2 ** w["A"]
                )
                controls["drop_one_term_breaks_identity"] |= (
                    lhs != 3 ** w["D"] * mi + w["drop_first"]
                    and lhs != 3 ** w["D"] * mi + w["drop_last"]
                )
                gg = gcd(mi, mj)
                if gg > 1:
                    controls["drop_one_term_breaks_divisibility_somewhere"] |= (
                        w["drop_first"] % gg != 0 or w["drop_last"] % gg != 0
                    )
                controls["flip_carry_sign_breaks_identity"] |= (
                    lhs != 3 ** w["D"] * mi - w["C"]
                )

        # pd is suffix-record positionality on anchor scores.  The final
        # anchor is 1 unless capped; for a capped stream these are prefix
        # classifications and are therefore excluded from financed statistics.
        if capped:
            continue
        scores = [
            3 * a["d"] - 2 * a["clock"]
            for a in anchors
        ]
        suffix = scores[:]
        for k in range(len(suffix) - 2, -1, -1):
            suffix[k] = max(suffix[k], suffix[k + 1])
        pd_indices = [k for k in range(len(anchors)) if scores[k] == suffix[k]]
        qvals: list[int] = []
        for i in range(len(anchors) - 1):
            e = anchors[i]["clock"] + anchors[i]["d"]
            later = [3 * anchors[t]["d"] - 2 * (anchors[t]["clock"] - e)
                     for t in range(i + 1, len(anchors))]
            qvals.append(max([0] + later))

        for i, j in zip(pd_indices, pd_indices[1:]):
            if i >= len(qvals) or qvals[i] <= 0 or j - i > args.window_max:
                continue
            counts["financed_windows"] += 1
            q = qvals[i]
            expected = 3 * anchors[j]["d"] - 2 * (
                anchors[j]["clock"] - (anchors[i]["clock"] + anchors[i]["d"])
            )
            if q != expected:
                checks["first_attainer_on_financed_windows"] = False
                failures.append(
                    {"kind": "first_attainer", "seed": seed, "i": i, "j": j,
                     "Q": q, "expected": expected}
                )
            w = window_data(anchors, i, j)
            gg = gcd(anchors[i]["m"], anchors[j]["m"])
            pmax = largest_prime_factor(gg)
            row = {
                "seed": seed,
                "anchor_window": [i, j],
                "r": j - i,
                "Q": q,
                "gcd": gg,
                "largest_recurring_prime": pmax,
                "carry_bits": w["C"].bit_length(),
                "prime_bits": pmax.bit_length() if pmax > 1 else 0,
                "bit_margin_C_over_p": (
                    w["C"].bit_length() - pmax.bit_length() if pmax > 1 else None
                ),
                "schedule_D": w["D"],
                "schedule_A": w["A"],
            }
            if pmax > 1:
                counts["financed_with_recurring_prime"] += 1
                margin = w["C"].bit_length() - pmax.bit_length()
                margins.append(margin)
                carry_bit_margins.append(
                    math.ceil(w["D"] * math.log2(3) + w["A"] + 8)
                    - pmax.bit_length()
                )
                top_financed.append(row)
            else:
                counts["financed_coprime_endpoints"] += 1

    # A finite prefix at a cap remains usable for local identities, but this
    # run is designed so every enumerated seed closes; expose any cap loudly.
    checks["all_seed_orbits_closed_before_hop_cap"] = counts["capped_seeds"] == 0
    controls_ok = all(controls.values())
    ok = all(checks.values()) and controls_ok

    top_financed.sort(
        key=lambda r: (
            r["bit_margin_C_over_p"] if r["bit_margin_C_over_p"] is not None else -1
        )
    )
    out = {
        "formulation": "window compounded-carry identity/divisibility/positivity "
        "and financed-window recurring-prime margin",
        "bounds": {
            "seed_max": args.seed_max,
            "selected_large_seeds": selected,
            "hop_cap": args.hop_cap,
            "window_max": args.window_max,
        },
        "checks": checks,
        "mutation_controls": controls,
        "counts": counts,
        "financed_margin_statistics": {
            "C_bit_margin_over_largest_recurring_prime": {
                "min": min(margins) if margins else None,
                "p25": percentile(margins, 0.25),
                "median": percentile(margins, 0.5),
                "p75": percentile(margins, 0.75),
                "max": max(margins) if margins else None,
            },
            "advertised_schedule_bound_bit_margin_over_prime": {
                "min": min(carry_bit_margins) if carry_bit_margins else None,
                "median": percentile(carry_bit_margins, 0.5),
                "max": max(carry_bit_margins) if carry_bit_margins else None,
            },
            "closest_to_C_examples": top_financed[:12],
        },
        "failures": failures[:20],
        "all_pass": ok,
    }
    args.output.write_text(json.dumps(out, indent=2, sort_keys=True) + "\n")
    for name, good in checks.items():
        print(f"{'PASS' if good else 'FAIL'} check {name}")
    for name, fired in controls.items():
        print(f"{'PASS' if fired else 'FAIL'} mutation {name}")
    print("COUNTS", json.dumps(counts, sort_keys=True))
    print(
        "MARGIN_BITS",
        json.dumps(out["financed_margin_statistics"], sort_keys=True),
    )
    print("PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
