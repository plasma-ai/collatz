#!/usr/bin/env python3
"""Evidence for L145 (engine sign-blindness, REFUTED as stated).

What this checks (the refutation record, every numeric exact)
-------------------------------------------------------------
1. TABLES at k = 2: the units mod 9, doubling as the single 6-cycle
   1 -> 2 -> 4 -> 8 -> 7 -> 5 -> 1, the (+1)-live labels {2, 8}
   (M*'s rule keeps exactly {2}, determined class 1, lift trio
   {1, 4, 7}), the (-1)-live labels {1, 7} (all denied by the rule).
2. NON-EQUIVARIANCE WITNESS: M*'s truth set {2} has nu-image {7};
   the O-walk from 7 exists structurally at eps = -1 and is denied
   by the sign-uniform rule -- one named walk breaks the transport.
3. RATES: rho*(M*, +1) = 2^(1/6) by the parametric certificates --
   exact floor vectors at r = 28/25 and r = 561/500 (any r with
   r^6 <= 2), exact ceiling vectors at s = 9/8 and s = 2809/2500
   (any s with s^6 >= 2), each verified inequality by inequality;
   the bigint straddles 28^6 < 2 * 25^6, 561^6 < 2 * 500^6,
   9^6 > 2 * 8^6, 2809^6 > 2 * 2500^6. rho*(M*, -1) = 1: the -1
   system is pure doubling (zero O-edges), u == 1 is feasible at 1,
   and v == 1 dominates at every rate above 1.
4. GAP: rho*(M*, +1) - rho*(M*, -1) >= 28/25 - 1 = 3/25, certified
   by the floor at 28/25 and the exact -1 value.
5. WEIGHT ROBUSTNESS: with O-weight w = 78/100 the +1 floor 11/10
   verifies exactly (monotone in w, covering all w in [78/100, 1]);
   the -1 side has zero O-edges regardless of w.

Exact integer/Fraction arithmetic in every check; NO floats
anywhere (all certificate vectors are explicit). Deterministic.
Exit 0 iff all checks pass.

Runtime: ~0.05 s; --quick and default run the identical complete
set (nothing here is expensive).
"""

import sys
from fractions import Fraction

from tools import Checker, evidence_parser

UNITS9 = [1, 2, 4, 5, 7, 8]
# doubling cycle order starting at 4 (the geometric certificates
# index positions along 4 -> 8 -> 7 -> 5 -> 1 -> 2 -> 4)
CYCLE_FROM_4 = [4, 8, 7, 5, 1, 2]


def nu(a):
    return -a % 9


def live_trio(a, eps):
    """(determined class, lift trio) of the table O-edge at a, or
    None -- the underlying k = 2 tables, before any engine rule."""
    if (2 * a - eps) % 3 != 0:
        return None
    c = (2 * a - eps) // 3 % 3
    if c % 3 == 0:
        return None
    return c, [c + 3 * t for t in range(3)]


def mstar_f(u, eps, weight=Fraction(1)):
    """M*'s min-system at sign eps: O only from labels == 2 mod 9."""
    out = {}
    for a in UNITS9:
        s = u[2 * a % 9]
        lt = live_trio(a, eps)
        if lt is not None and a % 9 == 2:
            s = s + weight * min(u[b] for b in lt[1])
        out[a] = s
    return out


def geometric(r):
    """u along the doubling cycle from 4: u(4) = 1, ..., u(2) = r^5."""
    return {a: r**j for j, a in enumerate(CYCLE_FROM_4)}


def main():
    evidence_parser(
        "Verify the L145 refutation record: M* membership surface, "
        "non-equivariance witness, exact rates rho*(M*, +1) = 2^(1/6) "
        "and rho*(M*, -1) = 1, the 3/25 gap, and weight robustness."
    ).parse_args()
    checker = Checker()

    # 1. tables at k = 2
    checker.check(
        "tables: doubling is the single 6-cycle 1,2,4,8,7,5 on U9",
        [2 * a % 9 for a in CYCLE_FROM_4]
        == CYCLE_FROM_4[1:] + CYCLE_FROM_4[:1],
    )
    checker.check(
        "tables: (+1)-live labels are {2, 8}; M* keeps exactly {2} "
        "with trio {1, 4, 7}",
        [a for a in UNITS9 if live_trio(a, +1)] == [2, 8]
        and live_trio(2, +1) == (1, [1, 4, 7]),
    )
    checker.check(
        "tables: (-1)-live labels are {1, 7}, disjoint from "
        "{a == 2 mod 9}",
        [a for a in UNITS9 if live_trio(a, -1)] == [1, 7],
    )

    # 2. the non-equivariance witness
    checker.check(
        "witness: nu-image of the truth set {2} is {7}, a different set",
        nu(2) == 7,
    )
    checker.check(
        "witness: the O-walk from 7 exists at eps = -1 and M*'s rule "
        "denies it",
        live_trio(7, -1) is not None and 7 % 9 != 2,
    )

    # 3. rates
    for num, den in ((28, 25), (561, 500)):
        r = Fraction(num, den)
        checker.check(
            f"(+1) floor at r = {num}/{den}: r^6 <= 2 (bigint) and "
            "F(u) >= r u exactly",
            num**6 <= 2 * den**6
            and all(
                mstar_f(geometric(r), +1)[a] >= r * geometric(r)[a]
                for a in UNITS9
            ),
        )
    for num, den in ((9, 8), (2809, 2500)):
        s = Fraction(num, den)
        v = geometric(s)
        # ceiling: selection sigma(2) = 4 dominates the min
        mv = {a: v[2 * a % 9] + (v[4] if a == 2 else 0) for a in UNITS9}
        checker.check(
            f"(+1) ceiling at s = {num}/{den}: s^6 >= 2 (bigint) and "
            "M_sigma v <= s v exactly (sigma(2) = 4)",
            num**6 >= 2 * den**6
            and all(mv[a] <= s * v[a] for a in UNITS9),
        )
    one = {a: Fraction(1) for a in UNITS9}
    checker.check(
        "(-1) system is pure doubling (zero O-edges) and u == 1 is "
        "feasible at rate 1",
        all(mstar_f(one, -1)[a] == one[a] for a in UNITS9),
    )
    r_above = 1 + Fraction(1, 10**6)
    checker.check(
        "(-1) v == 1 dominates at every rate above 1 "
        "(F(v) < r v at r = 1 + 10^-6)",
        all(mstar_f(one, -1)[a] < r_above * one[a] for a in UNITS9),
    )

    # 4. the gap
    checker.check(
        "gap: rho*(M*, +1) - rho*(M*, -1) >= 28/25 - 1 = 3/25",
        Fraction(28, 25) - 1 == Fraction(3, 25),
    )

    # 5. weight robustness at w = 78/100, floor 11/10
    w = Fraction(78, 100)
    r = Fraction(11, 10)
    u = geometric(r)
    checker.check(
        "weights: at O-weight w = 78/100 the +1 floor 11/10 verifies "
        "exactly (monotone in w: covers all w in [78/100, 1])",
        all(mstar_f(u, +1, weight=w)[a] >= r * u[a] for a in UNITS9),
    )
    checker.check(
        "weights: the -1 side has zero O-edges for every weight "
        "(rate exactly 1 regardless)",
        all(
            mstar_f(one, -1, weight=Fraction(q, 100))[a] == one[a]
            for q in (78, 90, 100)
            for a in UNITS9
        ),
    )

    return checker.finish()


if __name__ == "__main__":
    sys.exit(main())
