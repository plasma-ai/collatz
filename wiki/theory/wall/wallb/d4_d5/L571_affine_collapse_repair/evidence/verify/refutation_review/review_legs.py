#!/usr/bin/env python3
"""Independent refutation-charge legs for the L571 review (2026-10-07).

Standard library only, exact integer and Fraction arithmetic. Each leg
prints its findings and exits nonzero if a claimed fact, or a witness
this review reports, does not hold. Routes differ from the author's
program: orbits are run on the shortcut map T_{q,c} (counting halvings)
rather than on Syracuse valuations; layer classes are derived by 2-adic
algebra and then checked against the defining valuation predicates on
seeded random members at the real (K, m) cells; disjointness is decided
by residue-class intersection, not by enumeration; the anchor sheet is
tabulated per window s to locate where the statement's sentences hold.

Rerun from the repository root:

    python3 wiki/theory/wall/wallb/d4_d5/L571_affine_collapse_repair/evidence/verify/refutation_review/review_legs.py
"""

from __future__ import annotations

import random
import sys
from fractions import Fraction
from itertools import combinations

QC = [(q, c) for q in (3, 5, 9) for c in (1, -1)]
FAILURES: list[str] = []


def check(label: str, ok: bool) -> None:
    print(('  [ok]   ' if ok else '  [FAIL] ') + label)
    if not ok:
        FAILURES.append(label)


def v2(n: int) -> int:
    n = abs(n)
    return (n & -n).bit_length() - 1


def shortcut(x: int, q: int, c: int) -> int:
    return (q * x + c) // 2 if x & 1 else x // 2


# Leg A: affine identity and label transport, via the shortcut map.
def leg_a(rng: random.Random) -> None:
    print('Leg A: affine identity (i) via shortcut iteration, both signs')
    ok = True
    for q, c in QC:
        for _ in range(60):
            n0 = rng.randrange(1, 2 ** 200) | 1
            if rng.random() < 0.5:
                n0 = -n0
            # walk the shortcut map, recording odd terms and halvings
            x, odd_terms, halvings = n0, [n0], []
            count = None
            while len(odd_terms) < 25:
                if x & 1:
                    if count is not None:
                        halvings.append(count)
                        odd_terms.append(x)
                        if len(odd_terms) == 25:
                            break
                    x = q * x + c
                    count = 0
                else:
                    x //= 2
                    count += 1
            big_a = 0
            for i, n_i in enumerate(odd_terms):
                c_i = 0
                acc = 0
                for j in range(i):
                    c_i += q ** (i - 1 - j) * 2 ** acc
                    acc += halvings[j]
                c_i *= c
                if n_i * 2 ** big_a != q ** i * n0 + c_i:
                    ok = False
                for mod in range(3, 52, 2):
                    lhs = n_i % mod
                    rhs = ((q ** i * (n0 % mod) + c_i)
                           * pow(2 ** big_a, -1, mod)) % mod
                    ok &= lhs == rhs
                if i < len(halvings):
                    big_a += halvings[i]
    check('n_i 2^A_i = q^i n_0 + C_i and mod-M transport, 6 (q,c), '
          'M odd 3..51, |n_0| < 2^200 both signs', ok)


# Families, defined from the valuation predicates only.
def climb(x: int, t: int | None, T: int | None) -> bool:
    s = v2(x + 1) if x != -1 else 10 ** 9
    return s == t if t is not None else s >= T


def desc(x: int, t: int | None, T: int | None) -> bool:
    if x == 0:
        return T is not None
    return v2(x) == t if t is not None else v2(x) >= T


def jump_x1(x: int, K: int, t, T) -> bool:
    if x % (1 << K):
        return False
    return climb(x >> K, t, T)


def jump_x(x: int, K: int, t, T) -> bool:
    if x % (1 << (K - 1)):
        return False
    z = x >> (K - 1)
    s = v2(3 * z + 1)
    return s == t + 1 if t is not None else s >= T + 1


def compound(x: int, t, T) -> bool:
    if x & 1:
        return False
    s = v2(3 * (x // 2) + 1)
    return s == t + 1 if t is not None else s >= T + 1


def classes_union(K: int, T: int) -> dict[str, tuple[int, int]]:
    """Return (residue, exponent) of each depth->=T union, derived here."""
    inv3 = pow(3, -1, 1 << (T + 2))
    out = {
        'CLIMB': ((-1) % (1 << T), T),
        'DESC': (0, T),
        'JUMP_X1': ((-(1 << K)) % (1 << (K + T)), K + T),
        'JUMP_X': (((1 << (K - 1)) * (-inv3)) % (1 << (K + T)), K + T),
    }
    if K == 1:
        out['EVEN3X1'] = ((-2 * inv3) % (1 << (T + 2)), T + 2)
    return out


def predicate(name: str, x: int, K: int, T: int) -> bool:
    return {
        'CLIMB': lambda: climb(x, None, T),
        'DESC': lambda: desc(x, None, T),
        'JUMP_X1': lambda: jump_x1(x, K, None, T),
        'JUMP_X': lambda: jump_x(x, K, None, T),
        'EVEN3X1': lambda: compound(x, None, T),
    }[name]()


def meet(a: tuple[int, int], b: tuple[int, int]) -> bool:
    e = min(a[1], b[1])
    return a[0] % (1 << e) == b[0] % (1 << e)


# Leg B: unions, disjointness and totals at all 36 real cells.
def leg_b(rng: random.Random) -> None:
    print('Leg B: unions, disjointness, totals (ii) at all 36 cells')
    ok_class = ok_disj = ok_total = True
    for K in range(1, 13):
        for m in (0, 2, 4):
            t_min = K + m + 6
            for T in (t_min, t_min + 3, t_min + 11):
                cls = classes_union(K, T)
                for name, (r, e) in cls.items():
                    # members of the class satisfy the predicate ...
                    for _ in range(40):
                        x = r + (1 << e) * rng.randrange(1, 2 ** 64)
                        ok_class &= predicate(name, x, K, T)
                    # ... and near-misses (other classes mod 2^e) do not
                    for _ in range(40):
                        d = rng.randrange(1, 1 << e)
                        x = r + d + (1 << e) * rng.randrange(1, 2 ** 64)
                        ok_class &= not predicate(name, x, K, T)
                for a, b in combinations(cls, 2):
                    ok_disj &= not meet(cls[a], cls[b])
                four = sum(Fraction(1, 1 << cls[n][1])
                           for n in ('CLIMB', 'DESC', 'JUMP_X1', 'JUMP_X'))
                ok_total &= four == Fraction(2, 1 << T) + Fraction(2, 1 << (K + T))
                if T == t_min:
                    d_total = Fraction(1, 1 << t_min) * (2 + Fraction(2, 1 << K))
                    ok_total &= four == d_total
                if K == 1:
                    five = four + Fraction(1, 1 << cls['EVEN3X1'][1])
                    ok_total &= five == Fraction(3, 1 << T) + Fraction(1, 1 << (T + 2))
    check('derived union classes match the valuation predicates', ok_class)
    check('four unions pairwise disjoint; K=1 compound UNION disjoint from them',
          ok_disj)
    check('four-family total 2^(1-T)+2^(1-(K+T)); d_total; K=1 five-family', ok_total)
    cls = classes_union(1, 7)
    check('K=1, m=0, T=7: compound union is 170 mod 512; five total 13/512',
          cls['EVEN3X1'] == (170, 9)
          and Fraction(3, 128) + Fraction(1, 512) == Fraction(13, 512))


# Leg C: depth-t layer prices, every K in 1..12, t in 1..24.
def leg_c(rng: random.Random) -> None:
    print('Leg C: depth-t layer classes and densities')
    ok = True
    for K in range(1, 13):
        for t in range(1, 25):
            r_t = 1 if t % 2 else 5
            z_t = ((1 << (t + 1)) * r_t - 1) // 3
            ok &= 3 * z_t + 1 == (1 << (t + 1)) * r_t
            layers = {
                'CLIMB': (((1 << t) - 1), t + 1, lambda x: climb(x, t, None)),
                'DESC': (1 << t, t + 1, lambda x: desc(x, t, None)),
                'JUMP_X1': ((1 << K) * ((1 << t) - 1), K + t + 1,
                            lambda x: jump_x1(x, K, t, None)),
                'JUMP_X': ((1 << (K - 1)) * z_t, K + t + 1,
                           lambda x: jump_x(x, K, t, None)),
                'EVEN3X1': (2 * z_t, t + 3, lambda x: compound(x, t, None)),
            }
            for name, (r, e, pred) in layers.items():
                for _ in range(12):
                    ok &= pred(r + (1 << e) * rng.randrange(0, 2 ** 64))
                    d = rng.randrange(1, 1 << e)
                    ok &= not pred(r + d + (1 << e) * rng.randrange(0, 2 ** 64))
    check('layer classes: CLIMB/DESC mod 2^(t+1), JUMP_X1/JUMP_X mod '
          '2^(K+t+1), EVEN3X1 mod 2^(t+3), z_t integral with v2 = t+1', ok)


# Leg D: the literal "compound family" (all depths t >= 0) vs JUMP_X1.
def leg_d() -> None:
    print('Leg D: whole compound family (all t >= 0) against JUMP_X1 at K = 1')
    T = 7
    x = 2 * ((1 << T) - 1)  # 254
    check('x = 254 lies in JUMP_X1 at K=1, depth >= 7 (y = 127)',
          jump_x1(x, 1, None, T))
    check('x = 254 lies in the compound family at depth t = 0 '
          '(3*127+1 = 382 = 2*191)', compound(x, 0, None))
    period = 1 << (T + 4)
    j1 = {x for x in range(1, period + 1) if jump_x1(x, 1, None, T)}
    cmp0 = {x for x in range(1, period + 1) if compound(x, 0, None)}
    check('every JUMP_X1(K=1, >=7) member is a compound depth-0 member '
          '(overlap density 2^-8)', j1 <= cmp0
          and Fraction(len(j1), period) == Fraction(1, 1 << (T + 1)))


# Leg E: the anchor sheet per window s.
def word(x: int, s: int, q: int, c: int) -> tuple[int, ...]:
    out = []
    for _ in range(s):
        out.append(x & 1)
        x = shortcut(x, q, c)
    return tuple(out)


def leg_e() -> None:
    print('Leg E: per-window anchor sheet (iv)')
    print('    s  distinct-maps  pairwise-distinct  distinct-anchors')
    rows = {}
    ok = True
    for s in range(1, 11):
        maps, anchors = [], []
        for q, c in QC:
            mp = tuple(word(x, s, q, c) for x in range(1 << s))
            ok &= len(set(mp)) == 1 << s
            a = (-c * pow(q - 2, -1, 1 << s)) % (1 << s)
            ok &= mp.index(tuple([1] * s)) == a
            maps.append(mp)
            anchors.append(a)
        rows[s] = (len(set(maps)), len(set(anchors)))
        print(f'   {s:2d}  {len(set(maps)):13d}  {str(len(set(maps)) == 6):17s}'
              f'  {len(set(anchors)):16d}')
    check('bijection onto {0,1}^s and all-ones anchor -c inv(q-2), s = 1..10', ok)
    check('WITNESS: at s = 1 the six maps are one map and the six anchors '
          'coincide', rows[1] == (1, 1))
    check('anchors pairwise distinct exactly from s = 4 on (s = 1..10)',
          all((rows[s][1] == 6) == (s >= 4) for s in rows))


# Leg F: twin conjugacy and negated prices.
def leg_f() -> None:
    print('Leg F: twin transport (iv)')
    ok = all(shortcut(-x, 3, -1) == -shortcut(x, 3, 1) for x in range(-5000, 5000))
    check('T_{3,-1}(-x) = -T_{3,+1}(x) on |x| < 5000', ok)
    ok = True
    for t in range(1, 12):
        per = 1 << (t + 5)
        a = [x for x in range(per) if v2(x + 1) == t]
        b = [x for x in range(per) if x != 1 and v2(x - 1) == t]
        p = [x for x in range(2, per, 2) if v2(3 * (x // 2) + 1) == t + 1]
        n = [x for x in range(2, per, 2) if v2(3 * (x // 2) - 1) == t + 1]
        mod = 1 << (t + 3)
        ok &= len(a) == len(b) and len(p) == len(n)
        ok &= {(-x) % mod for x in p} == {x % mod for x in n}
    check('twin layers have equal counts per period, compound residues negated', ok)


# Leg G: CRT 1/M shares for every layer AP, K up to 12.
def leg_g() -> None:
    print('Leg G: CRT shares (iii)')
    ok = True
    for K in range(1, 13):
        for t in range(1, 17):
            r_t = 1 if t % 2 else 5
            z_t = ((1 << (t + 1)) * r_t - 1) // 3
            aps = [((1 << t) - 1, 1 << (t + 1)), (1 << t, 1 << (t + 1)),
                   ((1 << K) * ((1 << t) - 1), 1 << (K + t + 1)),
                   ((1 << (K - 1)) * z_t, 1 << (K + t + 1)),
                   (2 * z_t, 1 << (t + 3))]
            for base, step in aps:
                for mod in range(3, 46, 2):
                    seen = sorted((base + step * w) % mod for w in range(mod))
                    ok &= seen == list(range(mod))
    check('each layer AP meets every class mod odd M once per M steps', ok)


def main() -> int:
    rng = random.Random(20261007)
    leg_a(rng)
    leg_b(rng)
    leg_c(rng)
    leg_d()
    leg_e()
    leg_f()
    leg_g()
    print('FAILURES: ' + (', '.join(FAILURES) if FAILURES else 'none'))
    return 1 if FAILURES else 0


if __name__ == '__main__':
    sys.exit(main())
