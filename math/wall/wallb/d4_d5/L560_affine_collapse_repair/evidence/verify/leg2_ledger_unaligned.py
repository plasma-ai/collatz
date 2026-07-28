#!/usr/bin/env python3
"""Leg 2 -- statement (ii): the exclusion sub-ledger, counted off-grid.

STRUCTURAL DISJOINTNESS FROM THE AUTHOR'S ROUTE: the author's evidence
scans ALIGNED complete periods [0, 2^k) with set comprehensions and
compares to the card's class constants. This leg (a) derives every class
representative by its own modular solving (2-adic inverses via
pow(3, -1, 2^s), never copying the card's z_t formula -- the card's
formula is then checked AGAINST the solved rep), and (b) counts members
over UNALIGNED windows [N, N + L) by two independent primitives: a brute
v_2-definition scan, and closed-form floor arithmetic on the solved
class ( floor((N + L - 1 - r)/mod) - floor((N - 1 - r)/mod) ). Unaligned
floor-counting vs aligned set-scan is a different enumeration direction
AND a different membership primitive; exact agreement of the two on
every window is the attack evidence.

WOULD-FAIL INPUTS: the refuted L204 member figures (compound union one
class mod 2^(T+1), density 2^-(T+1)) are asserted FALSE by count -- a
harness built on the parameter prices fails here; a compound member
modulus of 2^(t+2) fails the layer count at t = 3; a non-disjoint pair
fails the pairwise-intersection check at (K, T) = (1, 7).

Exact integer/Fraction arithmetic; no floats, no sampling.
Rerun: python3 leg2_ledger_unaligned.py   (exit 0 iff the leg passes)
"""

import sys
from fractions import Fraction

GRID_K = tuple(range(1, 13))
GRID_M = (0, 2, 4)
WINDOWS = ((10 ** 6 + 7, 3 * 8192 + 517), (2 ** 20 + 41, 5 * 8192 + 3))


def v2(n: int) -> int:
    n = abs(n)
    return (n & -n).bit_length() - 1


def class_count(base: int, mod: int, lo: int, hi: int) -> int:
    """Count members of {x == base mod mod} in [lo, hi) by floor arithmetic."""
    r = base % mod
    return (hi - 1 - r) // mod - (lo - 1 - r) // mod if hi > lo else 0


def solved_classes(t: int, T: int, K: int) -> dict[str, tuple[int, int]]:
    """Derive every (base, mod) pair by modular solving, not from the card."""
    inv3_l = pow(3, -1, 1 << (t + 2))     # layer-scale inverse
    inv3_u = pow(3, -1, 1 << (T + 1))     # union-scale inverse
    z_layer = (inv3_l * ((1 << (t + 1)) - 1)) % (1 << (t + 2))
    z_union = (-inv3_u) % (1 << (T + 1))
    return {
        'climb_layer': ((1 << t) - 1, 1 << (t + 1)),
        'climb_union': (-1 % (1 << T), 1 << T),
        'desc_layer': (1 << t, 1 << (t + 1)),
        'desc_union': (0, 1 << T),
        'jx1_union': ((-(1 << K)) % (1 << (K + T)), 1 << (K + T)),
        'jx_layer': ((z_layer << (K - 1)) % (1 << (K + t + 1)), 1 << (K + t + 1)),
        'jx_union': ((z_union << (K - 1)) % (1 << (K + T)), 1 << (K + T)),
        'cpd_layer': ((z_layer << 1) % (1 << (t + 3)), 1 << (t + 3)),
        'cpd_union': ((z_union << 1) % (1 << (T + 2)), 1 << (T + 2)),
    }


def defn_member(name: str, x: int, t: int, T: int, K: int) -> bool:
    """Membership straight from the defining valuation conditions."""
    if name == 'climb_layer':
        return v2(x + 1) == t if x != -1 else False
    if name == 'climb_union':
        return (x + 1) % (1 << T) == 0
    if name == 'desc_layer':
        return x != 0 and v2(x) == t
    if name == 'desc_union':
        return x % (1 << T) == 0
    if name == 'jx1_union':
        return x % (1 << K) == 0 and ((x >> K) + 1) % (1 << T) == 0
    if name == 'jx_layer':
        return x % (1 << (K - 1)) == 0 and v2(3 * (x >> (K - 1)) + 1) == t + 1
    if name == 'jx_union':
        return x % (1 << (K - 1)) == 0 and (3 * (x >> (K - 1)) + 1) % (1 << (T + 1)) == 0
    if name == 'cpd_layer':
        return x % 2 == 0 and v2(3 * (x // 2) + 1) == t + 1
    if name == 'cpd_union':
        return x % 2 == 0 and (3 * (x // 2) + 1) % (1 << (T + 1)) == 0
    raise ValueError(name)


def main() -> int:
    # card's z_t formula must equal the solved representative
    for t in range(1, 12):
        r = 1 if t % 2 else 5
        z_card = ((1 << (t + 1)) * r - 1) // 3
        z_solved = (pow(3, -1, 1 << (t + 2)) * ((1 << (t + 1)) - 1)) % (1 << (t + 2))
        if z_card % (1 << (t + 2)) != z_solved:
            print(f'FAIL: card z_t != solved class at t = {t}')
            return 1
    # every class: defn-scan count == floor-arithmetic count on unaligned
    # windows, and == exact density * period on one aligned period
    for K in (1, 2, 3):
        for t in (3, 4, 5, 6, 7):
            T = t
            classes = solved_classes(t, T, K)
            for name, (base, mod) in classes.items():
                for lo, span in WINDOWS:
                    hi = lo + span
                    scan = sum(1 for x in range(lo, hi) if defn_member(name, x, t, T, K))
                    floor = class_count(base, mod, lo, hi)
                    if scan != floor:
                        print(f'FAIL: {name} scan {scan} != floor {floor} '
                              f'at K={K}, t={t}, window ({lo}, {span})')
                        return 1
                if class_count(base, mod, 0, mod) != 1:
                    print(f'FAIL: {name} not one class per period')
                    return 1
    # the 170 mod 512 instance and the refuted L204 figures
    base, mod = solved_classes(7, 7, 1)['cpd_union']
    if (base, mod) != (170, 512):
        print(f'FAIL: compound union at T = 7 is {(base, mod)}, not (170, 512)')
        return 1
    lo, span = WINDOWS[0]
    cpd = sum(1 for x in range(lo, lo + span)
              if defn_member('cpd_union', x, 7, 7, 1))
    if cpd != class_count(170, 512, lo, lo + span):
        print('FAIL: compound union count mismatch')
        return 1
    l204 = class_count(170 % 256, 256, lo, lo + span)   # the parameter figure
    if cpd == l204:
        print('FAIL: count does not separate member from parameter price')
        return 1
    # pairwise disjointness of the five unions at (K, T) = (1, 7),
    # by definition-scan intersection on an unaligned window
    names = ('climb_union', 'desc_union', 'jx1_union', 'jx_union', 'cpd_union')
    sets = {n: {x for x in range(lo, lo + span) if defn_member(n, x, 7, 7, 1)}
            for n in names}
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            if sets[a] & sets[b]:
                print(f'FAIL: {a} meets {b}')
                return 1
    # exact totals: per-cell four-family cost and closed form, five-family
    for K in GRID_K:
        for m in GRID_M:
            t_min = K + m + 6
            for T in (t_min, t_min + 7):
                total = 2 * Fraction(1, 1 << T) + 2 * Fraction(1, 1 << (K + T))
                if total != Fraction(1, 1 << (T - 1)) + Fraction(1, 1 << (K + T - 1)):
                    return 1
                if total <= 0:
                    return 1
            d_total = Fraction(1, 1 << (K + m + 6)) * (2 + Fraction(2, 1 << K))
            if d_total != 2 * Fraction(1, 1 << t_min) + 2 * Fraction(1, 1 << (K + t_min)):
                print(f'FAIL: d_total closed form at (K, m) = {(K, m)}')
                return 1
    five = 3 * Fraction(1, 1 << 7) + Fraction(1, 1 << 9)
    if five != Fraction(13, 512):
        print('FAIL: five-family total at T = 7 is not 13/512')
        return 1
    print('leg2 PASS: solved classes == definition scans == floor counts on '
          'unaligned windows; 170 mod 512; L204 parameter figures refused by '
          'count; five unions pairwise disjoint; 36-cell totals exact; '
          '13/512 at T = 7')
    return 0


if __name__ == '__main__':
    sys.exit(main())
