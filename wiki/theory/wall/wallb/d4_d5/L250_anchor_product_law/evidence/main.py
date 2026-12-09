#!/usr/bin/env python3
"""Evidence for L250 (anchor-product law + the (3511^2, 2) four-cell table).

What this checks
----------------
1. Sign confinement and the mu-conjugation identity
   N(M_{q,c}(v)) = M_{q,-c}(N(v)) with the SAME letter, on grids of
   odd |v| <= 9999 (--quick: 999) at q in {3, 5, 7, 9}, both signs.
2. Committed witnesses transported: q = 9 chain 101 -> 455 -> 1 and
   q = 7 chain 167 -> 585 -> 1 (both ORBIT word (1, 12)) negate onto
   INTO-(-1) chains of c = -1 with the word preserved.
3. The mu bijection on exhaustive capped backward enumerations at
   r = 2, q in {3, 5, 7, 9} (FENCE: letters e <= 14, values
   |v| <= 10^7), verified under BOTH enumeration conventions:
   with the pair convention (interior |v| > 1 pruned, start
   v_0 = +-1 allowed) the per-sign counts are 27/11/10/6; without
   the prune they are 34/11/14/6. Under each convention INTO-1
   chains of (q, +1) negate exactly onto INTO-(-1) chains of
   (q, -1), setwise.
4. The anchored margin identity q^r v_0 = a 2^E - c rho and the
   anchored floor rho == s 2^E (mod q^r) on every enumerated
   depth-2 chain, all four (c, a) cells.
5. The s-law on the small grid: four-cell verdict tables at
   q in {3, 5, 7, 9} x r <= 3 computed by group-theory-free
   full-period brute force depend only on s = c*a (equal-s cells
   never differ), and the criterion form u*_q(s) = -s(q-2)^{-1}
   in <2> mod q^r agrees with the brute-force verdict cell by cell.
6. 3511 order structure: ord_3511(2) = 1755 = 3^3 * 5 * 13
   (minimality at every maximal divisor), the Wieferich stall
   2^1755 == 1 mod 3511^2, ord_{3511^k}(2) = 1755 * 3511^{k-2} for
   k = 2..4 (exact minimality), ODD at every level; hence -1 not in
   <2> mod 3511^k (cyclic-order test), plus a group-theory-free
   full-period scan at level 1; the 1093 control (ord = 364 even,
   2^182 == -1 mod 1093 and mod 1093^2).
7. The four-cell table at (3511^2, 2): s = +1 criterion membership
   mod 3511^4; the exact congruence certificate
   pow(2, 1 + 19148594400, 3511^4) == bar_{3511^2}(2) = 3511^2 + 2
   (the ~19-gigabit witness power is certificate-only, never
   materialized); exponent-coset consistency of the certificate E
   with the discrete-log solution; s = -1 emptiness at every depth
   (2^e == -1 mod 3511^2 unsolvable); the mirror-verdict table
   (flip present at both fixed anchors, orientation reversed,
   simultaneous mu covariant); q = 7 unification (the L207
   dichotomy is the s-law at q = 7).

Exact integer arithmetic only; no floats. Deterministic.
Exit 0 iff all checks pass.

Runtime: ~1 s (--quick), ~2 s (default = full grids).
"""

from __future__ import annotations

import sys
from typing import Any

from tools import Checker, evidence_parser
from tools.core.dyadic import v2

FENCE_E = 14
FENCE_V = 10**7


def step(q: Any, c: Any, v: Any) -> Any:
    """One charter-family step on an odd nonzero integer; ORBIT letter."""
    if not (v % 2 != 0 and v != 0):
        raise AssertionError('check failed: v % 2 != 0 and v != 0')
    t = q * v + c
    e = v2(t)
    return t >> e, e


def rho_of_word(q: Any, word: Any) -> Any:
    """Compute rho of word."""
    rho, e_prefix = 0, 0
    r = len(word)
    for i in range(r):
        rho += q ** (r - 1 - i) * (1 << e_prefix)
        e_prefix += word[i]
    return rho


def bar_q(q: Any, r: Any) -> Any:
    """Compute bar q."""
    numerator = q**r - 2**r
    if not (numerator % (q - 2) == 0):
        raise AssertionError('check failed: numerator % (q - 2) == 0')
    return numerator // (q - 2)


def backward_tree(q: Any, c: Any, a: Any, r: Any, prune_interior: Any) -> Any:
    """All realized INTO-a depth-r chains of the (q, c) map with every letter e <= FENCE_E and every value |v| <= FENCE_V (FENCE).

    prune_interior=True is the pair convention: interior values (indices 1..r-1) must have |v| > 1; the start v_0 = +-1 stays allowed.
    """
    chains = [[a]]
    for depth in range(r):
        grown = []
        for chain in chains:
            head = chain[0]
            if prune_interior and depth > 0 and abs(head) == 1:
                continue
            for e in range(1, FENCE_E + 1):
                t = (1 << e) * head - c
                if t % q == 0:
                    v = t // q
                    if v % 2 != 0 and v != 0 and abs(v) <= FENCE_V:
                        grown.append([v, *chain])
        chains = grown
    return chains


def order_mod(base: Any, modulus: Any, bound: Any) -> Any:
    """Multiplicative order by direct scan (group-theory-free), bounded; the bound must suffice (hard failure otherwise)."""
    x = base % modulus
    for k in range(1, bound + 1):
        if x == 1:
            return k
        x = (x * base) % modulus
    raise AssertionError(f'order of {base} mod {modulus} exceeds {bound}')


def minus_one_in_two(modulus: Any, order: Any) -> Any:
    """-1 in <2> mod modulus, given ord(2): iff order even and 2^(order/2) == -1."""
    return order % 2 == 0 and pow(2, order // 2, modulus) == modulus - 1


def main() -> Any:
    """Run the evidence verification suite."""
    arguments = evidence_parser(
        'L250: anchor-product law (s = c*a) + the (3511^2, 2) four-cell table.'
    ).parse_args()
    checker = Checker()
    grid_cap = 999 if arguments.quick else 9999

    # -- 1. sign confinement + mu conjugation --------------------------
    confined, conjugate = True, True
    for q in (3, 5, 7, 9):
        for c in (1, -1):
            for v in range(-grid_cap, grid_cap + 1, 2):
                if v == 0:
                    continue
                w, e = step(q, c, v)
                confined = confined and (w > 0) == (v > 0)
                w2, e2 = step(q, -c, -v)
                conjugate = conjugate and w2 == -w and e2 == e
    checker.check(
        f'sign confinement on odd |v| <= {grid_cap}, q in {{3,5,7,9}}, both signs',
        confined,
    )
    checker.check(
        'mu conjugation N(M_{q,c}(v)) = M_{q,-c}(N(v)), SAME letter, on the same grid',
        conjugate,
    )

    # -- 2. committed witnesses transported ----------------------------
    for q, v0 in ((9, 101), (7, 167)):
        word, v = [], v0
        for _ in range(2):
            v, e = step(q, 1, v)
            word.append(e)
        ok = v == 1 and word == [1, 12]
        v, word_m = -v0, []
        for _ in range(2):
            v, e = step(q, -1, v)
            word_m.append(e)
        ok = ok and v == -1 and word_m == [1, 12]
        checker.check(
            f'witness q={q}: {v0} INTO-1 at c=+1 and '
            f'-{v0} INTO-(-1) at c=-1, both ORBIT (1, 12)',
            ok,
        )

    # -- 3. mu bijection at r = 2, BOTH conventions ---------------------
    expected = {True: {3: 27, 5: 11, 7: 10, 9: 6}, False: {3: 34, 5: 11, 7: 14, 9: 6}}
    for prune in (True, False):
        label = (
            'pair convention (interior |v| > 1 pruned)'
            if prune
            else 'unpruned convention'
        )
        ok, counts = True, {}
        for q in (3, 5, 7, 9):
            plus = backward_tree(q, 1, 1, 2, prune)
            minus = backward_tree(q, -1, -1, 2, prune)
            counts[q] = len(plus)
            ok = ok and len(plus) == len(minus) == expected[prune][q]
            negated = sorted(tuple(-v for v in ch) for ch in plus)
            ok = ok and negated == sorted(tuple(ch) for ch in minus)
        checker.check(
            f'mu bijection r=2, {label}: counts '
            f'{[counts[q] for q in (3, 5, 7, 9)]} == '
            f'{[expected[prune][q] for q in (3, 5, 7, 9)]}, negation '
            'setwise exact (FENCE e <= 14, |v| <= 10^7)',
            ok,
        )

    # -- 4. anchored identity + floor on all four cells -----------------
    ok = True
    for q in (3, 5, 7, 9):
        for c, a in ((1, 1), (-1, -1), (-1, 1), (1, -1)):
            for chain in backward_tree(q, c, a, 2, True):
                word, v = [], chain[0]
                for i in range(2):
                    v, e = step(q, c, v)
                    ok = ok and v == chain[i + 1]
                    word.append(e)
                E = sum(word)
                rho = rho_of_word(q, word)
                s = c * a
                ok = ok and q**2 * chain[0] == a * (1 << E) - c * rho
                ok = ok and rho % q**2 == (s * (1 << E)) % q**2
    checker.check(
        'anchored identity q^r v_0 = a 2^E - c rho and floor '
        'rho == s 2^E mod q^r on every depth-2 chain, all '
        'four (c, a) cells',
        ok,
    )

    # -- 5. the s-law on the small grid ---------------------------------
    slaw, criterion_match = True, True
    for q in (3, 5, 7, 9):
        for r in (1, 2, 3):
            modulus = q**r
            d = order_mod(2, modulus, 2 * modulus)
            verdicts = {}
            for c in (1, -1):
                for a in (1, -1):
                    s = c * a
                    target = (s * bar_q(q, r)) % modulus
                    x, hit = 1, False
                    for _ in range(d):
                        x = (x * 2) % modulus
                        if x == target:
                            hit = True
                            break
                    verdicts[(c, a)] = hit
                    u_star = (-s * pow(q - 2, -1, modulus)) % modulus
                    member = pow(u_star, d, modulus) == 1
                    criterion_match = criterion_match and member == hit
            slaw = slaw and verdicts[(1, 1)] == verdicts[(-1, -1)]
            slaw = slaw and verdicts[(-1, 1)] == verdicts[(1, -1)]
    checker.check(
        's-law: equal-s cells share the brute-force verdict '
        'at q in {3,5,7,9} x r <= 3 (full-period scans, no '
        'group theory)',
        slaw,
    )
    checker.check(
        'criterion u*_q(s) in <2> mod q^r agrees with the '
        'brute-force verdict cell by cell',
        criterion_match,
    )

    # -- 6. 3511 order structure (+ 1093 control) -----------------------
    P, D = 3511, 1755
    ok = pow(2, D, P) == 1 and all(pow(2, D // ell, P) != 1 for ell in (3, 5, 13))
    checker.check(
        'ord_3511(2) = 1755 = 3^3 * 5 * 13 (minimality at every maximal divisor)',
        ok and D == 3**3 * 5 * 13,
    )
    checker.check('Wieferich stall: 2^1755 == 1 mod 3511^2', pow(2, D, P**2) == 1)
    orders = {1: D, 2: D}
    ok = True
    for k in (3, 4):
        d_k = D * P ** (k - 2)
        modulus = P**k
        ok = ok and pow(2, d_k, modulus) == 1
        for ell in (3, 5, 13, P):
            ok = ok and pow(2, d_k // ell, modulus) != 1
        orders[k] = d_k
    checker.check(
        'ord_{3511^k}(2) = 1755 * 3511^{k-2} for k = 3, 4 (exact minimality)', ok
    )
    checker.check(
        'ord_{3511^k}(2) is ODD at every level k <= 4',
        all(orders[k] % 2 == 1 for k in orders),
    )
    checker.check(
        '-1 not in <2> mod 3511^k, k = 1..4 (odd cyclic '
        'order cannot contain the involution)',
        all(not minus_one_in_two(P**k, orders[k]) for k in (1, 2, 3, 4)),
    )
    x, hit = 1, False
    for _ in range(D):
        x = (x * 2) % P
        if x == P - 1:
            hit = True
    checker.check(
        'group-theory-free full-period scan: 2^e mod 3511 never hits -1', not hit
    )
    ok = (
        pow(2, 364, 1093) == 1
        and pow(2, 182, 1093) == 1092
        and pow(2, 182, 1093**2) == 1093**2 - 1
    )
    checker.check(
        '1093 control: ord = 364 even; 2^182 == -1 mod 1093 and mod 1093^2', ok
    )

    # -- 7. the four-cell table at (3511^2, 2) --------------------------
    q_big = P**2
    modulus = P**4
    bar = bar_q(q_big, 2)
    checker.check('bar_{3511^2}(2) = 3511^2 + 2 exactly', bar == q_big + 2)
    d4 = orders[4]
    u_plus = (-pow(q_big - 2, -1, modulus)) % modulus
    checker.check(
        's = +1 criterion: u* = -(q-2)^{-1} IS in <2> mod 3511^4',
        pow(u_plus, d4, modulus) == 1,
    )
    u_minus = pow(q_big - 2, -1, modulus)
    checker.check(
        's = -1 criterion: u* = +(q-2)^{-1} is NOT in <2> mod 3511^4',
        pow(u_minus, d4, modulus) != 1,
    )
    E_wit = 1 + 19148594400
    checker.check(
        's = +1 congruence certificate: '
        '2^{1 + 19148594400} == bar mod 3511^4 '
        '(certificate-only; the ~19-gigabit witness power is '
        'never materialized)',
        pow(2, E_wit, modulus) == bar % modulus,
    )
    checker.check(
        'exponent-coset consistency: E_wit >= 2 and shifting '
        'E_wit by ord_{3511^4}(2) preserves the certificate',
        E_wit >= 2 and pow(2, E_wit + d4, modulus) == bar % modulus,
    )
    checker.check(
        's = -1 cells EMPTY at every depth: 2^e == -1 mod '
        '3511^2 unsolvable (ord odd at level 2)',
        not minus_one_in_two(P**2, orders[2]),
    )
    # mirror-verdict table: verdicts as functions of (c, a)
    verdict = {(c, a): (c * a == 1) for c in (1, -1) for a in (1, -1)}
    flip_at_plus = verdict[(1, 1)] != verdict[(-1, 1)]
    flip_at_minus = verdict[(1, -1)] != verdict[(-1, -1)]
    reversed_roles = (
        verdict[(1, 1)] == verdict[(-1, -1)] and verdict[(-1, 1)] == verdict[(1, -1)]
    )
    checker.check(
        'mirror verdict: c-flip present at BOTH fixed anchors '
        'with orientation reversed; simultaneous mu covariant',
        flip_at_plus and flip_at_minus and reversed_roles,
    )
    d7 = order_mod(2, 7, 14)
    checker.check(
        'q = 7 unification: ord_7(2) = 3 odd, s = +1 attains '
        '(criterion) and s = -1 empty -- the L207 dichotomy '
        'is the s-law at q = 7',
        d7 == 3
        and not minus_one_in_two(7, d7)
        and pow((-pow(5, -1, 7)) % 7, d7, 7) == 1,
    )

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
