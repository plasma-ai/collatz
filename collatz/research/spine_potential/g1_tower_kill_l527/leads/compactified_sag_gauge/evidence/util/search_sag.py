#!/usr/bin/env python3
"""Bounded exact/local search for a theta -> 1 sag-gauge family."""

from __future__ import annotations

import argparse
import heapq
import json
import math
import time
from pathlib import Path


def T(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def v2(n: int) -> int:
    return (n & -n).bit_length() - 1


def log2_int(n: int) -> float:
    """~53-bit relative evaluation without converting the whole int."""
    k = n.bit_length() - 1
    if k <= 52:
        return math.log2(n)
    top = n >> (k - 52)
    return (k - 52) + math.log2(top)


def theta_approx(q: int, x_exit_plus_1: int) -> float:
    return q / (3.0 * log2_int(x_exit_plus_1) + 3.0)


def theta_ge(q: int, x_exit_plus_1: int, a: int, b: int) -> bool:
    """Exact test q/(3log2 X+3) >= a/b."""
    exponent = b * q - 3 * a
    if exponent < 0:
        return False
    # Equivalent to X^(3a) <= 2^(bq-3a).
    return pow(x_exit_plus_1, 3 * a) <= (1 << exponent)


def actual_initial_data(x0: int, cap: int) -> dict:
    xs = [x0]
    x = x0
    while x != 1 and len(xs) < cap:
        x = T(x)
        xs.append(x)
    if x != 1:
        return {"converged": False, "steps": len(xs) - 1}
    # Tail through the 1 <-> 2 cycle so all future suffix scores are present.
    for _ in range(32):
        x = T(x)
        xs.append(x)
    d = v2(xs[0] + 1)
    e = d
    if e >= len(xs):
        return {"converged": True, "steps": len(xs) - 33, "malformed": True}
    q = max(0, max(3 * v2(xs[j] + 1) - 2 * (j - e) for j in range(e + 1, len(xs))))
    b0 = 3 * d
    suffix_max = max(3 * v2(xs[j] + 1) - 2 * j for j in range(len(xs)))
    pd = b0 == suffix_max
    return {
        "converged": True,
        "steps": len(xs) - 33,
        "depth": d,
        "Q_actual": q,
        "pd_initial": pd,
        "theta_actual": theta_approx(q, xs[e] + 1),
    }


def compact_candidate(
    d: int,
    dp: int,
    m: int,
    mp: int,
    q: int,
    x_exit_plus_1: int,
    theta: float,
) -> dict:
    return {
        "d": d,
        "d_prime": dp,
        "Q_scheduled": q,
        "m_bits": m.bit_length(),
        "m_prime_bits": mp.bit_length(),
        "x_exit_plus_1_bits": x_exit_plus_1.bit_length(),
        "theta_local": theta,
        "thresholds": {
            "1/2": theta_ge(q, x_exit_plus_1, 1, 2),
            "3/4": theta_ge(q, x_exit_plus_1, 3, 4),
            "7/8": theta_ge(q, x_exit_plus_1, 7, 8),
            "15/16": theta_ge(q, x_exit_plus_1, 15, 16),
        },
        # Decimal strings preserve the exact locally realizing banks without
        # bloating the summary JSON for huge candidates.
        "m_sha": __import__("hashlib").sha256(str(m).encode()).hexdigest(),
        "m_prime_sha": __import__("hashlib").sha256(str(mp).encode()).hexdigest(),
        "x0": (1 << d) * m - 1,
    }


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--d-min", type=int, required=True)
    ap.add_argument("--d-max", type=int, required=True)
    ap.add_argument("--top-k", type=int, required=True)
    ap.add_argument("--actual-orbit-top", type=int, required=True)
    ap.add_argument("--orbit-cap", type=int, required=True)
    ap.add_argument("--timeout-seconds", type=float, required=True)
    ap.add_argument("--json-out", type=Path, required=True)
    args = ap.parse_args()
    assert 2 <= args.d_min <= args.d_max
    deadline = time.monotonic() + args.timeout_seconds

    heap: list[tuple[float, int, tuple]] = []
    serial = 0
    pairs = 0
    timed_out = False
    thresholds = {"1/2": 0, "3/4": 0, "7/8": 0, "15/16": 0}
    bins: dict[int, dict] = {}
    largest_d_completed: int | None = None

    for d in range(args.d_min, args.d_max + 1):
        if time.monotonic() >= deadline:
            timed_out = True
            break
        modulus = 3**d
        lo = d + 1
        hi = (5 * d + 2) // 3
        if lo > hi:
            continue
        inv2 = pow(2, -1, modulus)
        rho = pow(pow(2, lo + 1, modulus), -1, modulus)
        for dp in range(lo, hi + 1):
            if pairs % 4096 == 0 and time.monotonic() >= deadline:
                timed_out = True
                break
            if dp > lo:
                rho = (rho * inv2) % modulus
            mp = rho if rho & 1 else rho + modulus
            numerator = (1 << (dp + 1)) * mp - 1
            assert numerator % modulus == 0
            m = numerator // modulus
            assert m > 0 and (m & 1) and (mp & 1)
            x_exit_plus_1 = modulus * m
            q = 3 * dp - 2
            h = -(-q // 5)
            assert d >= h
            theta = theta_approx(q, x_exit_plus_1)
            exact_flags = (
                theta_ge(q, x_exit_plus_1, 1, 2),
                theta_ge(q, x_exit_plus_1, 3, 4),
                theta_ge(q, x_exit_plus_1, 7, 8),
                theta_ge(q, x_exit_plus_1, 15, 16),
            )
            for key, flag in zip(thresholds, exact_flags):
                thresholds[key] += int(flag)
            bin_id = d.bit_length() - 1
            old = bins.get(bin_id)
            if old is None or theta > old["theta_local"]:
                bins[bin_id] = {
                    "d_range": [1 << bin_id, (1 << (bin_id + 1)) - 1],
                    "d": d,
                    "d_prime": dp,
                    "theta_local": theta,
                    "m_bits": m.bit_length(),
                    "m_prime_bits": mp.bit_length(),
                }
            payload = (d, dp, m, mp, q, x_exit_plus_1, theta)
            if len(heap) < args.top_k:
                heapq.heappush(heap, (theta, serial, payload))
            elif theta > heap[0][0]:
                heapq.heapreplace(heap, (theta, serial, payload))
            serial += 1
            pairs += 1
        if timed_out:
            break
        largest_d_completed = d

    ranked_raw = sorted(heap, reverse=True)
    candidates = [compact_candidate(*payload) for _, _, payload in ranked_raw]
    actual_checked = 0
    for candidate in candidates[: args.actual_orbit_top]:
        if time.monotonic() >= deadline:
            timed_out = True
            break
        x0 = candidate.pop("x0")
        candidate["x0_bits"] = x0.bit_length()
        candidate["x0_sha"] = __import__("hashlib").sha256(str(x0).encode()).hexdigest()
        candidate["actual_orbit"] = actual_initial_data(x0, args.orbit_cap)
        actual_checked += 1
    # Do not leave raw x0 values for candidates outside the actual-orbit set.
    for candidate in candidates[actual_checked:]:
        x0 = candidate.pop("x0")
        candidate["x0_bits"] = x0.bit_length()
        candidate["x0_sha"] = __import__("hashlib").sha256(str(x0).encode()).hexdigest()

    result = {
        "parameters": vars(args) | {"json_out": str(args.json_out)},
        "search_scope": "exhaustive in (d,d') until timeout; least odd local realizer",
        "pairs_tested": pairs,
        "largest_d_completed": largest_d_completed,
        "timed_out": timed_out,
        "exact_threshold_counts": thresholds,
        "dyadic_bin_maxima": [bins[k] for k in sorted(bins)],
        "top_candidates": candidates,
        "actual_orbits_checked": actual_checked,
    }
    args.json_out.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(
        json.dumps(
            {
                "pairs_tested": pairs,
                "largest_d_completed": result["largest_d_completed"],
                "timed_out": timed_out,
                "exact_threshold_counts": thresholds,
                "dyadic_bin_maxima": result["dyadic_bin_maxima"],
                "top_theta": candidates[0]["theta_local"] if candidates else None,
                "top_actual_orbits": [
                    {
                        "d": c["d"],
                        "d_prime": c["d_prime"],
                        "theta_local": c["theta_local"],
                        "m_bits": c["m_bits"],
                        "m_prime_bits": c["m_prime_bits"],
                        "actual_orbit": c.get("actual_orbit"),
                    }
                    for c in candidates[:actual_checked]
                ],
                "json_out": str(args.json_out),
            },
            indent=2,
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
