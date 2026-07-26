#!/usr/bin/env python3
"""Exact checks of the constants displayed in source-registry row L358.

This program checks only relations recoverable from the quoted in-tree prose:

* 15849625/10^7 < log2(3) < 15849626/10^7, by integer powers;
* the induced rational interval for x* = L3/(L3-1);
* 1/h_inf is between 0.6641 and 0.6642;
* all four n=1200 displayed intervals are ordered and their conservative
  deficits (h_inf - upper) W^2 exceed 0.8;
* an exact rational enclosure forces -2 log2(x*-1) to round to -1.54717;
* 0.626/(2L+1)^2 has the same weaker coefficient shape as the displayed
  ~1.8/(2L+1)^2 comparison for L <= 156.

It does not reconstruct any cocycle, factor enumeration, Paley--Zygmund
argument, or entrance-band threshold.  Exit 0 means only these finite constant
checks passed.  Runtime: a few seconds; verdict paths are integer/Fraction only.
"""

from __future__ import annotations

import sys
from fractions import Fraction

from tools import Checker, evidence_parser


arguments = evidence_parser(
    "Check L536's displayed log, entropy, bracket, deficit, ceiling-slope, "
    "and coefficient relations using exact integer/Fraction arithmetic."
).parse_args()
checker = Checker()


def q(decimal: str) -> Fraction:
    """Parse a nonnegative decimal exactly."""

    whole, point, frac = decimal.partition(".")
    if not point:
        return Fraction(int(whole), 1)
    return Fraction(int(whole + frac), 10 ** len(frac))


# ---- 1. L3 and x* ------------------------------------------------------------
l3_den = 10_000_000
l3_lo = Fraction(15_849_625, l3_den)
l3_hi = Fraction(15_849_626, l3_den)
three_power = 3**l3_den
l3_enclosed = (1 << 15_849_625) < three_power < (1 << 15_849_626)
checker.check(
    "15849625/10^7 < log2(3) < 15849626/10^7 (integer-power certificate)",
    l3_enclosed,
)

# x/(x-1) is decreasing for x>1.
x_lo = l3_hi / (l3_hi - 1)
x_hi = l3_lo / (l3_lo - 1)
checker.check(
    "x*=L3/(L3-1) lies in the displayed rational enclosure (2.70950,2.70953)",
    q("2.70950") < x_lo < x_hi < q("2.70953"),
)
print(f"    x* in [{float(x_lo):.12f}, {float(x_hi):.12f}]")


# ---- 2. entropy reciprocal and c1 interval ----------------------------------
h_inf = q("1.5056439")
inv_h = 1 / h_inf
checker.check(
    "1/h_inf lies strictly between 0.6641 and 0.6642",
    q("0.6641") < inv_h < q("0.6642"),
)
checker.check(
    "tilt coefficient interval [0.0598,0.0700] is nonempty and positive",
    0 < q("0.0598") <= q("0.0700"),
)
print(f"    1/h_inf = {float(inv_h):.12f}")


# ---- 3. displayed CW brackets and deficit criterion -------------------------
brackets = {
    2: (q("0.827043"), q("0.827955")),
    3: (q("1.120200"), q("1.121809")),
    4: (q("1.256709"), q("1.258755")),
    6: (q("1.376003"), q("1.378666")),
}
ordered = all(0 < lo <= hi < h_inf for lo, hi in brackets.values())
checker.check("all four displayed CW brackets are well formed below h_inf", ordered)

deficits = {W: (h_inf - hi) * W * W for W, (_lo, hi) in brackets.items()}
checker.check(
    "conservative displayed deficits (h_inf-upper_W) W^2 exceed 0.8",
    all(delta > q("0.8") for delta in deficits.values()),
)
checker.check(
    "the displayed branching shadow h_2 >= 0.827 > 0 follows from its lower bracket",
    brackets[2][0] >= q("0.827") > 0,
)
for W, delta in deficits.items():
    print(f"    W={W}: (h_inf-upper) W^2 = {float(delta):.9f}")


# ---- 4. ceiling-slope rounding -----------------------------------------------
# x*-1 = 1/(L3-1), hence -2 log2(x*-1) = 2 log2(L3-1).
# From the certified L3 interval, y=L3-1 lies in [y_lo,y_hi].
# Certify
#   -309435/400000 < log2(y) < -309433/400000
# by exact integer powers. Doubling gives a slope strictly inside
# (-1.547175,-1.547165), precisely the interval rounding to -1.54717.
y_lo = l3_lo - 1
y_hi = l3_hi - 1
slope_den = 400_000
lower_exp = 309_435
upper_exp = 309_433
log_lower = (
    y_lo.numerator**slope_den * (1 << lower_exp)
    > y_lo.denominator**slope_den
)
log_upper = (
    y_hi.numerator**slope_den * (1 << upper_exp)
    < y_hi.denominator**slope_den
)
checker.check(
    "-2 log2(x*-1) lies in the decimal-rounding interval for -1.54717",
    log_lower and log_upper,
)


# ---- 5. Theorem-U coefficient shape -----------------------------------------
checker.check(
    "uniform coefficient 0.626 is no larger than the displayed exact-NB ~1.8 coefficient",
    q("0.626") <= q("1.8"),
)
checker.check(
    "coefficient ordering persists for every displayed L <= 156",
    all(
        q("0.626") / (2 * L + 1) ** 2
        <= q("1.8") / (2 * L + 1) ** 2
        for L in range(1, 157)
    ),
)

print(
    "scope note: the cocycle brackets and analytic theorems are imported "
    "at recorded standing; this script checks only displayed constants."
)
sys.exit(checker.finish())
