#!/usr/bin/env python3
"""Independent interval audit of the two absorption-lemma margins.

Arithmetic model
----------------
Python 3.13 Decimal.  Decimal.ln() and Decimal.exp() are documented as
correctly rounded (ROUND_HALF_EVEN).  Each transcendental is evaluated at 160
digits, enlarged by 1000 ulps, then rounded outward to an 80-digit interval.
All subsequent interval operations use directed Decimal rounding.

The formulas are independently read from L591(C.2):

  C_bit = 4800 ln(3) / ln(2)^3,
  S_*   = exp(9.6) ln(3) / ln(2) - 1,
  rho   = 15835 / (S_* - 15835).

The baseline checks C_bit < 15835 and rho < 2.1.  Mutation modes lower one
threshold past the enclosed value; the corresponding check must fail and the
process must exit nonzero.
"""

from __future__ import annotations

import argparse
import json
from decimal import (
    Decimal,
    ROUND_CEILING,
    ROUND_FLOOR,
    localcontext,
)


PREC = 80
WORK_PREC = 160
D = Decimal


def rounded(value: Decimal, rounding: str) -> Decimal:
    with localcontext() as ctx:
        ctx.prec = PREC
        ctx.rounding = rounding
        return +value


def transcendental_interval(x: Decimal, which: str) -> tuple[Decimal, Decimal]:
    with localcontext() as ctx:
        ctx.prec = WORK_PREC
        if which == "ln":
            mid = x.ln()
        elif which == "exp":
            mid = x.exp()
        else:
            raise ValueError(which)
        # A deliberately generous enlargement of a correctly rounded value.
        epsilon = D(1).scaleb(mid.adjusted() - WORK_PREC + 4)
        lo_wide, hi_wide = mid - epsilon, mid + epsilon
    return (
        rounded(lo_wide, ROUND_FLOOR),
        rounded(hi_wide, ROUND_CEILING),
    )


def const(x: str | int) -> tuple[Decimal, Decimal]:
    y = D(x)
    return y, y


def add(a, b):
    with localcontext() as ctx:
        ctx.prec = PREC
        ctx.rounding = ROUND_FLOOR
        lo = a[0] + b[0]
    with localcontext() as ctx:
        ctx.prec = PREC
        ctx.rounding = ROUND_CEILING
        hi = a[1] + b[1]
    return lo, hi


def sub(a, b):
    with localcontext() as ctx:
        ctx.prec = PREC
        ctx.rounding = ROUND_FLOOR
        lo = a[0] - b[1]
    with localcontext() as ctx:
        ctx.prec = PREC
        ctx.rounding = ROUND_CEILING
        hi = a[1] - b[0]
    return lo, hi


def mul(a, b):
    assert a[0] >= 0 and b[0] >= 0
    with localcontext() as ctx:
        ctx.prec = PREC
        ctx.rounding = ROUND_FLOOR
        lo = a[0] * b[0]
    with localcontext() as ctx:
        ctx.prec = PREC
        ctx.rounding = ROUND_CEILING
        hi = a[1] * b[1]
    return lo, hi


def div(a, b):
    assert a[0] >= 0 and b[0] > 0
    with localcontext() as ctx:
        ctx.prec = PREC
        ctx.rounding = ROUND_FLOOR
        lo = a[0] / b[1]
    with localcontext() as ctx:
        ctx.prec = PREC
        ctx.rounding = ROUND_CEILING
        hi = a[1] / b[0]
    return lo, hi


def power(a, n: int):
    out = const(1)
    for _ in range(n):
        out = mul(out, a)
    return out


def encode(a) -> list[str]:
    return [format(a[0], "f"), format(a[1], "f")]


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--mode",
        choices=("baseline", "mutate-cbit", "mutate-ratio"),
        required=True,
    )
    args = parser.parse_args()

    ln2 = transcendental_interval(D(2), "ln")
    ln3 = transcendental_interval(D(3), "ln")
    exp96 = transcendental_interval(D("9.6"), "exp")

    cbit = div(mul(const(4800), ln3), power(ln2, 3))
    sstar = sub(div(mul(exp96, ln3), ln2), const(1))
    ratio = div(const(15835), sub(sstar, const(15835)))

    cbit_limit = D(15834) if args.mode == "mutate-cbit" else D(15835)
    ratio_limit = D("2.09") if args.mode == "mutate-ratio" else D("2.1")

    checks = {
        "cbit_upper_below_limit": cbit[1] < cbit_limit,
        "ratio_upper_below_limit": ratio[1] < ratio_limit,
        "cbit_interval_positive_width": cbit[0] < cbit[1],
        "ratio_interval_positive_width": ratio[0] < ratio[1],
        "sstar_denominator_positive": sstar[0] > D(15835),
    }
    failures = [name for name, okay in checks.items() if not okay]

    # Symbolic cancellation, not a numerical inference:
    # ln(S_*+1) - ln ln3 + ln ln2 + 0.4
    # = 9.6 + ln ln3 - ln ln2 - ln ln3 + ln ln2 + 0.4 = 10.
    result = {
        "mode": args.mode,
        "arithmetic": {
            "decimal_precision": PREC,
            "transcendental_work_precision": WORK_PREC,
            "transcendental_enlargement_ulps": 1000,
        },
        "intervals": {
            "ln2": encode(ln2),
            "ln3": encode(ln3),
            "exp9_6": encode(exp96),
            "C_bit": encode(cbit),
            "S_star": encode(sstar),
            "ratio": encode(ratio),
        },
        "thresholds": {
            "C_bit": str(cbit_limit),
            "ratio": str(ratio_limit),
        },
        "margins_lower_bounds": {
            "C_bit": str(cbit_limit - cbit[1]),
            "ratio": str(ratio_limit - ratio[1]),
        },
        "mu_S_star_symbolic": "10 exactly",
        "checks": checks,
        "failures": failures,
    }
    print(json.dumps(result, indent=2, sort_keys=True))
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
