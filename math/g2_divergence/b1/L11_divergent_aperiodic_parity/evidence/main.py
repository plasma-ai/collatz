#!/usr/bin/env python3
"""Evidence for L11 (divergent orbits have aperiodic parity words).

What this checks
----------------
1. Affine composition: for EVERY no-11 block s of length <= L, the
   map phi_s(x) = (3^a x + rho(s))/2^e built by the rho recursion
   (even step fixes rho; odd step maps rho to 3 rho + 2^e) agrees
   with direct C-orbit stepping, exactly in Q, on a range of starts
   whose parities follow s -- and rho(s) >= 1 whenever s has a 1.
2. The "if" direction of (1) on real cycles: the trivial C-cycle
   realizes the contracting block 100 and its phi has fixed point
   exactly 1; the block's word is periodic along the orbit.
3. Expanding-case blowup (claim 3), exhaustively: for EVERY
   expanding no-11 block s (3^a > 2^e) of length <= L and EVERY
   start x <= N, iterating phi_s exactly (Fractions) leaves
   Z_{>=1} within v2(d x + rho) + 1 iterations -- the proof's
   explicit bound -- so no positive orbit sustains s.
4. Contracting-case dichotomy on blocks to length L: iterating
   phi_s from any start x <= N either becomes non-integer (the
   parities stop following s) or stabilizes at the fixed point x*
   in Z_{>=1} -- integer iterates converge and lock.
5. The 3n-1 cousin falsifier: for the cycle (5, 14, 7, 20, 10),
   block 10100, the cousin recursion gives rho = -5, d = 1, an
   expanding block (3^2 > 2^3) with POSITIVE fixed point
   |rho|/d = 5, and phi(5) = 5 exactly -- claim 3's mechanism
   correctly breaks on 3n-1, so any consumer of (3) inherits a
   falsifier gate.

Exact integer/Fraction arithmetic only; no floats. Deterministic.
Exit 0 iff all checks pass. Runtime: ~0.2 s (--quick, L = 8,
N = 200), ~1.5 s (default, L = 12, N = 1000).
"""

import sys
from fractions import Fraction

from tools import Checker, collatz_c, evidence_parser, v2


def no11_blocks(length):
    """All binary words of the given length with no factor 11."""
    words = [()]
    for _ in range(length):
        words = [w + (x,) for w in words
                 for x in (0, 1) if not (w and w[-1] == 1 and x == 1)]
    return words


def block_affine(s, multiplier=3, offset=1):
    """(a, e, rho) of the block map phi_s(x) = (m^a x + rho)/2^e for
    the charter-style map with odd step x -> multiplier*x + offset,
    by the appending recursion."""
    a = e = rho = 0
    for letter in s:
        if letter == 1:
            rho = multiplier * rho + offset * 2 ** e
            a += 1
        else:
            e += 1
    return a, e, rho


def follows_block(x, s):
    """True iff the C-orbit of x has parities exactly s over the
    block, returning also the end value."""
    v = x
    for letter in s:
        if v % 2 != letter:
            return False, None
        v = collatz_c(v)
    return True, v


def main():
    arguments = evidence_parser(
        'Verify L11 (divergent aperiodic parity): the affine block '
        'composition and rho recursion, the contracting fixed-point '
        'lock, the exhaustive expanding-case valuation blowup, and '
        'the 3n-1 cousin falsifier.'
    ).parse_args()
    checker = Checker()
    max_len = 8 if arguments.quick else 12
    start_bound = 200 if arguments.quick else 1000

    # -- leg 1: affine composition vs direct stepping, exact
    compose_ok = True
    positive_rho_ok = True
    for length in range(1, max_len + 1):
        for s in no11_blocks(length):
            a, e, rho = block_affine(s)
            if sum(s) >= 1 and rho < 1:
                positive_rho_ok = False
            for x in range(1, 65):
                ok, end = follows_block(x, s)
                if ok:
                    predicted = Fraction(3 ** a * x + rho, 2 ** e)
                    if predicted != end:
                        compose_ok = False
    checker.check(
        f'affine composition: phi_s from the rho recursion matches '
        f'direct C-stepping exactly on every no-11 block of length '
        f'<= {max_len} (starts to 64 whose parities follow s)',
        compose_ok)
    checker.check(
        'rho(s) >= 1 whenever the block contains a 1 (all blocks '
        'above)', positive_rho_ok)

    # -- leg 2: the trivial cycle as contracting fixed point
    a, e, rho = block_affine((1, 0, 0))
    fixed = Fraction(rho, 2 ** e - 3 ** a)
    ok, end = follows_block(1, (1, 0, 0))
    checker.check(
        'trivial cycle realizes the contracting block 100: '
        'phi(x) = (3x + 1)/4, fixed point exactly 1, orbit returns',
        (a, e, rho) == (1, 2, 1) and fixed == 1 and ok and end == 1)

    # -- leg 3: expanding blocks -- exhaustive valuation blowup
    blowup_ok = True
    expanding_count = 0
    for length in range(1, max_len + 1):
        for s in no11_blocks(length):
            a, e, rho = block_affine(s)
            if not (sum(s) >= 1 and 3 ** a > 2 ** e):
                continue
            expanding_count += 1
            d = 3 ** a - 2 ** e
            for x in range(1, start_bound + 1):
                if e == 0:
                    # all-ones block of length 1 ("1"): no positive
                    # integer follows it twice (3x+1 is even), but
                    # phi itself stays integral; handled by parity:
                    ok, _ = follows_block(x, s + s)
                    if ok:
                        blowup_ok = False
                    continue
                bound = v2(d * x + rho) + 1
                value = Fraction(x)
                integral_all = True
                for _ in range(bound):
                    value = (3 ** a * value + rho) / 2 ** e
                    if value.denominator != 1 or value < 1:
                        integral_all = False
                        break
                if integral_all:
                    blowup_ok = False
    checker.check(
        f'expanding blowup (claim 3): every expanding no-11 block of '
        f'length <= {max_len} ({expanding_count} blocks), from every '
        f'start <= {start_bound}, leaves Z>=1 within v2(d x + rho) + 1 '
        f'phi-iterations (exact)', blowup_ok and expanding_count > 0)

    # -- leg 4: contracting blocks lock at integer fixed points only
    contract_ok = True
    locked = 0
    for length in range(2, max_len + 1):
        for s in no11_blocks(length):
            a, e, rho = block_affine(s)
            if not (sum(s) >= 1 and 2 ** e > 3 ** a):
                continue
            fixed = Fraction(rho, 2 ** e - 3 ** a)
            for x in range(1, min(start_bound, 200) + 1):
                value = Fraction(x)
                for _ in range(200):
                    value = (3 ** a * value + rho) / 2 ** e
                    if value.denominator != 1 or value < 1:
                        break
                else:
                    # stayed integral 200 rounds: must sit at x*
                    if value != fixed or fixed.denominator != 1:
                        contract_ok = False
                    locked += 1
    checker.check(
        f'contracting lock: iterates of any contracting block that '
        f'stay in Z>=1 for 200 rounds sit exactly on the integer '
        f'fixed point ({locked} locked instances found)',
        contract_ok and locked > 0)

    # -- leg 5: the 3n-1 cousin falsifier
    a, e, rho = block_affine((1, 0, 1, 0, 0), multiplier=3, offset=-1)
    d = 3 ** a - 2 ** e
    phi_5 = Fraction(3 ** a * 5 + rho, 2 ** e)
    checker.check(
        '3n-1 falsifier: block 10100 has rho = -5, d = 1, expanding '
        '(3^2 > 2^3), POSITIVE fixed point 5, and phi(5) = 5 exactly '
        '-- claim 3 correctly fails on 3n-1',
        (a, e, rho) == (2, 3, -5) and d == 1
        and Fraction(-rho, d) == 5 and phi_5 == 5)

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
