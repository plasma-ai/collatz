#!/usr/bin/env python3
"""Exact grader spot-checks of three frozen-report witnesses; stdlib only.

These are finite diagnostics, not a new proof or a replacement review.
No supplied program, repository module, runtime receipt, or cached result is
executed or read. All mathematical inputs are in this file.
Run with python3 -I -S grade_checks.py; --control NAME must exit 1.
"""

import sys
from pathlib import Path

_self = Path(__file__).resolve()
_excluded = {Path.cwd().resolve(), *_self.parents}
sys.path[:] = [p for p in sys.path if p and Path(p).resolve() not in _excluded]
sys.dont_write_bytecode = True

import argparse
import json
from fractions import Fraction


class Failure(Exception):
    pass


def require(condition, label):
    if not condition:
        raise Failure(label)


def right_run(a, sigma, shift, start, length):
    if shift < 1 or start < 0 or length < 0:
        return False
    if start + shift + length >= len(a):
        return False
    return (
        all(a[j + shift] == sigma * a[j] for j in range(start, start + length))
        and a[start + length + shift] != sigma * a[start + length]
    )


def endpoint_check(control=False):
    a = (1, 1, 1, -1)
    runs = [
        (k, i, r)
        for k in range(1, len(a))
        for i in range(len(a) - k)
        for r in range(len(a) - k - i)
        if right_run(a, 1, k, i, r)
    ]
    expected = [(1, 0, 2), (1, 1, 1), (1, 2, 0),
                (2, 0, 1), (2, 1, 0), (3, 0, 0)]
    require(runs == expected, "endpoint:literal enumeration")
    require(right_run(a, 1, 1, 1, 2 if control else 1),
            "endpoint:claimed suffix has an actual mismatch")
    return runs


def first_eligible_flip(cursor, first_half_end):
    n = 21
    while True:
        start = (n - 1) * (n + 2) // 2
        end = start + n
        if end > first_half_end:
            return None
        if start >= cursor:
            return (start + end - 1) // 2
        n += 1


def geometry_check(control=False):
    # Length and base-position arithmetic only: no word or copied output slice.
    p, cursor, prior_flip = 64, 64, None
    rows = []
    while p < 10000:
        length = (p + 1) // 2 + 1
        begin, end = cursor - length, cursor
        rows.append([p, begin, end, prior_flip])
        prior_flip = first_eligible_flip(cursor, cursor + p)
        cursor += 2 * p
        p = 3 * p + length
    require(rows == [
        [64, 31, 64, None], [225, 78, 192, None],
        [789, 246, 642, 240], [2763, 837, 2220, 682],
        [9672, 2909, 7746, 2310],
    ], "geometry:original five stage coordinates")
    tested = rows + ([[0, 10, 30, 15]] if control else [])
    require(all(f is None or not (b <= f < e) for _, b, e, f in tested),
            "geometry:claimed absence of a copied flip")
    return rows


def slack_check(control=False):
    # Closed-form geometric value, rather than cyclic linear equations.
    alpha = Fraction(128, 243)
    head = (1, 1, 1, 1, 1, -1, -1, -1, -1, -1)
    period = (-1, -1, -1, -1, -1)
    value = sum(a * alpha**j for j, a in enumerate(head))
    value += alpha**len(head) * (
        sum(a * alpha**j for j, a in enumerate(period))
        / (1 - alpha**len(period))
    )
    signs = head + period + period
    require(right_run(signs, -1, 5, 0, 5), "slack:sample witness endpoint")
    u, v = value.numerator, value.denominator
    lhs = 115 * 2**35 * 128**5
    rhs = 243**5 * (115 * abs(u) + 243 * abs(v))
    ratio = Fraction(rhs, lhs)
    require(ratio == Fraction(688785372749204574561225,
                              590295810358705651712),
            "slack:exact reported witness ratio")
    upper = 2**10 if control else 2**11
    require(2**10 < ratio < upper, "slack:strict logarithmic bracket")
    require(rhs.bit_length() - lhs.bit_length() == 11,
            "slack:reported bit-length proxy")
    return {"ratio": str(ratio), "strict_log2_bracket": [10, 11], "proxy": 11}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--control", choices=("endpoint", "copied_flip", "slack"))
    args = parser.parse_args()
    if args.control:
        funcs = {"endpoint": endpoint_check, "copied_flip": geometry_check,
                 "slack": slack_check}
        funcs[args.control](True)
        print("CONTROL ACCEPTED unexpectedly")
        return 0
    print(json.dumps({"endpoint": endpoint_check(), "geometry": geometry_check(),
                      "slack": slack_check()}, indent=2))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Failure as exc:
        print(f"FAILED: {exc}", file=sys.stderr)
        raise SystemExit(1)
