#!/usr/bin/env python3
"""V8 independent attack on L432 (level-4 steered witness).

From-scratch verifier -- no code shared with the filed evidence
(explicit 81x81 transition matrix instead of the predecessor-sum
apply; DFS coloring instead of run memoization; own unfolding).

Legs:
  A. Rigidity re-derivation, both signs: availability, lift
     triples, partition, mod-243 integer realization (brute force
     over all residues).
  B. Certificate, both signs: schedule admissibility, v > 0,
     entrywise S^T v <= lam v via the explicit matrix, raw ratio
     == recorded lam_raw <= 44769/50000 < 1.
  C. Odd graph: acyclicity by 3-color DFS; longest path == 4.
  D. Cap: C0 = sum(v)/v[root]; root_size == ceil(C0/(1-lam)^2)
     computed exactly (and the value is NOT an integer, so the
     ceil is strict); size floor c/C0 in (91, 92); C0 matches the
     recorded era value ~56492.2195.
  E. Anchor: full multiplicative order of 2 mod 81 == 54.
  F. Mirror: sigma_+(a) = -sigma_-(-a), v_+(a) = v_-(-a).
  G. Decimal bound probe: (2*44769)^10000 < 50000^10000 * 2^8406
     AND the 8405 version FAILS (bound tight, not slack).
  H. Unfolding to depth 14 (evidence stops at 12): R1 laws, sizes
     >= 1, empirical min size vs c/C0 floor, A(e,o) <= C0 lam^L
     F(e,o), pushforward x_{L+1} = M x_L via the matrix, longest
     pure-odd run along tree paths == 4.
  I. Sensitivity probe (informational): for every admissible
     single-coordinate schedule swap, does the pinned v still
     certify lam entrywise? Reports the count (expected: few).
Exit 0 iff all pass/fail legs hold (I is informational).
"""

import json
import sys
from fractions import Fraction
from math import gcd
from pathlib import Path

ASSETS = Path(__file__).resolve().parent.parent / 'assets'
LAM = Fraction(44769, 50000)
failures = []


def check(label, ok):
    print(('[ok] ' if ok else '[FAIL] ') + label)
    if not ok:
        failures.append(label)


def lift_set(a, eps):
    return sorted(b for b in range(81) if (3 * b) % 81 == (2 * a - eps) % 81)


def matrix(schedule, eps):
    """Source-indexed S[src][dst]; returns transpose action M v."""
    S = [[Fraction(0)] * 81 for _ in range(81)]
    for a in range(81):
        S[a][2 * a % 81] += Fraction(1, 2)
        if a in schedule:
            S[a][schedule[a]] += Fraction(3, 2)
    return S


def apply_st(S, v):
    return [sum(S[b][a] * v[b] for b in range(81)) for a in range(81)]


def main():
    certs = {}
    for eps, name in ((-1, 'k4_m1_steer.json'), (1, 'k4_p1_steer.json')):
        certs[eps] = json.load(open(ASSETS / name))

    # ---- A. rigidity
    for eps in (-1, 1):
        avail = [a for a in range(81) if lift_set(a, eps)]
        check(f'A eps={eps}: 27 available, all == 2eps mod 3',
              len(avail) == 27 and all(a % 3 == (2 * eps) % 3 for a in avail))
        triples = [lift_set(a, eps) for a in avail]
        check(f'A eps={eps}: triples spaced 27, partition Z/81',
              all(t[1] - t[0] == 27 and t[2] - t[1] == 27 for t in triples)
              and sorted(b for t in triples for b in t) == list(range(81)))
        realize = True
        for a in avail:
            kids = set()
            for n in range(a, 3 * 81 * 81, 81):   # residues of a mod 81
                if (2 * n - eps) % 3 == 0:
                    kids.add(((2 * n - eps) // 3) % 81)
            realize &= kids == set(lift_set(a, eps))
        check(f'A eps={eps}: integer realization covers the lift triple',
              realize)

    results = {}
    for eps in (-1, 1):
        cert = certs[eps]
        tag = f'eps={eps}'
        schedule = {int(k): v for k, v in cert['schedule'].items()}
        avail = set(a for a in range(81) if lift_set(a, eps))
        # ---- B. certificate
        check(f'B {tag}: schedule on exactly the available classes, '
              'values admissible',
              set(schedule) == avail
              and all(b in lift_set(a, eps) for a, b in schedule.items()))
        v = [Fraction(n, cert['v_den']) for n in cert['v_num']]
        check(f'B {tag}: v is 81 strictly positive entries',
              len(v) == 81 and min(v) > 0)
        S = matrix(schedule, eps)
        image = apply_st(S, v)
        check(f'B {tag}: entrywise S^T v <= lam v at 44769/50000',
              all(image[a] <= LAM * v[a] for a in range(81)))
        raw = max(image[a] / v[a] for a in range(81))
        check(f'B {tag}: raw ratio == recorded and <= clean lam < 1',
              raw == Fraction(*cert['lam_raw']) and raw <= LAM < 1)
        results[eps] = (schedule, v, S)

        # ---- C. odd graph acyclicity + longest path (3-color DFS)
        color, depth = {}, {}

        def longest(a):
            if a not in avail:
                return 0
            if color.get(a) == 1:
                return None                      # back-edge: cycle
            if color.get(a) == 2:
                return depth[a]
            color[a] = 1
            sub = longest(schedule[a])
            if sub is None:
                return None
            color[a], depth[a] = 2, 1 + sub
            return depth[a]

        tops = [longest(a) for a in sorted(avail)]
        check(f'C {tag}: odd graph acyclic, longest pure-odd path == 4',
              None not in tops and max(tops) == 4)

    # ---- D. cap arithmetic (native sign only)
    schedule, v, S = results[-1]
    cert = certs[-1]
    c0 = sum(v) / v[1]
    cap = c0 / (1 - LAM) ** 2
    ceil_cap = -((-cap.numerator) // cap.denominator)
    check('D: cap not an integer; root_size == ceil(C0/(1-lam)^2) '
          '== 5161302',
          cap.denominator > 1 and ceil_cap == cert['root_size'] == 5161302)
    check('D: size floor c/C0 in (91, 92)',
          91 < Fraction(5161302) / c0 < 92)
    check('D: C0 matches the recorded era value 56492.2195...',
          Fraction(564922195, 10000) < c0 < Fraction(564922196, 10000))

    # ---- E. anchor: full order computation
    order, p = 1, 2 % 81
    while p != 1:
        p = p * 2 % 81
        order += 1
    check('E: multiplicative order of 2 mod 81 is exactly 54', order == 54)

    # ---- F. mirror
    sm, vm, _ = results[-1]
    sp, vp, _ = results[1]
    check('F: sigma_+(a) = -sigma_-(-a) mod 81',
          all(sp[(-a) % 81] == (-sm[a]) % 81 for a in sm))
    check('F: v_+(a) = v_-(-a)',
          all(vp[(-a) % 81] == vm[a] for a in range(81)))

    # ---- G. decimal-bound tightness
    lhs, mid = (2 * 44769) ** 10000, 50000 ** 10000
    check('G: (2 lam)^10000 < 2^8406 (integer powers)',
          lhs < mid * (1 << 8406))
    check('G: 8405 version FAILS (bound is tight)',
          not lhs < mid * (1 << 8405))

    # ---- H. unfolding to depth 14
    lam_pow = [LAM ** i for i in range(15)]
    x = [Fraction(0)] * 81
    x[1] = Fraction(1)
    level = [(1, Fraction(5161302), 0, 0, 0)]     # class, size, e, o, run
    laws = push = counts = True
    min_size = level[0][1]
    max_run = 0
    for depth_l in range(1, 15):
        nxt = []
        for a, s, e, o, run in level:
            nxt.append((2 * a % 81, 2 * s, e + 1, o, 0))
            if a in schedule:
                nxt.append((schedule[a], (2 * s + 1) / 3, e, o + 1, run + 1))
        x = apply_st(S, x)
        by_class = [Fraction(0)] * 81
        comps = {}
        for a, s, e, o, run in nxt:
            by_class[a] += Fraction(3 ** o, 2 ** (e + o))
            comps[(e, o)] = comps.get((e, o), 0) + 1
            laws &= s >= 1 and s >= 5161302 * Fraction(2 ** (e + o), 3 ** o)
            min_size = min(min_size, s)
            max_run = max(max_run, run)
        push &= by_class == x
        counts &= all(n <= c0 * lam_pow[e + o] * Fraction(2 ** (e + o), 3 ** o)
                      for (e, o), n in comps.items())
        level = nxt
    check('H: sizes >= 1 and >= c F(e,o) at every node to depth 14', laws)
    check('H: pushforward x_{L+1} = S^T x_L matches tree weights to 14',
          push)
    check('H: A(e,o) <= C0 lam^L F(e,o) at every composition to 14',
          counts)
    check('H: longest pure-odd run observed in tree == 4', max_run == 4)
    check('H: empirical min size >= c/C0 floor (~91.36)',
          min_size >= Fraction(5161302) / c0)
    print(f'    (depth-14 nodes: {len(level)}; min size '
          f'{float(min_size):.2f}; floor {float(5161302 / c0):.2f})')

    # ---- I. sensitivity probe (informational)
    still = 0
    for a in sorted(schedule):
        for b in lift_set(a, -1):
            if b == schedule[a]:
                continue
            mutated = dict(schedule)
            mutated[a] = b
            Sm = matrix(mutated, -1)
            im = apply_st(Sm, v)
            if all(im[i] <= LAM * v[i] for i in range(81)):
                still += 1
    print(f'    (I informational: {still}/54 single-coordinate admissible '
          'swaps still certify lam with the pinned v)')

    print('ALL LEGS PASS' if not failures else f'{len(failures)} FAILURES')
    return 1 if failures else 0


if __name__ == '__main__':
    sys.exit(main())
