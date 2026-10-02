#!/usr/bin/env python3
"""Reviewer's independent leg for L2 (fresh-context review).

Structurally different routes from evidence/main.py:

A. Cycles found by INTEGER enumeration (every nonzero x with |x| <= B is
   iterated under T until it returns or escapes), not by seeding the four
   known fixtures. Every cycle found is then tested in every rotation and
   for traversal periods 1x, 2x, 3x the minimal one; rho is computed by
   the explicit positional sum AND by the affine composite on x_0 = 0
   (rho = 2^n * y_n when y_0 = 0), which never touches the recurrence.
B. Consequence (c) by BITMASK enumeration of all 2^n words, k = 0..n,
   computing per-(n, k) argmin / argmax SETS and checking uniqueness of
   the extremizers against the closed forms (not a per-set iff test).
C. Factorization identity for k <= 400 and as a polynomial identity.
D. Consequence (d) on every positive cycle found in A, plus the negative
   counter-instances showing the Z+ restriction is needed.
E. Remark (integrality forces parity match) as a SET EQUALITY per n:
   {nonzero integral realizers of length-n words} ==
   {nonzero x with |x| <= B_n and T^n(x) = x}, with B_n the (c)-bound.
F. (a)/(b) edge: no cycle with k = 0 exists among the integer-enumerated
   cycles, and every k = 0 word has realizer 0.

Exact arithmetic only. Exit 0 iff every check passes.
"""

import sys
from fractions import Fraction

FAILS = []


def check(name, ok, detail=''):
    tag = 'ok' if ok else 'FAIL'
    print(f'  [{tag}] {name}' + (f' -- {detail}' if detail and not ok else ''))
    if not ok:
        FAILS.append(name)
    return ok


def T(x):
    # shortcut map on the nonzero integers (Python % is floor-mod, so
    # parity is right for negatives; even branch divides exactly)
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


def rho_positional(word):
    q = [i for i, v in enumerate(word) if v == 1]
    k = len(q)
    return sum(3 ** (k - i) * 2 ** q[i - 1] for i in range(1, k + 1))


def rho_affine_zero(word):
    # start the formal affine composite at 0: y_n = rho / 2^n exactly
    y = Fraction(0)
    for v in word:
        y = (3 ** v * y + v) / 2
    r = y * 2 ** len(word)
    assert r.denominator == 1
    return int(r)


# ---------------------------------------------------------------- A
def find_cycles(bound, step_cap=10_000, escape=10 ** 12):
    seen_in_cycle = set()
    cycles = []
    for x0 in range(-bound, bound + 1):
        if x0 == 0 or x0 in seen_in_cycle:
            continue
        x = T(x0)
        steps = 1
        while x != x0 and steps < step_cap and abs(x) < escape:
            x = T(x)
            steps += 1
        if x == x0:
            cyc = [x0]
            y = T(x0)
            while y != x0:
                cyc.append(y)
                y = T(y)
            cycles.append(cyc)
            seen_in_cycle.update(cyc)
    return cycles


def check_cycles():
    bound = 100_000
    cycles = find_cycles(bound)
    mins = sorted(min(c) for c in cycles)
    check(f'integer enumeration |x| <= {bound} finds exactly the four known '
          f'T-cycles (least elements {mins})',
          len(cycles) == 4 and sorted(len(c) for c in cycles) == [1, 2, 3, 11])
    all_ok = True
    detail = ''
    for cyc in cycles:
        p = len(cyc)
        for rot in range(p):
            base = cyc[rot:] + cyc[:rot]
            for mult in (1, 2, 3):
                trav = base * mult
                n = len(trav)
                x0 = trav[0]
                word = tuple(x % 2 for x in trav)
                k = sum(word)
                r1 = rho_positional(word)
                r2 = rho_affine_zero(word)
                eq = (x0 * (2 ** n - 3 ** k) == r1 == r2)
                a_ok = (k >= 1 and n >= 1)
                b_ok = ((2 ** n > 3 ** k) if x0 > 0 else (2 ** n < 3 ** k))
                # the traversal must really be a T-traversal of period n
                trav_ok = all(T(trav[i]) == trav[(i + 1) % n]
                              for i in range(n))
                if not (eq and a_ok and b_ok and trav_ok):
                    all_ok = False
                    detail = f'cycle {cyc} rot {rot} mult {mult}'
    check('cycle equation x_0 (2^n - 3^k) = rho_n, rho by positional sum and '
          'by affine composite from 0, on every rotation and 1x/2x/3x period '
          'of every cycle found; (a) k >= 1; (b) sign vs 2^n : 3^k',
          all_ok, detail)
    return cycles


# ---------------------------------------------------------------- B
def check_bounds_bitmask(max_n):
    bad = ''
    for n in range(1, max_n + 1):
        best = {}
        for mask in range(2 ** n):
            word = tuple((mask >> i) & 1 for i in range(n))
            k = sum(word)
            r = rho_positional(word)
            lo, hi, amin, amax = best.get(k, (None, None, set(), set()))
            if lo is None or r < lo:
                lo, amin = r, {word}
            elif r == lo:
                amin.add(word)
            if hi is None or r > hi:
                hi, amax = r, {word}
            elif r == hi:
                amax.add(word)
            best[k] = (lo, hi, amin, amax)
        for k, (lo, hi, amin, amax) in best.items():
            first = tuple([1] * k + [0] * (n - k))
            last = tuple([0] * (n - k) + [1] * k)
            if not (lo == 3 ** k - 2 ** k and hi == 2 ** (n - k) * (3 ** k - 2 ** k)
                    and amin == {first} and amax == {last}):
                bad = f'n={n} k={k} lo={lo} hi={hi} |amin|={len(amin)} |amax|={len(amax)}'
                break
        if bad:
            break
    check(f'(c) by bitmask over all 2^n words, n <= {max_n}, k = 0..n: min '
          f'and max of rho equal the closed forms and the extremizer SETS are '
          f'exactly {{all-first}} and {{all-last}} (uniqueness both ends)',
          not bad, bad)


# ---------------------------------------------------------------- C
def check_factorization():
    ok = all(sum(3 ** (k - i) * 2 ** (i - 1) for i in range(1, k + 1))
             == 3 ** k - 2 ** k for k in range(0, 401))
    ok2 = all(sum(a ** (k - i) * b ** (i - 1) for i in range(1, k + 1)) * (a - b)
              == a ** k - b ** k
              for a, b in ((3, 2), (5, 2), (7, 3), (10, -1))
              for k in range(0, 60))
    check('factorization identity k <= 400 (3, 2) and polynomial form on other '
          '(a, b) pairs', ok and ok2)


# ---------------------------------------------------------------- D
def check_min_normalization(cycles):
    positives = [c for c in cycles if c[0] > 0]
    negatives = [c for c in cycles if c[0] < 0]
    ok = bool(positives)
    for cyc in positives:
        xm = min(cyc)
        rot = cyc[cyc.index(xm):] + cyc[:cyc.index(xm)]
        n = len(rot)
        word = tuple(x % 2 for x in rot)
        k = sum(word)
        r = rho_positional(word)
        den = 2 ** n - 3 ** k
        lo = Fraction(3 ** k - 2 ** k, den)
        hi = Fraction(2 ** (n - k) * (3 ** k - 2 ** k), den)
        ok &= (xm % 2 == 1 and word[0] == 1 and den > 0
               and Fraction(r, den) == xm and lo <= xm <= hi)
        # the proof's remark that the upper bound is not attained needs k < n
        ok &= (k < n and xm < hi)
    check(f'(d) on every positive cycle found ({len(positives)}): x_min odd, '
          f'q_1 = 0, x_min = rho/(2^n - 3^k), transported bounds hold, k < n '
          f'and upper bound strict', ok)
    # scoping: on negative cycles the least element can be even (-10, -136)
    even_min = [min(c) for c in negatives if min(c) % 2 == 0]
    check(f'(d) scoping: negative cycles with an EVEN least element exist '
          f'({even_min}), so the Z+ restriction in (d) is necessary',
          len(even_min) >= 1)


# ---------------------------------------------------------------- E
def periodic_points(n, bound):
    out = set()
    for x in range(-bound, bound + 1):
        if x == 0:
            continue
        y = x
        for _ in range(n):
            y = T(y)
        if y == x:
            out.add(x)
    return out


def check_remark_set_equality(max_n):
    bad = ''
    total = 0
    for n in range(1, max_n + 1):
        realizers = set()
        for mask in range(2 ** n):
            word = tuple((mask >> i) & 1 for i in range(n))
            k = sum(word)
            den = 2 ** n - 3 ** k
            if den == 0:
                continue
            r = Fraction(rho_positional(word), den)
            if r.denominator == 1 and r != 0:
                realizers.add(int(r))
        # (c)-bound: |x_0| = rho / |2^n - 3^k| <= 2^(n-k) (3^k - 2^k) / 1
        b_n = max(2 ** (n - k) * (3 ** k - 2 ** k) for k in range(1, n + 1))
        pts = periodic_points(n, b_n)
        total += len(realizers)
        if realizers != pts:
            bad = f'n={n}: realizers-only {sorted(realizers - pts)[:5]}, periodic-only {sorted(pts - realizers)[:5]}'
            break
    check(f'remark + theorem as set equality, n <= {max_n}: nonzero integral '
          f'realizers of length-n words == nonzero x with T^n(x) = x within '
          f'the (c)-bound ({total} realizer instances)', not bad, bad)


# ---------------------------------------------------------------- F
def check_k_zero(cycles):
    check('(a): every integer-enumerated cycle has k >= 1 (no pure-halving cycle)',
          all(sum(x % 2 for x in c) >= 1 for c in cycles))
    check('k = 0 words: rho = 0 and the only solution of x (2^n - 1) = 0 is x = 0',
          all(rho_positional((0,) * n) == 0 and 2 ** n - 1 != 0
              for n in range(1, 40)))


def main():
    cycles = check_cycles()
    check_bounds_bitmask(14)
    check_factorization()
    check_min_normalization(cycles)
    check_remark_set_equality(12)
    check_k_zero(cycles)
    if FAILS:
        print(f'FAILURES: {FAILS}')
        return 1
    print('ALL INDEPENDENT CHECKS PASS')
    return 0


if __name__ == '__main__':
    sys.exit(main())
