"""Finite exact checks for L3530; infinitude is proved in _proof.md.

Enumerate the subgroup for N=3..12 and lift the M=5,c=1 exponents through
N=256. Check exact valuations and the quality inequality without logs.
Expected runtime: a few seconds or less; no large integer power expansion.
"""

from __future__ import annotations

import sys

from tools import Checker, evidence_parser


def exact_valuation(exponent: int, lower: int) -> int:
    """Determine v2(5*3^exponent+1) by modular powers, failing on cap."""
    for value in range(lower, lower + 64):
        modulus = 1 << (value + 1)
        if (5 * pow(3, exponent, modulus) + 1) % modulus:
            return value
    raise RuntimeError("Exact valuation not determined within the finite cap")


def main() -> int:
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker(quiet=True)
    for precision in range(3, 13):
        modulus = 1 << precision
        period = 1 << (precision - 2)
        generated = {pow(3, exponent, modulus) for exponent in range(period)}
        expected = {unit for unit in range(1, modulus, 2) if unit % 8 in (1, 3)}
        check.check(f"N={precision}: exact subgroup", generated == expected)
        check.check(f"N={precision}: exact order", len(generated) == period)

    exponent = 1
    records: dict[int, int] = {}
    for precision in range(3, 257):
        modulus = 1 << precision
        period = 1 << (precision - 2)
        check.check(f"N={precision}: exponent range", 0 < exponent < period)
        check.check(f"N={precision}: exponent odd", exponent % 2 == 1)
        check.check(f"N={precision}: congruence", (5 * pow(3, exponent, modulus) + 1) % modulus == 0)
        valuation = exact_valuation(exponent, precision)
        exact_modulus = 1 << (valuation + 1)
        residue = 5 * pow(3, exponent, exact_modulus) % exact_modulus
        check.check(f"N={precision}: exact valuation", (residue + 1) % exact_modulus == 1 << valuation)
        check.check(f"N={precision}: least offset", ((1 << valuation) - residue) % exact_modulus == 1)
        check.check(f"N={precision}: quality at least two", (1 << valuation) >= 4 * (exponent + 1))
        if exponent <= 1000:
            value = 5 * 3**exponent + 1
            check.check(f"N={precision}: direct power", (value & -value).bit_length() - 1 == valuation)
        records[exponent] = valuation
        next_modulus = 1 << (precision + 1)
        if (5 * pow(3, exponent, next_modulus) + 1) % next_modulus:
            exponent += period

    fixtures = [(1, 4), (5, 6), (21, 7), (53, 8), (117, 9), (245, 11), (757, 16)]
    check.check("first seven distinct records", list(records.items())[:7] == fixtures)
    return check.finish()


if __name__ == "__main__":
    sys.exit(main())
