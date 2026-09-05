#!/usr/bin/env python3
"""V6 independent attack harness for L104 (sharpened floor 27/64).

Legs:
  A. c_* provenance: the constant parsed from the L104 statement,
     the L104 PROOF, and the L52 statement -- all three digit-exact
     equal; decimal enclosure re-certified independently.
  B. crossover, independent route: t* recomputed by direct integer
     63rd root of (b/(4a))^320 (Newton; the evidence uses binary
     search on the comparison -- different algorithm, same target),
     must equal the pinned 1869983658 with strict fail at t* - 1;
     dominance flip verified both sides; exponent identity
     27/64 - 9/40 = 63/320 by exact fractions.
  C. DEEP-BITE floor test (the region the evidence never reaches):
     with c_* ~ 3.74e-3 the floor first requires P >= 2 only at
     t = (1/c_*)^(64/27) ~ 5.7e5, beyond every evidence battery
     point; here box-closure counts (an undercount of P, a-fortiori
     valid) at the sparse bridge root m' = 2986 are pushed to
     t = 2^22, where the floor demands up to 3 predecessors -- the
     first non-vacuous exercise of the sharpened floor's growth.
     Non-vacuity is asserted (the demanded count really exceeds 1).
  D. sterile control extension: exact ray-only counts violate the
     27/64 floor at t = 2^40 and t = 2^80 for five sterile roots
     (pure integers); and the crossing threshold t ~ 5.7e5 is
     certified two-sided ((1/c_*)^(64/27) integer-bracketed).
  E. wide-battery consistency echo: all 201 bridge roots
     m' = 3m + 1 (m odd <= 401) pass the arrival check to 2^14.

Exit 0 iff all pass.
"""

import re
import sys
from fractions import Fraction
from pathlib import Path

ROOT = next(
    parent for parent in Path(__file__).resolve().parents
    if (parent / "collatz").is_dir() and (parent / "tools").is_dir()
)
L104 = ROOT / 'collatz/theory/g2_divergence/b1/L104_sharpened_power_floor'
L52 = ROOT / 'collatz/theory/g2_divergence/b1/L52_predecessor_floor_sharpened'

FAILS = []


def check(name, ok, note=''):
    print(f'  [{"ok" if ok else "FAIL"}] {name}' + (f' -- {note}' if note else ''))
    if not ok:
        FAILS.append(name)


def c_step(n):
    return n // 2 if n % 2 == 0 else 3 * n + 1


def parse_cstar(text):
    m = re.search(r'c_\* = (\d+) */ *(\d+)', text)
    return (int(m.group(1)), int(m.group(2))) if m else None


def inth_root(n, k):
    if n == 0:
        return 0
    x = 1 << ((n.bit_length() + k - 1) // k + 1)
    while True:
        y = ((k - 1) * x + n // x ** (k - 1)) // k
        if y >= x:
            return x
        x = y


def box_count(mp, box):
    """P*_{mp}(box) by backward BFS pruned at box (undercount of P)."""
    seen = {mp}
    stack = [mp]
    while stack:
        v = stack.pop()
        p = 2 * v
        if p <= box and p not in seen:
            seen.add(p)
            stack.append(p)
        if (v - 1) % 3 == 0:
            u = (v - 1) // 3
            if u > 0 and u % 2 == 1 and u <= box and u not in seen:
                seen.add(u)
                stack.append(u)
    return sorted(seen)


def main():
    print('== A. c_* provenance ==')
    idx = parse_cstar((L104 / '_index.md').read_text())
    prf = parse_cstar((L104 / '_proof.md').read_text())
    l52 = parse_cstar((L52 / '_index.md').read_text())
    pinned = (8095023335726428583502783, 2166063406385685928716795904)
    check('c_* digit-exact across L104 statement, L104 PROOF, L52 '
          'statement', idx == prf == l52 == pinned)
    a, b = pinned
    check('enclosure 3.7371e-3 < c_* < 3.7373e-3 (independent cross-'
          'mult)', 37371 * b < a * 10 ** 7 < 37373 * b)
    check('tighter: 3.7372e-3 enclosure to 5 digits',
          37372 * b < a * 10 ** 7 < 37373 * b)

    print('== B. crossover, independent route ==')
    check('exponent identity 27/64 - 9/40 = 63/320 (Fractions)',
          Fraction(27, 64) - Fraction(9, 40) == Fraction(63, 320))
    # t* = least integer t with t^63 >= (b/(4a))^320:
    num, den = b ** 320, (4 * a) ** 320
    floor_root = inth_root(num // den, 63)
    # exactness care at the boundary: t* = floor_root if
    # floor_root^63 * den >= num else floor_root + 1
    t_star = floor_root if floor_root ** 63 * den >= num else floor_root + 1
    check('t* by direct integer 63rd root = 1869983658',
          t_star == 1869983658, f'got {t_star}')
    check('strict flip: t*-1 fails, t* holds (dominance both sides)',
          (t_star - 1) ** 63 * den < num and t_star ** 63 * den >= num)
    check("decimalization honest: '~1.87e9' with t* = 1.86998e9",
          1_869_000_000 < t_star < 1_870_000_000)

    print('== C. deep-bite floor test at the sparse root ==')
    mp = 2986  # bridge image of m = 995 (odd), 3 nmid 2986
    check('root hygiene: 2986 = 3*995+1, even, == 1 (mod 3)',
          mp == 3 * 995 + 1 and mp % 2 == 0 and mp % 3 == 1)
    box = mp * 2 ** 22
    arrivals = box_count(mp, box)
    a64, b64 = a ** 64, b ** 64
    lhs_const = b64 * mp ** 27
    ok_fl = mp in arrivals
    # only indices i with i < demand-at-box-edge can ever fail; the
    # demand at the edge is < 4 (checked below), so i in {1, 2, 3}
    # are the only binding checks -- all larger i pass a fortiori.
    for i in range(1, min(4, len(arrivals))):
        p = arrivals[i]
        if p <= mp:
            continue
        if i ** 64 * lhs_const < a64 * p ** 27:
            ok_fl = False
    demand_below_4 = 4 ** 64 * lhs_const >= a64 * box ** 27
    # tail at the box edge
    if len(arrivals) ** 64 * lhs_const < a64 * box ** 27:
        ok_fl = False
    # non-vacuity: the floor's demand at the box edge exceeds 2
    demand_exceeds_2 = 2 ** 64 * lhs_const < a64 * box ** 27
    check('binding-index reduction valid: demand at box edge < 4',
          demand_below_4)
    check(f'floor holds at box-closure resolution to t = 2^22 '
          f'(P* = {len(arrivals)})', ok_fl)
    check('non-vacuous: floor demands > 2 at the box edge '
          '(first count >= 3 exercise of this floor anywhere)',
          demand_exceeds_2)

    print('== D. sterile control extension ==')
    ok_st = True
    for y in (3, 9, 21, 27, 45):
        for e in (40, 80):
            count = e + 1  # ray-only exact count at x = y 2^e
            # violation: count < c_* (2^e)^(27/64)
            # <=> (count b)^64 < a^64 2^(27 e)
            if not (count * b) ** 64 < a ** 64 * 2 ** (27 * e):
                ok_st = False
    check('sterile ray counts violate the floor at t = 2^40 AND '
          't = 2^80, five roots', ok_st)
    # two-sided bracket of the bite threshold (1/c_*)^(64/27):
    t_bite = inth_root(b ** 64 // a ** 64, 27)
    check('bite threshold (1/c_*)^(64/27) integer-bracketed in '
          '(5.6e5, 5.8e5) -- all evidence battery points sit below',
          560_000 < t_bite < 580_000, f't_bite ~ {t_bite}')

    print('== E. wide-battery consistency echo ==')
    ok_bat = True
    x_max = 2 ** 14
    for m in range(1, 402, 2):
        mp2 = 3 * m + 1
        cache = {}
        arr = []
        for cand in range(1, x_max + 1):
            path, v, hit = [], cand, None
            for _ in range(10 ** 4):
                if v == mp2:
                    hit = True
                    break
                if v in cache:
                    hit = cache[v]
                    break
                path.append(v)
                if v == 1 and mp2 not in (1, 2, 4):
                    hit = False
                    break
                v = c_step(v)
            if hit is None:
                hit = False
            for u in path:
                cache[u] = hit
            if hit:
                arr.append(cand)
        if mp2 not in arr:
            ok_bat = False
            break
        # demand at X = 2^14 never reaches 1 (t <= 4096 gives demand
        # c_* t^(27/64) < 0.13), so only the P >= 1 membership and
        # the tail can bind; check first three indices anyway.
        for i in range(1, min(4, len(arr))):
            p = arr[i]
            if p <= mp2:
                continue
            if i ** 64 * b64 * mp2 ** 27 < a64 * p ** 27:
                ok_bat = False
        if len(arr) ** 64 * b64 * mp2 ** 27 < a64 * x_max ** 27:
            ok_bat = False
        if not ok_bat:
            break
    check('all 201 bridge roots pass the arrival check to 2^14',
          ok_bat)

    print()
    if FAILS:
        print(f'{len(FAILS)} FAILURES: {FAILS}')
        return 1
    print('ALL ATTACK CHECKS PASS')
    return 0


if __name__ == '__main__':
    sys.exit(main())
