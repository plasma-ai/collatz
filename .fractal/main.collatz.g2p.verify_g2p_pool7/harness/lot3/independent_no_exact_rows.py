#!/usr/bin/env python3
"""Independent check of the frozen table's four `need no exact decision` rows.

Enumeration and arithmetic primitives come from ``independent_t7_cover``.
Unlike the author's boundary driver, the order of B=2^S is obtained directly
from ord_M(2)/gcd(ord_M(2),S), and every non-(T7) finite-r pair is checked
forward against the cardinality inequality.  No exact-walk code is present, so
an asserted zero-exact row cannot pass by silently running the author's branch.
"""

from __future__ import annotations

import argparse
import sys
from math import gcd, lcm
from typing import Optional

import independent_t7_cover as t7


EXPECTED = {
    27: (1_914, 1_914, 0),
    28: (59_587, 59_587, 0),
    29: (1_523_320, 1_523_320, 0),
    31: (456_064, 456_064, 0),
}


def threshold_r0(M: int, delta: int, S: int, omega: int) -> int:
    a = t7.v3(omega)
    sigma = t7.v3(S)
    r = 1 + sigma + a
    while (1 << (delta * S)) * (M * 3**r) ** delta >= (
        omega * 3 ** (r - 1 - sigma - a)
    ) ** S:
        r += 1
    return r


def cardinality_bound(q: int, delta: int, S: int) -> int:
    best: Optional[int] = None
    k = 1
    while True:
        modulus = 1 << (k * S)
        candidate = (1 << (k * delta)) * ((q + modulus - 1) // modulus)
        best = candidate if best is None else min(best, candidate)
        if modulus >= q:
            assert best is not None
            return best
        k += 1


def row(L: int) -> tuple[int, int, int]:
    finite = criterion = exact_needed = 0
    layer_factor: dict[tuple[int, int], dict[int, int]] = {}
    for bits in t7.primitive_binary_necklaces(L):
        K = sum(bits)
        delta = L + K
        S = 2 * L + K
        if 3**delta <= 1 << S:
            continue
        got_delta, got_S, C, F, forced = t7.explicit_data(bits)
        assert (got_delta, got_S) == (delta, S)
        key = (delta, S)
        if key not in layer_factor:
            layer_factor[key] = t7.factor_dict(F)
        M = F // gcd(C, F)
        fM = t7.divisorial_factor(M, layer_factor[key])
        ord_m_2 = t7.cached_order_2(M, fM)
        if t7.phase_covers_all_r(forced, S, ord_m_2):
            continue

        # Direct cyclic-group identity ord(x^S)=ord(x)/gcd(ord(x),S).
        omega = ord_m_2 // gcd(ord_m_2, S)
        assert pow(1 << S, omega, M) == 1
        r0 = threshold_r0(M, delta, S, omega)
        finite += r0
        for r in range(r0):
            q = M * 3**r
            if r == 0:
                order_q_B = omega
            else:
                e = 2 * 3 ** (r - 1)
                order_q_B = lcm(omega, e // gcd(e, S))
            if cardinality_bound(q, delta, S) < order_q_B:
                criterion += 1
            else:
                exact_needed += 1
    return finite, criterion, exact_needed


def main(argv: Optional[list[str]] = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--periods",
        required=True,
        help="comma-separated subset of 27,28,29,31",
    )
    parser.add_argument("--mutate-zero", action="store_true")
    args = parser.parse_args(argv)
    try:
        periods = tuple(int(x) for x in args.periods.split(","))
    except ValueError:
        parser.error("--periods must be comma-separated integers")
    if not periods or len(set(periods)) != len(periods) or any(L not in EXPECTED for L in periods):
        parser.error("--periods must be a nonempty distinct subset of 27,28,29,31")

    expected = dict(EXPECTED)
    if args.mutate_zero:
        f, c, _ = expected[periods[0]]
        expected[periods[0]] = (f, c, 1)
    try:
        for L in periods:
            got = row(L)
            assert got == expected[L], f"L={L}: got={got}, frozen={expected[L]}"
            print(
                f"PASS independent no-exact L={L}: finite_r={got[0]} "
                f"criterion={got[1]} exact_needed={got[2]}"
            )
        print(
            "PASS method split: direct ord(2^S) identity and forward T3 "
            "checks only; no exact-walk implementation exists in this leg"
        )
        return 0
    except AssertionError as exc:
        print(f"FAIL independent no-exact tooth: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
