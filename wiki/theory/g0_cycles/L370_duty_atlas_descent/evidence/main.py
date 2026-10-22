#!/usr/bin/env python3
"""Machine evidence for L370 (duty-atlas descent decoupling).

What this checks (all claim-bearing arithmetic exact -- integers and
Fractions, no floats):

1. Lemma D1 (rotation identity) 2^{a_1} S(rot_1 w) = 3 S(w) + Delta,
   exact on a deterministic battery of words, both Delta signs, and
   the shadow-transport identity S(u^L) Delta(u) = S(u) Delta(u^L).
2. Corollary D1' on the 3n-1 twin: the 17-cycle (17, 25, 37, 55, 41,
   61, 91), word (1,1,1,2,1,1,4), reproduced as exact rationals.
3. Lemma D2 (degeneracy): for periodic words the D1' orbit closes at
   the period, exact on a battery.
4. Lemma M: m(u^L) = L m(u) on a battery including seam-wrapping
   blocks.
5. THE FIXTURE (Theorem A on real integers): full enumeration of the
   twin cell (K, A) = (14, 22) -- 203,490 words, exactly 7 realized
   solutions, every one periodic u^2, every orbit closing after 7 odd
   steps with 7 distinct elements (orbit rung 2, word rung 4): the
   only realized descent sector in the corpus is a shadow.
6. Boundary arithmetic: m/L <= 91 for every m <= 183, L | m, L >= 2
   (exhaustive); rung 184 reachable only via (L, s) = (2, 92); the
   possibly-nonempty rung set R = {m : m/lpf(m) >= 92} has 63 members
   in [184, 300] (54 descent-empty), first odd member 279, with the
   printed odd tail.
7. The corner-window identification: certified CF layer of log2 3
   (bracket common-prefix; the corner cell is a convergent pair, the
   next CF term chain gives q45 = 4 q44 + q43), the certified Lambda
   bracket, floor(T) = 11235001691093021257301 from the T sandwich,
   and the W92* odd census 2999278727230463750030 (inclusive top
   (T, X*], the certified container of record;
   2999278727230463750029 strict-interior, the count under an
   additional boundary-integer kill), pinned to ~2^71.345 by exact
   power comparison.  The window top
   X* = 17233559145553948757361 is consumed as L230's certified
   closing price (ceil-enclosure exact there), not re-derived.

Exit 0 = every check green.  Runtime: about a second by default, with the
identity batteries at n = 5000 (the (14,22) enumeration dominates);
--quick narrows them ~10x, reduced coverage; --full is accepted and
runs the default.  The fused duty atlas itself (26,244 cells m = 92..105, 515
live windows; 751,847 cells to m = 112) is NOT re-run here: five
independent certified engines produced it and a full re-run costs
hours of compute; its stated outputs are recorded in the claim pages
and only their internal accounting identities are re-checked below.
"""

import argparse
import json
import pathlib
import random
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent / 'util'))

from descent_kernel import (A_CORNER, B, K_CORNER, SB, certified_cf,
                            compositions, convergents, delta,
                            descent_possible, min_period, orbit_from_word,
                            realize, rotate, rung, s_weight, t_sandwich)

#: L230's certified closing price ceil(X*) (the W92* window top)
X_STAR = 17233559145553948757361
#: the twin 17-cycle of the 3n-1 map and its word
TWIN_ORBIT = [17, 25, 37, 55, 41, 61, 91]
TWIN_WORD = (1, 1, 1, 2, 1, 1, 4)

CHECKS = []


def check(name, ok, detail=''):
    CHECKS.append((name, bool(ok), detail))
    status = 'ok' if ok else 'FAIL'
    print(f'[{status}] {name}' + (f' -- {detail}' if detail else ''))
    return ok


def random_word(rng, k_max=24):
    k = rng.randint(2, k_max)
    word = tuple(rng.choice((1, 1, 1, 2, 2, 3, 4, 6)) for _ in range(k))
    # both letter types, mostly; degenerate words are fine for D1
    return word


def leg_d1(rng, n):
    bad = 0
    for _ in range(n):
        w = random_word(rng)
        lhs = (1 << w[0]) * s_weight(rotate(w, 1))
        if lhs != 3 * s_weight(w) + delta(w):
            bad += 1
    check('D1 rotation identity (exact battery)', bad == 0,
          f'{n} words, both Delta signs, {bad} failures')


def leg_transport(rng, n):
    bad = 0
    for _ in range(n):
        u = random_word(rng, 10)
        el = rng.randint(2, 5)
        if s_weight(u * el) * delta(u) != s_weight(u) * delta(u * el):
            bad += 1
    check('shadow transport S(u^L) Delta(u) = S(u) Delta(u^L)', bad == 0,
          f'{n} pairs, {bad} failures')


def leg_twin_orbit():
    orb = orbit_from_word(list(TWIN_WORD), -1)
    ok = [f == x for f, x in zip(orb, TWIN_ORBIT)]
    real = realize(list(TWIN_WORD), -1)
    check('D1\' twin 17-cycle orbit exact', all(ok) and real == TWIN_ORBIT,
          'x_{r+1} = -S(rot_r w)/Delta reproduces (17,25,...,91)')


def leg_d2(rng, n):
    bad = 0
    for _ in range(n):
        u = random_word(rng, 8)
        el = rng.randint(2, 4)
        w = u * el
        orb = orbit_from_word(list(w), rng.choice((1, -1)))
        j = len(u)
        if any(orb[(r + j) % len(w)] != orb[r] for r in range(len(w))):
            bad += 1
    check('D2 early closure of periodic words (exact battery)', bad == 0,
          f'{n} periodic words, {bad} failures')


def leg_lemma_m(rng, n):
    bad = 0
    for _ in range(n):
        while True:
            u = random_word(rng, 10)
            if any(a >= 2 for a in u) and any(a == 1 for a in u):
                break
        el = rng.randint(2, 6)
        if rung(u * el) != el * rung(u):
            bad += 1
    check('Lemma M: m(u^L) = L m(u) (incl. seam wraps)', bad == 0,
          f'{n} (u, L) pairs, {bad} failures')


def leg_fixture():
    words = 0
    sols = []
    for w in compositions(14, 22):
        words += 1
        orbit = realize(list(w), -1)
        if orbit is not None:
            sols.append((w, orbit))
    ok_count = check('(14,22) twin enumeration: 203,490 words, 7 solutions',
                     words == 203490 and len(sols) == 7,
                     f'{words} words, {len(sols)} realized solutions')
    periodic = all(min_period(list(w)) == 7 for w, _ in sols)
    doubled = all(tuple(w[:7]) in {tuple(rotate(list(TWIN_WORD), r))
                                   for r in range(7)} for w, _ in sols)
    closes = all(len(set(orb)) == 7 and set(orb) == set(TWIN_ORBIT)
                 for _, orb in sols)
    rungs = all(rung(list(w)) == 4 and rung(list(w[:7])) == 2 for w, _ in sols)
    check('every solution is u^2 of a rotated twin 17-cycle word',
          ok_count and periodic and doubled,
          'min period 7; primitive root a rotation of (1,1,1,2,1,1,4)')
    check('every orbit closes at step 7 with 7 elements (rung 2, not 4)',
          closes and rungs, 'orbit = the 17-cycle; word rung 4, orbit rung 2')


def leg_boundary():
    worst = max(m // el for m in range(2, 184)
                for el in range(2, m + 1) if m % el == 0)
    check('sub-rung cap: max m/L over m <= 183, L | m, L >= 2 is 91',
          worst == 91, f'max = {worst} (at m = 182, L = 2)')
    ways_184 = [(el, 184 // el) for el in range(2, 185)
                if 184 % el == 0 and 184 // el >= 92]
    check('rung 184 reachable only via (L, s) = (2, 92)',
          ways_184 == [(2, 92)], f'{ways_184}')
    r_set = [m for m in range(184, 301) if descent_possible(m)]
    empty = [m for m in range(184, 301) if not descent_possible(m)]
    odd_r = [m for m in r_set if m % 2]
    tail = [m for m in empty if m % 2 and m > 279]
    check('R = {m : m/lpf(m) >= 92} on [184, 300]: 63 members, 54 empty',
          len(r_set) == 63 and len(empty) == 54 and min(r_set) == 184,
          f'{len(r_set)} possibly-nonempty, {len(empty)} descent-empty')
    check('first odd descent-possible rung is 279 = 3 * 93',
          odd_r and odd_r[0] == 279 and 279 == 3 * 93,
          f'odd members of R start {odd_r[:3]}')
    check('odd descent-empty tail above 279',
          tail == [281, 283, 287, 289, 293, 295, 299], f'{tail}')


def leg_cf():
    terms = certified_cf()
    convs = convergents(terms)
    pairs = {(p, q): i for i, (p, q) in enumerate(convs)}
    ok = (A_CORNER, K_CORNER) in pairs
    check('corner cell (A, K) is a certified CF convergent of log2 3',
          ok, f'{len(terms)} certified CF terms')
    if not ok:
        return
    i = pairs[(A_CORNER, K_CORNER)]
    dets = all(convs[j + 1][0] * convs[j][1] - convs[j][0] * convs[j + 1][1]
               == (-1) ** j for j in range(len(convs) - 1))
    check('unimodularity p_{j+1} q_j - p_j q_{j+1} = +-1 along the chain',
          dets)
    ok_next = (len(convs) > i + 2
               and terms[i + 2] == 4
               and convs[i + 2][1] == 4 * convs[i + 1][1] + convs[i][1])
    check('next-corner recurrence q\'\' = 4 q\' + q (CF term 4)', ok_next,
          f'q_next2 = {convs[i + 2][1] if len(convs) > i + 2 else "?"}')


def leg_window():
    t_lo, t_hi, lam_lo, lam_hi = t_sandwich()
    floor_t = t_hi >> SB
    check('T sandwich pins one integer floor', t_lo >> SB == floor_t,
          f'floor(T) = {floor_t}')
    check('floor(T) = 11235001691093021257301',
          floor_t == 11235001691093021257301)
    # Lambda bracket around the printed 8.900755e-23 (exact rationals)
    lo_ok = lam_lo * 10 ** 29 > 8900755 * (1 << B)
    hi_ok = lam_hi * 10 ** 29 < 8900756 * (1 << B)
    check('Lambda(q\') in (8.900755e-23, 8.900756e-23) certified',
          lo_ok and hi_ok)
    # W92* odd census from the certified floor and L230's window top:
    # odds in [a, b] number (b + 1)//2 - a//2; the window bottom T and
    # top X*_top are non-integers, so n > T is n >= floor(T) + 1 and
    # n <= X*_top is n <= X_STAR - 1 (strict-interior) or n <= X_STAR
    # (ceiling-included convention)
    def odds(a, b):
        return (b + 1) // 2 - a // 2

    interior = odds(floor_t + 1, X_STAR - 1)
    inclusive = odds(floor_t + 1, X_STAR)
    check('W92* odd census (strict-interior top) = 2999278727230463750029',
          interior == 2999278727230463750029, f'{interior}')
    check('W92* odd census (ceiling included) = 2999278727230463750030',
          inclusive == 2999278727230463750030, f'{inclusive}')
    n = interior
    check('census ~ 2^71.345: 2^713450 < n^10000 < 2^713460',
          (1 << 713450) < n ** 10000 < (1 << 713460))


def leg_atlas_accounting():
    razor = [0, 2, 2, 11, 19, 46, 80]
    occupied = [291, 458, 726, 1151, 1817, 2869, 4568]
    check('atlas extension accounting: 160 integer-empty RAZOR rows',
          sum(razor) == 160, f'per-rung m=106..112: {razor}')
    check('recorded extension rows: 12,294 LIVE + 261 RAZOR = 12,555',
          12294 + 261 == 12555)
    check('sector census m = 92..105: 515 = 266 coprime + 140 uncond '
          '+ 109 mod-[H]', 266 + 140 + 109 == 515,
          f'live occupancy m=106..112: {occupied}')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--quick', action='store_true',
                        help='~10x narrower identity batteries, reduced coverage')
    parser.add_argument('--full', action='store_true',
                        help='the default full batteries (accepted for recorded commands)')
    args = parser.parse_args()
    n = 500 if args.quick else 5000

    rng = random.Random(370)
    leg_d1(rng, n)
    leg_transport(rng, n)
    leg_twin_orbit()
    leg_d2(rng, n // 2)
    leg_lemma_m(rng, n)
    leg_fixture()
    leg_boundary()
    leg_cf()
    leg_window()
    leg_atlas_accounting()

    bad = [name for name, ok, _ in CHECKS if not ok]
    out = pathlib.Path(__file__).parent / 'output' / 'summary.json'
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(
        {'checks': len(CHECKS), 'failed': bad,
         'mode': 'quick' if args.quick else 'full'}, indent=2) + '\n')
    print(f'\n{len(CHECKS) - len(bad)}/{len(CHECKS)} checks green')
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
