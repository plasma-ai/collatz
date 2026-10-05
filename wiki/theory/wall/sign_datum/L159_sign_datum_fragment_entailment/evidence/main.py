#!/usr/bin/env python3
"""Evidence for L159 (fragment entailment).

What this checks
----------------
1. R1 (mod-8 dichotomy): 3^N mod 8 = 3 for N odd, 1 for N even --
   in particular never 7 -- for all N up to the sweep bound.
2. R2 cap leg: v2(3^N + 1) = 2 for N odd, 1 for N even, both by
   the mod-8 route (all N in the sweep) and by direct bigint
   valuation (smaller range).
3. R2 minus leg: v2(3^N - 1) = 1 for N odd, 2 + v2(N) for N even,
   direct bigint valuation; the product-split identity
   v2(3^{2M} - 1) = v2(3^M - 1) + v2(3^M + 1) that drives the
   induction; the growth leg v2(3^{2^k} - 1) = 2 + k.
4. S_att flip (the consumption event): B = 2 bounds v2(3^N + 1)
   over the whole sweep, and for EVERY B up to the bound cap the
   explicit exponent N = 2^B has v2(3^N - 1) = 2 + B > B.
5. Theorem 2 floor: per-instance decidability -- modular
   exponentiation (the A0 route) agrees with bigint arithmetic on
   a spot grid of (N, k).
6. Lemma 4, on the fence: the two-cut iff (congruence cut + affine
   cut <=> odd positive child) with child-oddness automatic, both
   signs, over the fenced grid (odd v, sigma in [1, smax]) and the
   even-parent sigma = 0 stratum, where the iff also holds.
7. Lemma 4, off the fence: at odd parents with sigma = 0 the
   failure set (cuts hold, child not odd-positive) is EXACTLY
   {odd x == c (mod 6), x >= 3 + c}, both signs; least instance
   (7, 0, +1).
8. Sigma-parity forcing: on the fenced grid the admissible sigma
   at a fixed odd parent occupy a single parity class determined
   by (v mod 3, c), and parents divisible by 3 have no admissible
   sigma.

Exact integer arithmetic only; no floats. Deterministic.
Exit 0 iff all checks pass.

Runtime: ~0.1 s (--quick), ~0.15 s (default = full).
"""

import sys

from tools import Checker, evidence_parser


def v2(n):
    k = 0
    while n % 2 == 0:
        n //= 2
        k += 1
    return k


# --------------------------------------------------------------- legs

def check_r1(checker, nmax):
    """Leg 1: mod-8 dichotomy."""
    ok = all(pow(3, n, 8) == (3 if n % 2 else 1)
             for n in range(1, nmax + 1))
    checker.check(f'R1 mod-8 dichotomy: 3^N mod 8 = 3/1 by parity '
                  f'(never 7), N <= {nmax}', ok)


def check_r2(checker, nmax, ndirect, kmax):
    """Legs 2-3: LTE cap and minus legs."""
    cap_mod8 = all(v2(pow(3, n, 32) + 1) == (2 if n % 2 else 1)
                   for n in range(1, nmax + 1))
    checker.check(f'R2 cap leg via mod-32: v2(3^N + 1) = 2/1 by '
                  f'parity, N <= {nmax}', cap_mod8)
    p = 3
    cap = minus = split = True
    for n in range(1, ndirect + 1):
        if v2(p + 1) != (2 if n % 2 else 1):
            cap = False
        want = 1 if n % 2 else 2 + v2(n)
        if v2(p - 1) != want:
            minus = False
        if n % 2 == 0:
            m = n // 2
            if v2(p - 1) != v2(3 ** m - 1) + v2(3 ** m + 1):
                split = False
        p *= 3
    checker.check(f'R2 cap leg direct bigint, N <= {ndirect}', cap)
    checker.check(f'R2 minus leg v2(3^N - 1) = 1 / 2 + v2(N) direct '
                  f'bigint, N <= {ndirect}', minus)
    checker.check(f'R2 product-split identity v2(3^2M - 1) = '
                  f'v2(3^M - 1) + v2(3^M + 1), 2M <= {ndirect}', split)
    growth = all(v2(3 ** (2 ** k) - 1) == 2 + k
                 for k in range(1, kmax + 1))
    checker.check(f'R2 growth leg v2(3^(2^k) - 1) = 2 + k, '
                  f'k <= {kmax}', growth)


def check_flip(checker, nmax, bmax):
    """Leg 4: the S_att flip."""
    plus = all(v2(pow(3, n, 32) + 1) <= 2 for n in range(1, nmax + 1))
    checker.check(f'S_att(M_(3,+1)): v2(3^N + 1) <= 2 for all '
                  f'N <= {nmax} (B = 2 witnesses the bound)', plus)
    minus = all(v2(3 ** (2 ** b) - 1) == 2 + b > b
                for b in range(1, bmax + 1))
    checker.check(f'S_att(M_(3,-1)) refuted: for every B <= {bmax} '
                  f'the exponent N = 2^B has v2(3^N - 1) = 2 + B > B '
                  f'(truth value flips under the swap)', minus)


def check_floor(checker, grid):
    """Leg 5: A0 per-instance route vs bigint."""
    ok = all(pow(3, n, 2 ** k) == (3 ** n) % (2 ** k)
             for (n, k) in grid)
    checker.check(f'Theorem 2 floor: modular exponentiation agrees '
                  f'with bigint on {len(grid)} instances (N, k)', ok)


def odd_child(x, c):
    """The generation step: (x - c)/3 if it is an odd positive
    integer, else None."""
    if (x - c) % 3 == 0:
        u = (x - c) // 3
        if u >= 1 and u % 2 == 1:
            return u
    return None


def cuts(x, c):
    return x % 3 == c % 3 and x >= 3 + c


def check_lemma4(checker, vmax, smax, xmax):
    """Legs 6-7: the fenced two-cut iff and the off-fence failure
    set."""
    for c in (1, -1):
        fenced = True
        for v in range(1, vmax + 1, 2):
            for s in range(1, smax + 1):
                x = 2 ** s * v
                if (odd_child(x, c) is not None) != cuts(x, c):
                    fenced = False
        checker.check(f'Lemma 4 (c = {c:+d}) fenced two-cut iff, odd '
                      f'v <= {vmax}, sigma in [1, {smax}]: child '
                      f'exists odd-positive <=> congruence + affine '
                      f'cuts', fenced)
        even0 = all((odd_child(x, c) is not None) == cuts(x, c)
                    for x in range(2, xmax + 1, 2))
        checker.check(f'Lemma 4 (c = {c:+d}) even-parent sigma = 0 '
                      f'stratum, x <= {xmax}: iff holds', even0)
        failset = all(
            ((odd_child(x, c) is None) and cuts(x, c))
            == (x % 6 == c % 6 and x >= 3 + c)
            for x in range(1, xmax + 1, 2))
        checker.check(f'Lemma 4 (c = {c:+d}) sigma = 0 odd parents, '
                      f'x <= {xmax}: failure set is exactly '
                      f'{{odd x == c (mod 6), x >= 3 + c}}', failset)
    checker.check('Lemma 4 least instance (v, sigma, c) = (7, 0, +1): '
                  'cuts hold, child (7-1)/3 = 2 is even',
                  cuts(7, 1) and odd_child(7, 1) is None
                  and (7 - 1) // 3 == 2)


def check_parity_forcing(checker, vmax, smax):
    """Leg 8: the congruence cut forces sigma's parity."""
    for c in (1, -1):
        ok = True
        for v in range(1, vmax + 1, 2):
            admissible = {s % 2 for s in range(1, smax + 1)
                          if (2 ** s * v) % 3 == c % 3}
            if v % 3 == 0:
                if admissible:
                    ok = False
            elif len(admissible) != 1:
                ok = False
        checker.check(f'sigma-parity forcing (c = {c:+d}): admissible '
                      f'sigma at each odd parent v <= {vmax} occupy '
                      f'one parity class (none when 3 | v), '
                      f'sigma <= {smax}', ok)


# --------------------------------------------------------------- main

def main():
    arguments = evidence_parser(
        'Verify L159 (fragment entailment): mod-8 dichotomy, LTE '
        'legs, the S_att flip, the A0 floor, and the fenced two-cut '
        'lemma.').parse_args()
    quick = arguments.quick
    checker = Checker()
    nmax = 2 ** 12 if quick else 2 ** 14
    ndirect = 200 if quick else 400
    check_r1(checker, nmax)
    check_r2(checker, nmax, ndirect, kmax=10 if quick else 12)
    check_flip(checker, nmax, bmax=10 if quick else 12)
    check_floor(checker, grid=[(n, k)
                               for n in (1, 2, 7, 50, 333, 1000)
                               for k in (3, 8, 16, 32)])
    check_lemma4(checker,
                 vmax=499 if quick else 2001,
                 smax=10 if quick else 12,
                 xmax=2000 if quick else 4000)
    check_parity_forcing(checker,
                         vmax=499 if quick else 2001,
                         smax=10 if quick else 12)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
