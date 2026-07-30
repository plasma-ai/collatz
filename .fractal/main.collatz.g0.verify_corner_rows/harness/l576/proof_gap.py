"""Exact arithmetic checks for the load-bearing L576 proof-gap findings."""

from __future__ import annotations

from fractions import Fraction


def check(name: str, condition: bool, detail: str) -> None:
    print(f"{'PASS' if condition else 'FAIL'} {name}: {detail}")
    if not condition:
        raise SystemExit(1)


# Lemma SZ claims that its 3.47 margin is derived using only
# |theta| <= 1/12, the lower path error 2.1, and
# |D| > 0.3 * 3^q / q_next.  For the dominant H2a monomial those inputs
# require
#
#   c >= 1 + log_3(40/3) + (1/10 + 1/12) log_3(2).
#
# The claimed c=3.47 is too small.  After subtracting 1 and raising both
# sides to the 300th power, the strict comparison is the integer inequality
# below:
#   (40/3)^300 * 2^55 > 3^741
# iff
#   40^300 * 2^55 > 3^1041.
coarse_lhs = 40**300 * 2**55
coarse_rhs = 3**1041
check(
    "SZ-coarse-import-margin-exceeds-3.47",
    coarse_lhs > coarse_rhs,
    "40^300 * 2^55 > 3^1041, so the stated imports require "
    "c > 3.47",
)

# The same calculation without the leading 1 is the 2.47 deficit in the
# D'' T2-alpha branch.
check(
    "SZ-coarse-import-margin-exceeds-2.47",
    coarse_lhs > coarse_rhs,
    "subtracting the shared leading 1 gives the identical 0.003... "
    "shortfall at 2.47",
)

# By contrast, the H2b/H2'' 3.36 constant does have enough room:
# 1 + log_3(40/3) < 3.36 iff 40^25 < 3^84.
check(
    "SZ-3.36-dominant-bound-has-room",
    40**25 < 3**84,
    "40^25 < 3^84",
)

# The displayed four-application EIM coefficients are rounded down, so the
# equality/upper bound printed in the dossier is false as written.  The later
# integer ceilings nevertheless dominate the exact coefficients, which is why
# this is a repairable bad line rather than the main uniformity gap.
a = Fraction(133, 10)
b = Fraction(537, 100)
a4 = a**4
b4 = b * sum(a**power for power in range(4))
check(
    "EIM-displayed-A-rounded-down",
    a4 > Fraction(3_129_007, 100),
    f"13.3^4={a4}, greater than displayed 31290.07",
)
check(
    "EIM-displayed-B-rounded-down",
    b4 > Fraction(1_366_035, 100),
    f"5.37*(1+13.3+13.3^2+13.3^3)={b4}, "
    "greater than displayed 13660.35",
)
check(
    "EIM-final-ceilings-remain-safe",
    3 * a4 < 93_871 and 3 * b4 + 12 < 40_994,
    f"3A={3*a4}<93871 and 3B+12={3*b4+12}<40994",
)
check(
    "EIM-log3-360-upper",
    360**100 < 3**537,
    "log_3(360) < 5.37 by 360^100 < 3^537",
)

# The smallest D'' application is j=6, hence the imported j-2 size estimate is
# at level 4.  This verifies that boundary directly; it does not repair the SZ
# uniformity gap.
d4 = abs(2**19 - 3**12)
check(
    "S-import-at-j-minus-2-boundary",
    3 * 3**12 < 10 * 41 * d4
    and 5 * 41 * d4 < 4 * 3**12,
    f"(3/10)*3^12/41 < |D_4|={d4} < (4/5)*3^12/41",
)

# Planted controls make the comparisons live rather than tautological.
check(
    "planted-constant-repair-control",
    not (coarse_lhs > 3**1044),
    "replacing 3.47 by 3.48 reverses the exact gap comparison",
)

print("L576 PROOF-GAP ARITHMETIC: ALL REPORTED COMPARISONS VERIFIED")
