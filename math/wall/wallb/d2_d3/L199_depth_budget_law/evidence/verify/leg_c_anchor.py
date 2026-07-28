#!/usr/bin/env python3
"""Leg C — anchor-class sharpness, derivation-first.

L199 boundary sharpness under attack: the anchor class
C_n = {x == 2^n - 1 mod 2^n} class-guarantees word 1^(n-1) plus an odd
endpoint (k + d = n, one past the budget n - 1) with exactly one block
member 2^n - 1 per scale, and the mod 2^(n+e) variant pins word
1^(n-1) plus an endpoint congruence mod 2^(e+1) (excess e + 1,
unbounded) while keeping its one member.

Route: this leg checks the verifier's own RE-DERIVATION, stronger than
the author's spot checks — (i) the descent congruence
T^i(x) == -1 mod 2^(n-i) for every i <= n - 1 (the reason the word is
all-ones), asserted at every step of the orbit, n up to 24, lifts j up
to 7 (author: n <= 16, j in {0, 1, 2, 5}); (ii) the proof's affine
line 2^(n-1) * T^(n-1)(x) = 3^(n-1) * x + c(1^(n-1)) checked as an
exact integer identity; (iii) the variant's endpoint SHIFT law checked
exactly — endpoint(x + j 2^(n+e)) - endpoint(x) = 3^(n-1) j 2^(e+1) —
which implies (and is stronger than) the claimed congruence mod
2^(e+1); (iv) one-member-per-block by floor arithmetic, not
enumeration.

What would make this leg fail: if the anchor word broke at any lift
(some T^i even), the descent assert dies; if the proof's affine
constant or the 2-adic bookkeeping in the variant were off by one
power of 2, the exact identities (ii)/(iii) fail; if the class had 0
or 2 block members at some n, (iv) fails.

Exact integer arithmetic; deterministic. Rerun: python3 leg_c_anchor.py
"""

import sys


def t_map(x):
    return (3 * x + 1) >> 1 if x & 1 else x >> 1


def members(r, m, lo, hi):
    return (hi - 1 - r) // m - (lo - 1 - r) // m


def affine_c_all_ones(k):
    """c for word 1^k in T^k(x) = (3^k x + c)/2^k, by the recursion."""
    c = 0
    for i in range(k):
        c = 3 * c + (1 << i)
    return c


def main():
    all_ok = True

    # (i) + (ii): descent congruence and the proof's affine line
    for n in (8, 12, 16, 20, 24):
        ok = True
        c = affine_c_all_ones(n - 1)
        for j in range(8):
            x0 = ((1 << n) - 1) + j * (1 << n)
            x = x0
            for i in range(n - 1):
                # descent: T^i(x0) == -1 mod 2^(n-i), hence odd
                ok = ok and (x + 1) % (1 << (n - i)) == 0 and x & 1
                x = t_map(x)
            # affine identity for word 1^(n-1), exact
            ok = ok and (1 << (n - 1)) * x == 3 ** (n - 1) * x0 + c
            # endpoint odd (the d = 1 bit of the anchor's guarantee)
            ok = ok and x & 1
        # (iv) exactly one block member, floor arithmetic
        lo, hi = 1 << (n - 1), 1 << n
        r = ((1 << n) - 1) % (1 << n)
        ok = ok and members(r, 1 << n, lo, hi) == 1
        all_ok = all_ok and ok
        print(f'  [{"ok" if ok else "FAIL"}] anchor n = {n}: descent '
              'congruence at every step, affine identity, odd '
              'endpoint, one block member (lifts j = 0..7)')

    # (iii): the variant's exact endpoint shift law
    for n, e in ((12, 5), (12, 12), (16, 20)):
        ok = True
        x_star = (1 << n) - 1
        mod = 1 << (n + e)
        base = x_star
        endb = base
        for _ in range(n - 1):
            endb = t_map(endb)
        for j in (1, 3, 7):
            x = x_star + j * mod
            end = x
            for _ in range(n - 1):
                end = t_map(end)
            # exact shift: 3^(n-1) * j * 2^(e+1)
            ok = ok and end - endb == 3 ** (n - 1) * j * (1 << (e + 1))
        # one block member for the variant class too
        lo, hi = 1 << (n - 1), 1 << n
        ok = ok and members(x_star % mod, mod, lo, hi) == 1
        all_ok = all_ok and ok
        print(f'  [{"ok" if ok else "FAIL"}] variant n = {n}, e = {e}: '
              'exact endpoint shift 3^(n-1) j 2^(e+1) (implies the mod '
              '2^(e+1) congruence), one block member')

    print('LEG C: ' + ('PASS' if all_ok else 'FAIL'))
    return 0 if all_ok else 1


if __name__ == '__main__':
    sys.exit(main())
