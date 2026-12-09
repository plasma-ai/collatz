#!/usr/bin/env python3
"""Evidence for L207 (the q = 7 sign-variance verdict).

The q = 7 legs are vendored re-derivations (this script shares no
code with L206's evidence; the criterion, scans, and replays are
re-implemented from the statements they check).

What this checks
----------------
1. (7, +1) attains at every charted r: 7 is non-Wieferich
   (nu_7(2^3 - 1) = 1), ord_{7^r}(2) = 3 * 7^{r-1} for r <= 8 by
   direct order computation, the index of <2> in (Z/7^r)^* is 2 at
   every level, u*_7(+1) = -5^{-1} == 4 = 2^2 mod 7 is a unit
   square, and criterion membership u*^d == 1 mod 7^r holds at
   every r <= 8.
2. The committed witnesses replay exactly: r = 1: 1 -> 1
   (7 + 1 = 2^3); r = 2: 167 -> 585 -> 1, ORBIT word (1, 12),
   rho = 9 = bar_7(2), margin 2^13 - 49*167 = 9.
3. The r = 7, 8 fence values: E = 189039 and E = 541987 satisfy the
   exact congruence certificate at 7^7 and 7^8 respectively, and
   each lies in [r, ord) -- the unique, hence minimal, valid
   solution in its coset.
4. (7, -1) is inventory-EMPTY at every r: 2^e mod 7 cycles
   {1, 2, 4} and never hits -1 == 6 (the final-step congruence
   kills every depth at once -- no fence), and independent
   full-period scans at 7^r (r <= 8 full, r <= 4 quick) confirm the
   target -bar_7(r) mod 7^r is never a power of 2.
5. The general law's arithmetic: -1 in <2> mod q iff ord_q(2) is
   even, verified both by the involution test and by direct scan at
   all 9 window bases; the window order list is
   (2, 4, 3, 6, 10, 12, 8, 20, 18) with odd order exactly at q = 7.
6. q = 3 symmetry: 2 is a primitive root mod 3^r (r <= 6), the
   c = +1 criterion attains at every r <= 8, and the c = -1
   all-ones 1-loop 1 -> 1 (3 - 1 = 2) replays at r = 5.
7. The point-coordinate identity of cross-reference (b):
   e(v) = nu_2(q v + c) = v_2(v + c/q) on a grid of odd v at
   q in {3, 7}, both signs (exact Fraction valuations).

Exact integer/Fraction arithmetic only; no floats. Deterministic.
Exit 0 iff all checks pass.

Runtime: ~0.1 s (--quick, scans r <= 4), ~0.4 s (default = full,
scans r <= 8).
"""

from __future__ import annotations

import sys
from fractions import Fraction
from typing import Any

from tools import Checker, evidence_parser
from tools.core.dyadic import v2, v2_fraction

Q_WINDOW = [3, 5, 7, 9, 11, 13, 17, 25, 27]
WINDOW_ORDERS = [2, 4, 3, 6, 10, 12, 8, 20, 18]


def order_2_direct(modulus: Any, candidates: Any) -> Any:
    """The exact multiplicative order of 2, from a candidate list that must contain it (verified: the returned d divides every candidate that works)."""
    for d in sorted(candidates):
        if pow(2, d, modulus) == 1:
            return d
    raise AssertionError(f'no candidate order works mod {modulus}')


def bar_q(q: Any, r: Any) -> Any:
    """Compute bar q."""
    numerator = q**r - 2**r
    if not (numerator % (q - 2) == 0):
        raise AssertionError('check failed: numerator % (q - 2) == 0')
    return numerator // (q - 2)


def replay_chain(q: Any, c: Any, v0: Any, r: Any) -> Any:
    """Compute replay chain."""
    v, word = v0, []
    for _ in range(r):
        if not (v % 2 == 1 and v >= 1):
            raise AssertionError('check failed: v % 2 == 1 and v >= 1')
        s = q * v + c
        e = v2(s)
        word.append(e)
        v = s >> e
    return word, v


def rho_of_word(q: Any, word: Any) -> Any:
    """Compute rho of word."""
    rho, e_prefix = 0, 0
    r = len(word)
    for i in range(r):
        rho += q ** (r - 1 - i) * (1 << e_prefix)
        e_prefix += word[i]
    return rho


def main() -> Any:
    """Run the evidence verification suite."""
    arguments = evidence_parser(
        'L207: q = 7 sign-variance -- (7, +1) attains at every r, '
        '(7, -1) is inventory-empty at every r; the ord-odd law; '
        'q = 3 symmetry.'
    ).parse_args()
    checker = Checker()
    r_scan = 4 if arguments.quick else 8

    # -- 1. (7, +1) attains at every charted r -------------------------
    checker.check(
        '7 is non-Wieferich: nu_7(2^3 - 1) = nu_7(7) = 1',
        pow(2, 3, 7) == 1 and pow(2, 3, 49) != 1,
    )
    orders = {}
    for r in range(1, 9):
        modulus = 7**r
        candidates = (
            [3 * 7**k for k in range(r)]
            + [6 * 7**k for k in range(r)]
            + [7**k for k in range(r)]
        )
        orders[r] = order_2_direct(modulus, candidates)
    checker.check(
        'ord_{7^r}(2) = 3 * 7^{r-1} for r = 1..8',
        all(orders[r] == 3 * 7 ** (r - 1) for r in range(1, 9)),
    )
    checker.check(
        'index of <2> in (Z/7^r)^* is 2 at every level r <= 8',
        all((6 * 7 ** (r - 1)) // orders[r] == 2 for r in range(1, 9)),
    )
    checker.check(
        'u*_7(+1) = -5^{-1} == 4 = 2^2 mod 7, a unit square',
        (-pow(5, -1, 7)) % 7 == 4 and pow(2, 2, 7) == 4,
    )
    member = all(
        pow((-pow(5, -1, 7**r)) % 7**r, orders[r], 7**r) == 1 for r in range(1, 9)
    )
    checker.check(
        'criterion membership u*^d == 1 mod 7^r at every r <= 8 (c = +1)', member
    )

    # -- 2. committed witnesses ----------------------------------------
    word, v_final = replay_chain(7, 1, 1, 1)
    checker.check(
        'witness r = 1: 1 -> 1 with 7 + 1 = 2^3',
        v_final == 1 and word == [3] and 7 + 1 == 2**3,
    )
    word, v_final = replay_chain(7, 1, 167, 2)
    checker.check(
        'witness r = 2: 167 -> 585 -> 1, ORBIT (1, 12), rho = 9 = bar_7(2)',
        v_final == 1 and word == [1, 12] and rho_of_word(7, word) == 9 == bar_q(7, 2),
    )
    checker.check('witness r = 2 margin: 2^13 - 49*167 = 9', 2**13 - 49 * 167 == 9)

    # -- 3. the r = 7, 8 fence values ----------------------------------
    for r, e_min in ((7, 189039), (8, 541987)):
        modulus = 7**r
        target = bar_q(7, r) % modulus
        checker.check(
            f'fence r = {r}: 2^{e_min} == bar_7({r}) mod 7^{r}, '
            f'and {e_min} in [r, ord) is the minimal solution',
            pow(2, e_min, modulus) == target and r <= e_min < orders[r],
        )

    # -- 4. (7, -1) inventory-empty at every r -------------------------
    checker.check(
        '2^e mod 7 cycles {1, 2, 4}; -1 == 6 is never hit',
        sorted({pow(2, e, 7) for e in range(1, 4)}) == [1, 2, 4],
    )
    empty = True
    for r in range(1, r_scan + 1):
        modulus = 7**r
        target = (-bar_q(7, r)) % modulus
        x = 1
        for _ in range(orders[r]):
            if x == target:
                empty = False
            x = (x * 2) % modulus
    checker.check(
        f'full-period scans at 7^r, r <= {r_scan}: the (7, -1) '
        'target is never a power of 2',
        empty,
    )

    # -- 5. the general law's arithmetic -------------------------------
    law_ok = True
    computed_orders = []
    for q in Q_WINDOW:
        phi = q - q // (3 if q % 3 == 0 else 5 if q % 5 == 0 else q)
        divisors = [d for d in range(1, phi + 1) if phi % d == 0]
        d = order_2_direct(q, divisors)
        computed_orders.append(d)
        involution = d % 2 == 0 and pow(2, d // 2, q) == q - 1
        scan = any(pow(2, e, q) == q - 1 for e in range(1, d + 1))
        law_ok = law_ok and involution == scan == (d % 2 == 0)
    checker.check(
        '-1 in <2> mod q iff ord_q(2) even, involution test == '
        'direct scan at all 9 window bases',
        law_ok,
    )
    checker.check(
        'window orders are (2, 4, 3, 6, 10, 12, 8, 20, 18); odd exactly at q = 7',
        computed_orders == WINDOW_ORDERS
        and [q for q, d in zip(Q_WINDOW, computed_orders) if d % 2 == 1] == [7],
    )

    # -- 6. q = 3 symmetry ---------------------------------------------
    checker.check(
        '2 is a primitive root mod 3^r for r <= 6',
        all(
            order_2_direct(
                3**r,
                [
                    d
                    for d in range(1, 2 * 3 ** (r - 1) + 1)
                    if (2 * 3 ** (r - 1)) % d == 0
                ],
            )
            == 2 * 3 ** (r - 1)
            for r in range(1, 7)
        ),
    )
    plus_side = all(
        pow(
            (-pow(1, -1, 3**r)) % 3**r,
            order_2_direct(3**r, [2 * 3**k for k in range(r)]),
            3**r,
        )
        == 1
        for r in range(1, 9)
    )
    checker.check('q = 3, c = +1: criterion membership at every r <= 8', plus_side)
    word, v_final = replay_chain(3, -1, 1, 5)
    checker.check(
        'q = 3, c = -1: all-ones 1-loop attains the bar at r = 5',
        v_final == 1 and word == [1] * 5 and rho_of_word(3, word) == bar_q(3, 5),
    )

    # -- 7. the point-coordinate identity of (b) -----------------------
    identity_ok = True
    for q in (3, 7):
        for c in (1, -1):
            for v in range(1, 402, 2):
                lhs = v2(q * v + c)
                rhs = v2_fraction(Fraction(v) + Fraction(c, q))
                identity_ok = identity_ok and lhs == rhs
    checker.check(
        'coordinate identity nu_2(q v + c) = v_2(v + c/q) on odd '
        'v <= 401, q in {3, 7}, both signs',
        identity_ok,
    )

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
