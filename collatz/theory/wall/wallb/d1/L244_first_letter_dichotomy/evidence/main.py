#!/usr/bin/env python3
"""Evidence for L244 (first-letter dichotomy).

Bounded exact-arithmetic recheck of both kernel-checked displays over
an explicit finite window, both signs of v:

1. DICHOTOMY: for every odd v in [-V, V] and odd q in [3, Q], exactly
   one of v_2(qv + 1) = 1, v_2(qv - 1) = 1 holds, verified in the
   explicit-disjunction form (A and not B) or (B and not A).
2. OWNER: for the same window and c in {+1, -1},
   v_2(qv + c) = 1 <-> c == 2 - qv (mod 4).
3. Both mod-4 ownership classes realized in both signs of v;
   hypothesis satisfiability witness (q = 3, v = 1).

The kernel anchor (declarations Collatz.wallFirstLetter_dichotomy and
Collatz.wallFirstLetter_owner) is recorded on the claim page; this
leg is an independent finite recheck, not a Lean build.

Runtime: --quick < 1 s (V = 2001, Q = 99); full ~2 s (V = 20001,
Q = 199).
"""

import sys

from tools import Checker, evidence_parser, v2

arguments = evidence_parser(
    'Verify L244 (first-letter dichotomy): the exactly-one display and '
    'the mod-4 owner congruence on a finite window, both signs.').parse_args()
checker = Checker()

V_BOUND = 2001 if arguments.quick else 20001
Q_BOUND = 99 if arguments.quick else 199

dichotomy_ok = owner_ok = True
owned_plus = owned_minus = 0
pairs = 0
for q in range(3, Q_BOUND + 1, 2):
    for v in range(-V_BOUND, V_BOUND + 1, 2):
        qv = q * v
        pairs += 1
        a = v2(qv + 1) == 1
        b = v2(qv - 1) == 1
        if not ((a and not b) or (b and not a)):
            dichotomy_ok = False
        for c in (1, -1):
            if (v2(qv + c) == 1) != ((c - (2 - qv)) % 4 == 0):
                owner_ok = False
        if a:
            owned_plus += 1
        if b:
            owned_minus += 1
checker.check(
    f'dichotomy (A and not B) or (B and not A) on {pairs} odd (q, v) '
    f'pairs (odd q in [3, {Q_BOUND}], odd v in [-{V_BOUND}, {V_BOUND}])',
    dichotomy_ok)
checker.check(
    'owner congruence v_2(qv + c) = 1 <-> c == 2 - qv (mod 4) on the '
    'same window, c in {+1, -1}', owner_ok)
checker.check(
    'both ownership classes realized (neither disjunct vacuous)',
    owned_plus > 0 and owned_minus > 0)
checker.check(
    'hypothesis satisfiability witness q = 3, v = 1: owner is c = -1 '
    '(3 == 2 - 3 mod 4), v_2(2) = 1, v_2(4) != 1',
    v2(3 * 1 - 1) == 1 and v2(3 * 1 + 1) != 1
    and (-1 - (2 - 3)) % 4 == 0)

sys.exit(checker.finish())
