"""Certified rational enclosures for gamma, h_0, and c_*.

Natural logarithms are enclosed by the positive atanh series

  log x = 2 sum_{n>=0} z^(2n+1)/(2n+1), z=(x-1)/(x+1),

with the omitted tail bounded geometrically.  Pass/fail comparisons use
Fraction only.  Decimal strings are rendering only.
"""

from __future__ import annotations

import argparse
import json
from decimal import Decimal, getcontext
from fractions import Fraction
from pathlib import Path


Interval = tuple[Fraction, Fraction]


def log_ge_one(x: Fraction, terms: int) -> Interval:
    assert x >= 1
    if x == 1:
        return Fraction(0), Fraction(0)
    z = (x - 1) / (x + 1)
    partial = Fraction(0)
    power = z
    for n in range(terms):
        partial += 2 * power / (2 * n + 1)
        power *= z * z
    # Every later denominator is at least 2*terms+1.
    tail = 2 * power / ((2 * terms + 1) * (1 - z * z))
    return partial, partial + tail


def log_positive(x: Fraction, terms: int) -> Interval:
    assert x > 0
    if x >= 1:
        return log_ge_one(x, terms)
    lo, hi = log_ge_one(1 / x, terms)
    return -hi, -lo


def entropy_at(g: Fraction, terms: int, ln2: Interval) -> Interval:
    assert Fraction(1, 2) < g < 1
    lg = log_positive(g, terms)
    lq = log_positive(1 - g, terms)
    # Both log intervals are negative.
    num_lo = -g * lg[1] - (1 - g) * lq[1]
    num_hi = -g * lg[0] - (1 - g) * lq[0]
    return num_lo / ln2[1], num_hi / ln2[0]


def dec(x: Fraction, digits: int = 50) -> str:
    getcontext().prec = digits
    return str(Decimal(x.numerator) / Decimal(x.denominator))


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--terms", type=int, default=120)
    ap.add_argument("--output", type=Path, required=True)
    args = ap.parse_args()
    assert 20 <= args.terms <= 1000

    ln2 = log_positive(Fraction(2), args.terms)
    ln3 = log_positive(Fraction(3), args.terms)
    lam = (ln3[0] / ln2[1], ln3[1] / ln2[0])

    def gamma_of(x: Fraction) -> Fraction:
        return (2 - x) / (x - 1)

    # gamma_of is strictly decreasing on (1,2).
    gamma = (gamma_of(lam[1]), gamma_of(lam[0]))
    assert Fraction(1, 2) < gamma[0] < gamma[1] < 1

    # H_2 is strictly decreasing on (1/2,1).
    h_at_gamma_hi = entropy_at(gamma[1], args.terms, ln2)
    h_at_gamma_lo = entropy_at(gamma[0], args.terms, ln2)
    entropy = (h_at_gamma_hi[0], h_at_gamma_lo[1])

    h0 = (
        entropy[0] / (2 + gamma[1]),
        entropy[1] / (2 + gamma[0]),
    )
    cstar = (
        (2 + gamma[0]) / entropy[1],
        (2 + gamma[1]) / entropy[0],
    )

    registered = {
        "gamma": (Fraction(7095112, 10_000_000), Fraction(7095114, 10_000_000)),
        "h0": (Fraction(3208518, 10_000_000), Fraction(3208520, 10_000_000)),
        "cstar": (Fraction(311670, 100_000), Fraction(311671, 100_000)),
    }
    actual = {"gamma": gamma, "h0": h0, "cstar": cstar}
    for name, (target_lo, target_hi) in registered.items():
        lo, hi = actual[name]
        assert target_lo < lo < hi < target_hi, (name, lo, hi)
    assert Fraction(1, 2) > h0[1]  # the c=2 pinch has strict margin

    result = {
        "verdict": "PASS",
        "arithmetic": "Fraction series bounds; decimal rendering only",
        "atanh_series_terms": args.terms,
        "enclosures": {
            name: {"lower": dec(bounds[0]), "upper": dec(bounds[1])}
            for name, bounds in actual.items()
        },
        "registered_outer_intervals": {
            name: {"lower": dec(bounds[0]), "upper": dec(bounds[1])}
            for name, bounds in registered.items()
        },
        "c2_strict_margin_certified": True,
    }
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
