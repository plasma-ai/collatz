#!/usr/bin/env python3
"""Exact finite certificate for the width-2.02 anchor-tube language.

For a word d_i in {1,2}, q_t=(log_2(3)-1)sum_{i<=t}d_i-t.
A word is W-legal when osc(q_0,...,q_L)<W.  All comparisons are exact:
a*log_2(3)-b < p/q is reduced to 3^(q*a) < 2^(q*b+p),
with signs normalized first.  The dynamic program aggregates words by
(current count of 2s, locations of the running minimum and maximum).
"""
from __future__ import annotations

import argparse
import itertools
import json
import math
import sys
import time
from collections import defaultdict
from functools import lru_cache
from pathlib import Path


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser()
    p.add_argument("--max-length", type=int, required=True)
    p.add_argument("--max-seconds", type=float, required=True)
    p.add_argument("--brute-length", type=int, default=18)
    p.add_argument("--width-num", type=int, default=101)
    p.add_argument("--width-den", type=int, default=50)
    p.add_argument("--entropy-num", type=int, default=4)
    p.add_argument("--entropy-den", type=int, default=5)
    p.add_argument("--output", type=Path, required=True)
    p.add_argument("--trace", type=Path, required=True)
    p.add_argument("--mutation", choices=("none", "count", "bound"), default="none")
    p.add_argument("--check-length", type=int)
    return p.parse_args()


@lru_cache(maxsize=None)
def bit_length_three_power(exponent: int) -> int:
    """Exact bit length of 3**exponent; exponent is nonnegative."""
    if exponent < 0:
        raise ValueError(exponent)
    return pow(3, exponent).bit_length()


def sign_a_log2_3_minus_b(a: int, b: int) -> int:
    """Exact sign of a*log_2(3)-b, returned as -1, 0, +1."""
    if a == 0:
        return (0 > b) - (0 < b)  # sign(-b)
    if a < 0:
        return -sign_a_log2_3_minus_b(-a, -b)
    # a > 0.  If b <= 0, positivity is immediate.
    if b <= 0:
        return 1
    # 3**a is never 2**b for positive a,b.  An integer x satisfies
    # x < 2**b iff bit_length(x) <= b.
    return -1 if bit_length_three_power(a) <= b else 1


def point(t: int, k: int) -> tuple[int, int]:
    """Return (A,B) with q(t,k)=A*log_2(3)-B; k=# symbols equal to 2."""
    return t + k, 2 * t + k


def cmp_point(t1: int, k1: int, t2: int, k2: int) -> int:
    a1, b1 = point(t1, k1)
    a2, b2 = point(t2, k2)
    return sign_a_log2_3_minus_b(a1 - a2, b1 - b2)


def range_below_width(
    min_t: int,
    min_k: int,
    max_t: int,
    max_k: int,
    width_num: int,
    width_den: int,
) -> bool:
    """Exact test q(max)-q(min) < width_num/width_den."""
    amax, bmax = point(max_t, max_k)
    amin, bmin = point(min_t, min_k)
    # width_den*((amax-amin)log2(3)-(bmax-bmin))-width_num < 0.
    a = width_den * (amax - amin)
    b = width_den * (bmax - bmin) + width_num
    return sign_a_log2_3_minus_b(a, b) < 0


def legal_by_brute(bits: tuple[int, ...], width_num: int, width_den: int) -> bool:
    t = k = 0
    min_t = min_k = max_t = max_k = 0
    for bit in bits:
        t += 1
        k += bit
        if cmp_point(t, k, min_t, min_k) < 0:
            min_t, min_k = t, k
        if cmp_point(t, k, max_t, max_k) > 0:
            max_t, max_k = t, k
        if not range_below_width(min_t, min_k, max_t, max_k, width_num, width_den):
            return False
    return True


def brute_count(length: int, width_num: int, width_den: int) -> int:
    return sum(
        legal_by_brute(bits, width_num, width_den)
        for bits in itertools.product((0, 1), repeat=length)
    )


def main() -> int:
    args = parse_args()
    if args.max_length <= 0 or args.max_length > 5000:
        raise SystemExit("invalid --max-length")
    if args.max_seconds <= 0:
        raise SystemExit("invalid --max-seconds")
    if args.width_num <= 0 or args.width_den <= 0:
        raise SystemExit("invalid width")
    if not (0 < args.entropy_num < args.entropy_den):
        raise SystemExit("invalid entropy exponent")
    if args.check_length is not None and not (1 <= args.check_length <= args.max_length):
        raise SystemExit("--check-length outside declared range")

    started = time.monotonic()
    # state: (current k, min_t,min_k,max_t,max_k) -> number of words
    states: dict[tuple[int, int, int, int, int], int] = {(0, 0, 0, 0, 0): 1}
    trace_rows: list[dict[str, object]] = []
    certificate = None
    brute_verified_through = 0
    selected_count = None

    for t in range(args.max_length):
        if time.monotonic() - started > args.max_seconds:
            payload = {
                "status": "timeout",
                "last_completed_length": t,
                "max_length": args.max_length,
                "max_seconds": args.max_seconds,
            }
            args.output.write_text(json.dumps(payload, indent=2) + "\n")
            print(json.dumps(payload, sort_keys=True))
            return 124

        nt = t + 1
        new: defaultdict[tuple[int, int, int, int, int], int] = defaultdict(int)
        for (k, min_t, min_k, max_t, max_k), multiplicity in states.items():
            for bit in (0, 1):
                nk = k + bit
                nmin_t, nmin_k = min_t, min_k
                nmax_t, nmax_k = max_t, max_k
                if cmp_point(nt, nk, min_t, min_k) < 0:
                    nmin_t, nmin_k = nt, nk
                if cmp_point(nt, nk, max_t, max_k) > 0:
                    nmax_t, nmax_k = nt, nk
                if range_below_width(
                    nmin_t, nmin_k, nmax_t, nmax_k,
                    args.width_num, args.width_den,
                ):
                    new[(nk, nmin_t, nmin_k, nmax_t, nmax_k)] += multiplicity
        states = dict(new)
        count = sum(states.values())

        brute = None
        if nt <= args.brute_length:
            brute = brute_count(nt, args.width_num, args.width_den)
            expected = count + 1 if (args.mutation == "count" and nt == args.brute_length) else count
            if brute != expected:
                print(
                    f"CHECK_FAIL count mutation_or_mismatch L={nt} "
                    f"brute={brute} expected={expected}",
                    file=sys.stderr,
                )
                return 3
            brute_verified_through = nt

        cert_holds = (
            nt % args.entropy_den == 0
            and pow(count, args.entropy_den)
            < (1 << (args.entropy_num * nt))
        )
        if args.mutation == "bound" and args.check_length == nt:
            # Falsify the asserted exponent by lowering its numerator by one.
            mutated_holds = pow(count, args.entropy_den) < (
                1 << ((args.entropy_num - 1) * nt)
            )
            if not mutated_holds:
                print(
                    f"CHECK_FAIL bound mutation detected L={nt}: "
                    f"A_L^{args.entropy_den} is not < "
                    f"2^({args.entropy_num - 1}L)",
                    file=sys.stderr,
                )
                return 4
            print("MUTATION_UNDETECTED", file=sys.stderr)
            return 5

        row = {
            "length": nt,
            "legal_words": count,
            "dp_states": len(states),
            "log2_count_over_length": math.log2(count) / nt,
            "brute_count": brute,
            "entropy_certificate": cert_holds,
        }
        trace_rows.append(row)
        if nt <= 25 or nt % 10 == 0 or cert_holds:
            print(
                f"L={nt} A={count} states={len(states)} "
                f"rate={row['log2_count_over_length']:.12f} "
                f"brute={brute if brute is not None else '-'} cert={cert_holds}"
            )
        if args.check_length == nt:
            selected_count = count
            break
        if cert_holds and args.check_length is None:
            certificate = row
            break

    if args.check_length is not None and selected_count is None:
        raise AssertionError("declared check length not reached")
    if args.check_length is None and certificate is None:
        payload = {
            "status": "no_certificate",
            "last_completed_length": trace_rows[-1]["length"] if trace_rows else 0,
            "max_length": args.max_length,
            "max_seconds": args.max_seconds,
            "brute_verified_through": brute_verified_through,
            "width": [args.width_num, args.width_den],
            "entropy_exponent": [args.entropy_num, args.entropy_den],
        }
        args.trace.write_text(json.dumps(trace_rows, indent=2) + "\n")
        args.output.write_text(json.dumps(payload, indent=2) + "\n")
        print(json.dumps(payload, sort_keys=True))
        return 2

    payload = {
        "status": "pass",
        "comparison_model": "exact integer powers via bit_length(3^a) vs 2^b",
        "width": [args.width_num, args.width_den],
        "entropy_exponent": [args.entropy_num, args.entropy_den],
        "brute_verified_through": brute_verified_through,
        "certificate": certificate,
        "checked_length": args.check_length,
        "checked_count": selected_count,
        "max_length": args.max_length,
        "max_seconds": args.max_seconds,
        "elapsed_seconds": time.monotonic() - started,
        "mutation": args.mutation,
    }
    args.trace.write_text(json.dumps(trace_rows, indent=2) + "\n")
    args.output.write_text(json.dumps(payload, indent=2) + "\n")
    print(json.dumps(payload, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
