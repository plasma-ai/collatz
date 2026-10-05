#!/usr/bin/env python3
"""L159 attack A (menu leg): shortcut-free LTE recompute, Lemma 4
fence sweep with mutants, sign-swap twin control.

Attack surfaces (all exact integer arithmetic, no floats):
1. Shortcut-free LTE: v2(3^N +- 1) by FULL bigint (3^N computed in
   full, no pow-mod anywhere on the verdict path), N <= bound;
   product-split identity on every even N; growth leg N = 2^k; then
   the mod-8 dichotomy recovered as a corollary of the direct
   values (3^N % 8 from the full bigint).
2. Lemma 4 fence: off-fence failure set == {odd x == c (mod 6),
   x >= 3 + c} EXACTLY, both signs; least instance (7, 0, +1);
   even-parent sigma = 0 stratum iff HOLDS (fence not over-tight);
   mutants (affine cut -> 1, -> 3 - c; congruence cut -> -c mod 3)
   each rejected by an on-fence counterexample.
3. Sign-swap twin: plus-side cap over the sweep; minus side for
   EVERY B <= cap via N = 2^B bigint valuation; sigma-parity
   forcing both signs (one parity class per odd parent 3 !| v,
   consecutive admissible sigma differ by 2, never 1; 3 | v none).

Exit 0 = attack failed to refute (all checks green).
"""

import argparse
import sys

FAIL = []


def check(name, ok):
    print(('PASS' if ok else 'FAIL'), name)
    if not ok:
        FAIL.append(name)


def v2(n):
    k = 0
    while n % 2 == 0:
        n //= 2
        k += 1
    return k


def leg1_lte(nmax, kmax):
    p = 3  # 3^N as full bigint, built incrementally
    cap = minus = split = mod8 = True
    pows = {}
    for n in range(1, nmax + 1):
        pows[n] = p
        if v2(p + 1) != (2 if n % 2 else 1):
            cap = False
        if v2(p - 1) != (1 if n % 2 else 2 + v2(n)):
            minus = False
        if n % 2 == 0:
            m = n // 2
            if v2(p - 1) != v2(pows[m] - 1) + v2(pows[m] + 1):
                split = False
        if p % 8 != (3 if n % 2 else 1) or p % 8 == 7:
            mod8 = False
        p *= 3
    check(f'LTE cap leg direct bigint N <= {nmax}', cap)
    check(f'LTE minus leg 1 / 2 + v2(N) direct bigint N <= {nmax}',
          minus)
    check(f'product-split identity on every even N <= {nmax}', split)
    check(f'mod-8 dichotomy recovered from direct values (7 never '
          f'attained) N <= {nmax}', mod8)
    growth = all(v2(3 ** (2 ** k) - 1) == 2 + k
                 for k in range(1, kmax + 1))
    check(f'growth leg v2(3^(2^k) - 1) = 2 + k, k <= {kmax}', growth)


def odd_child(x, c):
    if (x - c) % 3 == 0:
        u = (x - c) // 3
        if u >= 1 and u % 2 == 1:
            return u
    return None


def leg2_fence(xmax, vmax, smax):
    for c in (1, -1):
        # off-fence failure set, exact both directions
        failset = all(
            ((odd_child(x, c) is None)
             and x % 3 == c % 3 and x >= 3 + c)
            == (x % 6 == c % 6 and x >= 3 + c)
            for x in range(1, xmax + 1, 2))
        check(f'off-fence failure set exact (c = {c:+d}) '
              f'odd x <= {xmax}', failset)
        # even-parent sigma = 0 stratum: iff holds (fence minimal)
        even0 = all(
            (odd_child(x, c) is not None)
            == (x % 3 == c % 3 and x >= 3 + c)
            for x in range(2, xmax + 1, 2))
        check(f'even-parent sigma = 0 stratum iff holds '
              f'(c = {c:+d}) x <= {xmax}', even0)
        # mutants: each must break the fenced iff somewhere
        grid = [2 ** s * v for v in range(1, vmax + 1, 2)
                for s in range(1, smax + 1)]
        mut_affine1 = any(
            (odd_child(x, c) is not None)
            != (x % 3 == c % 3 and x >= 1) for x in grid) or any(
            ((odd_child(x, c) is None)
             and x % 3 == c % 3 and x >= 1)
            != (x % 6 == c % 6 and x >= 3 + c)
            for x in range(1, xmax + 1, 2))
        coincide1 = all(
            (x % 3 == c % 3 and x >= 1)
            == (x % 3 == c % 3 and x >= 3 + c)
            for x in range(1, xmax + 1))
        check(f'mutant affine cut 3 + c -> 1 rejected or verified '
              f'coincident on the class (c = {c:+d})',
              mut_affine1 or coincide1)
        mut_affine2 = any(
            (odd_child(x, c) is not None)
            != (x % 3 == c % 3 and x >= 3 - c) for x in grid)
        # 3 - c differs from 3 + c only by 2; at c = -1 threshold 4
        # vs 2: even x = 2 not on odd-v fenced grid, so also probe
        # the even stratum for this mutant.
        mut_affine2 |= any(
            ((odd_child(x, c) is None)
             and x % 3 == c % 3 and x >= 3 - c)
            != (x % 6 == c % 6 and x >= 3 + c)
            for x in range(1, xmax + 1, 2))
        coincide2 = all(
            (x % 3 == c % 3 and x >= 3 - c)
            == (x % 3 == c % 3 and x >= 3 + c)
            for x in range(1, xmax + 1))
        check(f'mutant affine cut 3 + c -> 3 - c rejected or '
              f'verified coincident on the class (c = {c:+d})',
              mut_affine2 or coincide2)
        mut_cong = any(
            (odd_child(x, c) is not None)
            != (x % 3 == (-c) % 3 and x >= 3 + c) for x in grid)
        check(f'mutant congruence cut c -> -c rejected (c = {c:+d})',
              mut_cong)
    check('least off-fence instance at c = +1 is (7, 0, +1), '
          'child 2',
          odd_child(7, 1) is None and 7 % 3 == 1 and 7 >= 4
          and (7 - 1) // 3 == 2
          and not any(
              (odd_child(x, 1) is None) and x % 3 == 1 and x >= 4
              for x in range(1, 7, 2)))
    check('least off-fence instance at c = -1 is (5, 0, -1), '
          'child 2 (NOTE: smaller than (7, 0, +1) -- check page '
          'wording scopes least-instance to c = +1)',
          odd_child(5, -1) is None and 5 % 3 == 2 and 5 >= 2
          and (5 + 1) // 3 == 2
          and not any(
              (odd_child(x, -1) is None) and x % 3 == 2 and x >= 2
              for x in range(1, 5, 2)))


def leg3_swap(nmax, bmax, vmax, smax):
    plus = all(v2(3 ** n + 1) <= 2 for n in range(1, nmax + 1))
    check(f'plus side: v2(3^N + 1) <= 2 all N <= {nmax} '
          f'(B = 2 witnesses)', plus)
    minus = all(v2(3 ** (2 ** b) - 1) == 2 + b
                for b in range(1, bmax + 1))
    check(f'minus side: EVERY B <= {bmax} defeated by N = 2^B '
          f'(v2 = 2 + B > B)', minus)
    for c in (1, -1):
        ok = True
        for v in range(1, vmax + 1, 2):
            adm = [s for s in range(1, smax + 1)
                   if (2 ** s * v) % 3 == c % 3]
            if v % 3 == 0:
                ok &= not adm
            else:
                ok &= len({s % 2 for s in adm}) == 1
                ok &= all(b - a == 2
                          for a, b in zip(adm, adm[1:]))
        check(f'sigma-parity forcing mirrors (c = {c:+d}): one '
              f'parity class, gaps exactly 2, none at 3 | v '
              f'(v <= {vmax}, s <= {smax})', ok)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--quick', action='store_true')
    q = ap.parse_args().quick
    leg1_lte(nmax=400 if q else 3000, kmax=10 if q else 14)
    leg2_fence(xmax=2000 if q else 10000,
               vmax=201 if q else 999,
               smax=8 if q else 12)
    leg3_swap(nmax=400 if q else 3000,
              bmax=10 if q else 14,
              vmax=201 if q else 999,
              smax=8 if q else 12)
    if FAIL:
        print(f'{len(FAIL)} FAILURES -- possible refutation')
        return 1
    print('attack failed to refute: all checks green')
    return 0


if __name__ == '__main__':
    sys.exit(main())
