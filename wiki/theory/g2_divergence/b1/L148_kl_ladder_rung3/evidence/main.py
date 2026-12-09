#!/usr/bin/env python3
"""Evidence for L148 (ladder rung 3: the 149/256 predecessor floor).

What this checks
----------------
1. Term tables: the eighteen class rows (six (s, r9) pairs each) are
   RE-DERIVED from the map (powers of 2 mod 27, Lemma D3's window
   rule) and must equal the pinned tables of _proof.md; each row
   realizes each fertile r9 once; smax = 18, attained fertile.
2. Truncation classification: the exact branch rule at delta = 1/32
   (3^32 > 2^31 -> truncate s = 1; 3^32 < 2^63 -> keep s = 2, and
   2^{32s-1} only grows with s).
3. Weight soundness, hypothesis (a): this script constructs its OWN
   rational weights w(s) at denominator 2^48 and certifies each as a
   pure integer inequality: w(s)^256 2^{149s} <= 3^149 (s >= 2),
   w(1)^8192 2^149 <= 1. The s = 1 weight is float-seeded then
   integer-verified TIGHT (the closed form 1 - 149/8192 loses ~5.7e-3,
   more than every k0 = 1 margin -- feasibility at this rung needs
   tight sound weights, and this script proves its own are sound).
4. Certificate inequalities, hypothesis (b): with the pinned class
   vector, c_m <= sum cmin_{r9} w(s) for all EIGHTEEN classes,
   margins strictly positive (exact rationals; min at m = 25,
   max at m = 17).
5. Min-normalization: min c_m = c_25 = 1, c_max = c_17, and the six
   lift-group minima are c_19, c_11, c_4, c_23, c_25, c_8 for
   r9 = 1, 2, 4, 5, 7, 8.
6. The final constant: (c_3 c_max)^256 2^3576 <= 3^149 certifies
   c_3 <= Delta (3/64)^(149/256) (Step F; tight to ~5e-15 relative),
   and c_3^256 2^894 <= 3^149 gives Step B's c_3 <= (3/64)^(149/256).
7. Frontier controls (a too-high exponent must FAIL): with the same
   class vector and freshly derived sound weights, theta = 150/256 =
   75/128 fails hypothesis (b) in EVERY class, and theta =
   933/1600 = 0.583125 (just above the J = 1 frontier ~0.582833)
   already fails in at least one class.
8. 3n-1 mirror (mandatory sign-blindness control): the mirror system
   (branch z == 2 mod 6, children (z+1)/3) has term tables EXACTLY
   the negation relabeling m -> 27 - m, r9 -> 9 - r9 of C's, and the
   relabeled class vector satisfies the mirror certificate with
   IDENTICAL margins -- bit-identical frontier.
9. Lemma D3 against the real map: for every fertile odd w <= W, the
   nine branch nodes 2^{k0+2i} w hit each z mod 27 in O once, their
   children's mod-9 residues match the class table of w mod 27
   term-by-term, and D3(iv) lift-image exactness holds (the three
   mod-81 lift classes of w send u to the three mod-27 lifts of r9,
   one each -- checked on actual ray elements, not just residues).
10. Step A worked instances (m = 1 -> u = 5 at s = 4; m = 2 -> u = 5
    at s = 3; m = 4 -> u = 5 at s = 2) and, for every root m <= M
    with 3 nmid m: a designated child u fertile, odd, non-cycle
    (forward-orbit check), u in Pred(m), 3u + 1 = 2^s m with s <= 6.
11. Recursion control (Lemma F at J = 1) at QUARTER-INTEGER heights
    (the real-y lesson: integer grids miss the s = 17, 18 threshold
    crossings): box-closure counts G_w(y) = P*_w(2^y w) by exact
    backward BFS, boxes floored exactly via fourth roots
    (floor(M 2^{a/4}) = floor((M^4 2^a)^(1/4))); for every fertile
    odd non-cycle w <= W and quarter-grid y, G_w(y) >= sum over
    usable fertile terms (s_i <= y) of G_{u_i}(X_i) with the exact
    per-term box X_i = 2^{y-s_i}(z_i - 1). Deep spot checks straddle
    the smax threshold (y in {69/4, 18, 73/4} at small w, --full).
    0 violations required.
12. The theorem end-to-end at real-x resolution: for each root m in
    a battery (odd, even, trivial-cycle members), enumerate
    Pred(m) cap [1, X] by forward sweep; P_m is a step function
    jumping at the sorted arrivals, so the pure-integer inequality
    (i den)^256 m^149 >= num^256 p_{i+1}^149 at consecutive arrivals
    (plus the tail at X) verifies P_m(x) >= c_3 (x/m)^(149/256) for
    ALL real x in [m, X].

Exact integer/rational arithmetic only (Fraction; floats appear only
as seeds for integer-verified weights and in printed margins).
Deterministic. Exit 0 iff all checks pass.

Runtime: ~17 s (--quick), ~2 min (default = full). The quick floor is
the tight s = 1 weight at the 933/1600 frontier (root order 51200:
~2.4M-bit integer powers); the full-mode cost adds the quarter-grid
recursion control's backward BFS and the forward sweeps to X = 2^18.
"""

from __future__ import annotations

import sys
from fractions import Fraction
from typing import Any

from tools import Checker, c_step, evidence_parser

# ---------------------------------------------------------- pinned data

THETA_P, THETA_Q = 149, 256
DELTA_NUM, DELTA_DEN = 1, 32
SMAX = 18
C_3 = Fraction(1441224530791897, 46687012164942079588)

CLASS_VECTOR = {
    1: Fraction(186772303, 69688523),
    2: Fraction(318639941, 94039636),
    4: Fraction(84341457, 47720017),
    5: Fraction(51309577, 30352547),
    7: Fraction(115216036, 96333967),
    8: Fraction(78808249, 35353471),
    10: Fraction(252925309, 99949386),
    11: Fraction(288216156, 93692533),
    13: Fraction(220816134, 94862875),
    14: Fraction(129571727, 72371554),
    16: Fraction(92488383, 81901670),
    17: Fraction(336019966, 87743291),
    19: Fraction(211447388, 94359275),
    20: Fraction(270275159, 81995395),
    22: Fraction(169312403, 54090973),
    23: Fraction(104226034, 69625343),
    25: Fraction(1),
    26: Fraction(240076450, 83821133),
}
C_MAX = CLASS_VECTOR[17]

TABLES = {
    1: [(2, 1), (4, 5), (8, 4), (10, 8), (14, 7), (16, 2)],
    2: [(1, 1), (3, 5), (7, 4), (9, 8), (13, 7), (15, 2)],
    4: [(2, 5), (6, 4), (8, 8), (12, 7), (14, 2), (18, 1)],
    5: [(3, 4), (5, 8), (9, 7), (11, 2), (15, 1), (17, 5)],
    7: [(4, 1), (6, 5), (10, 4), (12, 8), (16, 7), (18, 2)],
    8: [(1, 5), (5, 4), (7, 8), (11, 7), (13, 2), (17, 1)],
    10: [(2, 4), (4, 8), (8, 7), (10, 2), (14, 1), (16, 5)],
    11: [(1, 7), (3, 2), (7, 1), (9, 5), (13, 4), (15, 8)],
    13: [(2, 8), (6, 7), (8, 2), (12, 1), (14, 5), (18, 4)],
    14: [(3, 1), (5, 5), (9, 4), (11, 8), (15, 7), (17, 2)],
    16: [(4, 4), (6, 8), (10, 7), (12, 2), (16, 1), (18, 5)],
    17: [(1, 2), (5, 1), (7, 5), (11, 4), (13, 8), (17, 7)],
    19: [(2, 7), (4, 2), (8, 1), (10, 5), (14, 4), (16, 8)],
    20: [(1, 4), (3, 8), (7, 7), (9, 2), (13, 1), (15, 5)],
    22: [(2, 2), (6, 1), (8, 5), (12, 4), (14, 8), (18, 7)],
    23: [(3, 7), (5, 2), (9, 1), (11, 5), (15, 4), (17, 8)],
    25: [(4, 7), (6, 2), (10, 1), (12, 5), (16, 4), (18, 8)],
    26: [(1, 8), (5, 7), (7, 2), (11, 1), (13, 5), (17, 4)],
}

F27 = tuple(sorted(CLASS_VECTOR))
F9 = (1, 2, 4, 5, 7, 8)

# ------------------------------------------------------------- the maps


def preimages(z: Any, b: Any = 1) -> Any:
    """C-preimages of z for the map (n/2 even, 3n+b odd): always 2z, plus the odd child ((z-b)/3) when it exists."""
    out = [2 * z]
    child, rem = divmod(z - b, 3)
    if rem == 0 and child > 0 and child % 2 == 1:
        out.append(child)
    return out


def k0_of(w: Any, b: Any = 1) -> Any:
    """Smallest k with 2^k w a branch node, for odd fertile w.

    b=1: k0 = 2 if w == 1 (mod 3) else 1; b=-1: swapped.
    """
    if b == 1:
        return 2 if w % 3 == 1 else 1
    return 1 if w % 3 == 1 else 2


def is_noncycle(w: Any, cap: Any = 10**4) -> Any:
    """Is odd w off every C-cycle? Forward orbit: revisiting w means cycle; reaching the trivial cycle {1, 2, 4} without revisiting w means non-cycle (deterministic orbits)."""
    if w in (1, 2, 4):
        return False
    v = c_step(w)
    for _ in range(cap):
        if v == w:
            return False
        if v == 1:
            return True
        v = c_step(v)
    raise RuntimeError(f'orbit of {w} undecided within cap')


def reaches(n: Any, m: Any, cache: Any, cap: Any = 10**4) -> Any:
    """Does the C-orbit of n hit m? Memoized on orbit values.

    Exhaustion counts as False (undercount: a-fortiori valid for lower-bound checks).
    """
    path = []
    v = n
    for _ in range(cap):
        if v == m:
            hit = True
            break
        if v in cache:
            hit = cache[v]
            break
        path.append(v)
        if v == 1 and m not in (1, 2, 4):
            hit = False
            break
        v = c_step(v)
    else:
        hit = False
    for u in path:
        cache[u] = hit
    return hit


def box_count(w: Any, box: Any) -> Any:
    """P*_w(box): #{n : the whole C-path n -> w stays <= box}, by exact backward BFS (preimages, pruned at the box)."""
    if box < w:
        return 0
    seen = {w}
    stack = [w]
    while stack:
        v = stack.pop()
        for p in preimages(v):
            if p <= box and p not in seen:
                seen.add(p)
                stack.append(p)
    return len(seen)


# ----------------------------------------------- class-system derivation


def derive_tables(b: Any = 1) -> Any:
    """Re-derive the (s, r9) term tables of Lemma G3 from the map: z_i = 2^{s_i} w, s_i = k0 + 2i, i = 0..8 (J = 1: nine branch nodes); r9 is the child's EXACT mod-9 residue via Lemma D3(i).

    b=1: r9 = ((z mod 27) - 1)/3; b=-1 (children (z+1)/3): r9 = ((z mod 27) + 1)/3 mod 9. Keep fertile terms (3 nmid r9).
    """
    out = {}
    for m in F27:
        terms = []
        for i in range(9):
            s = k0_of(m, b) + 2 * i
            z = (pow(2, s, 27) * m) % 27
            r9 = (z - 1) // 3 if b == 1 else ((z + 1) // 3) % 9
            if r9 % 3 != 0:
                terms.append((s, r9))
        out[m] = terms
    return out


def inth_root(n: Any, k: Any) -> Any:
    """floor(n^(1/k)) for integers n >= 0, k >= 1 (Newton)."""
    if n == 0:
        return 0
    x = 1 << ((n.bit_length() + k - 1) // k + 1)
    while True:
        y = ((k - 1) * x + n // x ** (k - 1)) // k
        if y >= x:
            return x
        x = y


def truncated(s: Any) -> Any:
    """Exact branch rule at delta = 1/32: truncate shift s iff alpha - s >= -delta, i.e.

    3^32 >= 2^{32s - 1} (the rule depends on delta only, not on theta).
    """
    return 2 ** (DELTA_DEN * s - DELTA_NUM) <= 3**DELTA_DEN


def derive_weight(s: Any, p: Any, q: Any, prec: Any = 48) -> Any:
    """A certified rational lower bound w(s) <= lambda^{-t(s)} at lambda = 2^{p/q}, denominator 2^prec.

    Untruncated: w^q <= 3^p 2^{q*prec - p*s} by Newton integer root. Truncated (only s = 1 here): w^{q*32} <= 2^{q*32*prec - p}; at root order q*32 > 4096 Newton from a bit-length seed is the killer, so the root is FLOAT-SEEDED and then verified/adjusted by the exact integer inequality -- tightness matters at this rung (see module docstring), soundness is certified either way.
    """
    if truncated(s):
        big_q = q * DELTA_DEN
        bound = 2 ** (big_q * prec - p * DELTA_NUM)
        if big_q > 4096:
            a = int(2.0 ** (prec - p * DELTA_NUM / big_q))
            while (a + 1) ** big_q <= bound:
                a += 1
        else:
            a = inth_root(bound, big_q)
        while a**big_q > bound:
            a -= 1
    else:
        a = inth_root(3**p * 2 ** (q * prec - p * s), q)
        while a**q * 2 ** (p * s) > 3**p * 2 ** (q * prec):
            a -= 1
    return Fraction(a, 2**prec)


def weight_sound(s: Any, w: Any, p: Any, q: Any) -> Any:
    """Hypothesis (a) as a pure integer inequality."""
    if truncated(s):
        big_q = q * DELTA_DEN
        return w.numerator**big_q * 2 ** (p * DELTA_NUM) <= w.denominator**big_q
    return w.numerator**q * 2 ** (p * s) <= 3**p * w.denominator**q


def cert_margins(vector: Any, tables: Any, weights: Any) -> Any:
    """Rhs_m - c_m for hypothesis (b), exact Fractions; the lift-group minimum cmin_{r9} = min over the three mod-27 lifts of r9."""
    cmin = {g: min(vector[g], vector[g + 9], vector[g + 18]) for g in F9}
    return {
        m: sum(cmin[g] * weights[s] for s, g in terms) - vector[m]
        for m, terms in tables.items()
    }


# --------------------------------------------------------------- checks


def check_tables(checker: Checker) -> None:
    """Check tables."""
    derived = derive_tables()
    checker.check(
        'term tables re-derived from the map == pinned (18 rows)', derived == TABLES
    )
    checker.check(
        'each row: six terms, each fertile r9 once',
        all(sorted(g for _, g in t) == sorted(F9) for t in TABLES.values()),
    )
    smax = max(s for terms in TABLES.values() for s, _ in terms)
    checker.check(
        'smax = 18, attained fertile ((18,1) in class m=4)',
        smax == SMAX and (18, 1) in TABLES[4],
    )
    checker.check('truncation rule: 3^32 > 2^31 (truncate s = 1)', 3**32 > 2**31)
    checker.check('truncation rule: 3^32 < 2^63 (keep s = 2)', 3**32 < 2**63)


def check_certificate(checker: Checker) -> Any:
    """Check certificate."""
    shifts = sorted({s for terms in TABLES.values() for s, _ in terms})
    weights = {s: derive_weight(s, THETA_P, THETA_Q) for s in shifts}
    checker.check(
        'weights: own derivation, all sound (integer form; '
        's = 1 at root order 8192, float-seeded + verified)',
        all(weight_sound(s, w, THETA_P, THETA_Q) for s, w in weights.items()),
    )
    checker.check(
        's = 1 weight is TIGHT (beats the closed form 1 - 149/8192 by > 5e-3)',
        weights[1] - (1 - Fraction(149, 8192)) > Fraction(5, 1000),
    )
    checker.check(
        'class vector min-normalized: min c_m = c_25 = 1, c_max = c_17',
        min(CLASS_VECTOR.values()) == CLASS_VECTOR[25] == 1
        and max(CLASS_VECTOR.values()) == CLASS_VECTOR[17],
    )
    cmin = {
        g: min(CLASS_VECTOR[g], CLASS_VECTOR[g + 9], CLASS_VECTOR[g + 18]) for g in F9
    }
    checker.check(
        'lift-group minima: cmin = c_19, c_11, c_4, c_23, '
        'c_25, c_8 for r9 = 1, 2, 4, 5, 7, 8',
        cmin
        == {
            1: CLASS_VECTOR[19],
            2: CLASS_VECTOR[11],
            4: CLASS_VECTOR[4],
            5: CLASS_VECTOR[23],
            7: CLASS_VECTOR[25],
            8: CLASS_VECTOR[8],
        },
    )
    margins = cert_margins(CLASS_VECTOR, TABLES, weights)
    checker.check(
        'certificate inequalities: all EIGHTEEN margins > 0',
        all(v > 0 for v in margins.values()),
        f'min m=25: {float(margins[25]):.2e}, max m=17: {float(margins[17]):.2e}',
    )
    checker.check(
        'margin extremes at m = 25 (min) and m = 17 (max)',
        min(margins.values()) == margins[25] and max(margins.values()) == margins[17],
    )
    lhs = (C_3 * C_MAX) ** 256 * 2**3576
    checker.check(
        'Step F: (c_3 c_max)^256 2^3576 <= 3^149 (certifies '
        'c_3 <= Delta (3/64)^(149/256))',
        lhs <= 3**149,
        f'relative slack {float(1 - lhs / 3**149):.1e}',
    )
    checker.check(
        'Step B: c_3^256 2^894 <= 3^149 (c_3 <= (3/64)^(149/256))',
        C_3**256 * 2**894 <= 3**149,
    )
    return weights


def check_frontier(checker: Checker) -> None:
    """A too-high exponent must fail hypothesis (b) with this class vector (weights re-derived soundly at the higher exponent)."""
    shifts = sorted({s for t in TABLES.values() for s, _ in t})
    for p, q, want_all, label in (
        (75, 128, True, '150/256 = 0.5859'),
        (933, 1600, False, '933/1600 = 0.5831'),
    ):
        weights = {s: derive_weight(s, p, q) for s in shifts}
        if not (all(weight_sound(s, w, p, q) for s, w in weights.items())):
            raise AssertionError(
                'check failed: all(weight_sound(s, w, p, q) for s, w in weights.items())'
            )
        margins = cert_margins(CLASS_VECTOR, TABLES, weights)
        failing = [m for m, v in margins.items() if v < 0]
        ok = (len(failing) == len(F27)) if want_all else bool(failing)
        checker.check(
            f'frontier: theta = {label} FAILS '
            f'{"every class" if want_all else "feasibility"}',
            ok,
            f'{len(failing)}/18 classes fail',
        )


def check_mirror(checker: Checker, weights: Any) -> None:
    """3n-1 mirror: negation relabeling, identical margins."""
    mirror = derive_tables(b=-1)
    iso = all(mirror[27 - m] == [(s, (9 - g) % 9) for s, g in TABLES[m]] for m in F27)
    checker.check(
        '3n-1 mirror: term tables = negation relabeling '
        '(m -> 27-m, r9 -> 9-r9) of C tables',
        iso,
    )
    relabeled = {27 - m: CLASS_VECTOR[m] for m in F27}
    mm = cert_margins(relabeled, mirror, weights)
    cm = cert_margins(CLASS_VECTOR, TABLES, weights)
    checker.check(
        '3n-1 mirror: relabeled vector satisfies the mirror '
        'certificate with IDENTICAL margins',
        sorted(mm.values()) == sorted(cm.values()) and all(v > 0 for v in mm.values()),
    )


def check_window(checker: Checker, w_top: Any) -> None:
    """Lemma D3 against the real map (not just residue algebra)."""
    ok_o = ok_terms = ok_lift = True
    for w in range(1, w_top + 1, 2):
        if w % 3 == 0:
            continue
        k0 = k0_of(w)
        zs = [2 ** (k0 + 2 * i) * w for i in range(9)]
        if sorted(z % 27 for z in zs) != [1, 4, 7, 10, 13, 16, 19, 22, 25]:
            ok_o = False
        terms = []
        for z in zs:
            if not (z % 6 == 4):  # branch node on the real ray
                raise AssertionError((w, z))
            u = (z - 1) // 3
            if u % 3 != 0:
                s = (z // w).bit_length() - 1
                terms.append((s, u % 9))
        if terms != TABLES[w % 27]:
            ok_terms = False
        # D3(iv) on actual ray elements: the three mod-81 lift classes
        # of w send each term's child to the three mod-27 lifts of r9
        for s, g in TABLES[w % 27]:
            got = {(2**s * (w + 27 * j) - 1) // 3 % 27 for j in range(3)}
            if got != {g, g + 9, g + 18}:
                ok_lift = False
    checker.check(
        f'D3(iii) on the real map: nine branch nodes hit O '
        f'once each, fertile odd w <= {w_top}',
        ok_o,
    )
    checker.check(
        f'D3(i) on the real map: children match the class '
        f'table of w mod 27 term-by-term, w <= {w_top}',
        ok_terms,
    )
    checker.check(f'D3(iv) lift-image exactness on ray elements, w <= {w_top}', ok_lift)


def designated_child(m: Any) -> Any:
    """Step A: first fertile NON-CYCLE child of R(m)'s first triple.

    Returns (u, s).
    """
    k0 = {4: 0, 2: 1, 1: 2, 5: 1}[m % 6]
    for i in range(3):
        s = k0 + 2 * i
        u, rem = divmod(2**s * m - 1, 3)
        if rem == 0 and u % 3 != 0 and is_noncycle(u):
            return u, s
    return None


def check_step_a(checker: Checker, m_top: Any) -> None:
    """Check step a."""
    checker.check(
        'Step A worked instances: m=1,2,4 -> u=5 at s=4,3,2',
        designated_child(1) == (5, 4)
        and designated_child(2) == (5, 3)
        and designated_child(4) == (5, 2),
    )
    ok = True
    for m in range(1, m_top + 1):
        if m % 3 == 0:
            continue
        got = designated_child(m)
        if got is None:
            ok = False
            break
        u, s = got
        if not (s <= 6 and 3 * u + 1 == 2**s * m and 3 * u < 64 * m):
            ok = False
            break
        v, hops = u, 0  # membership: forward orbit of u must hit m
        while v != m and hops < 200:
            v, hops = c_step(v), hops + 1
        if v != m:
            ok = False
            break
    checker.check(
        f'Step A: designated fertile non-cycle child exists '
        f'with s <= 6, u < (64/3)m, u in Pred(m), all fertile '
        f'm <= {m_top}',
        ok,
    )


def floor_quarter_pow2(mult: Any, q4: Any) -> Any:
    """Floor(mult * 2^{q4/4}) for integers mult >= 0, q4 >= 0, exactly: = floor((mult^4 2^q4)^(1/4))."""
    return inth_root(mult**4 * 2**q4, 4)


def check_recursion(checker: Checker, w_top: Any, q4_top: Any, deep: Any) -> None:
    """Lemma F at J = 1 on box-closure counts, QUARTER-INTEGER heights y = q4/4 (boxes floored exactly via fourth roots); usable terms s_i <= y.

    0 violations required.
    """
    grid = []
    for w in range(5, w_top + 1, 2):
        if w % 3 == 0 or not is_noncycle(w):
            continue
        grid += [(w, q4) for q4 in range(4 * k0_of(w), q4_top + 1)]
    grid += deep
    pairs = violations = fractional = 0
    for w, q4 in grid:
        pairs += 1
        fractional += q4 % 4 != 0
        lhs = box_count(w, floor_quarter_pow2(w, q4))
        rhs = 0
        for i in range(9):
            s = k0_of(w) + 2 * i
            if 4 * s > q4:
                break
            z = 2**s * w
            u = (z - 1) // 3
            if u % 3 != 0:
                rhs += box_count(u, floor_quarter_pow2(z - 1, q4 - 4 * s))
        if lhs < rhs:
            violations += 1
    checker.check(
        f'Lemma F recursion control at quarter-integer y: 0 '
        f'violations on {pairs} (w, y) pairs ({fractional} '
        f'fractional; fertile odd non-cycle w <= {w_top}, '
        f'y <= {Fraction(q4_top, 4)}, deep spots '
        f'{sorted({w for w, _ in deep})})',
        violations == 0,
        f'{violations} violations',
    )


def check_theorem(checker: Checker, roots: Any, x_max: Any) -> None:
    """P_m(x) >= c_3 (x/m)^(149/256) for all real x in [m, x_max] via arrival points: on [p_i, p_{i+1}) the count is i and the floor is increasing, so the pure-integer check (i den)^256 m^149 >= num^256 p_{i+1}^149 at every consecutive pair (plus the tail at x_max) covers every real x."""
    num, den = C_3.numerator, C_3.denominator
    num_q, den_q = num**256, den**256
    for m in roots:
        cache = {}
        arrivals = [n for n in range(1, x_max + 1) if reaches(n, m, cache)]
        m_p = m**149
        ok = m in arrivals  # P_m(m) >= 1
        for i in range(1, len(arrivals)):
            if arrivals[i] <= m:
                continue  # below the claim's range x >= m
            if i**256 * den_q * m_p < num_q * arrivals[i] ** 149:
                ok = False
                break
        if len(arrivals) ** 256 * den_q * m_p < num_q * x_max**149:
            ok = False
        checker.check(
            f'theorem: floor holds for all real x in '
            f'[{m}, {x_max}], root m = {m} '
            f'(P = {len(arrivals)})',
            ok,
        )


def main() -> Any:
    """Run the evidence verification suite."""
    arguments = evidence_parser(
        'Verify L148: the 149/256 predecessor-pressure floor (ladder '
        'rung 3) and its exact-rational Perron certificate.'
    ).parse_args()
    quick = arguments.quick
    checker = Checker()

    window_top = 100 if quick else 1000
    step_a_top = 60 if quick else 400
    # quarter-grid recursion: quick w <= 13, y <= 41/4; full w <= 25,
    # y <= 51/4 plus deep spots straddling the s = 17, 18 thresholds
    rec_w_top, rec_q4_top = (13, 41) if quick else (25, 51)
    deep = [] if quick else [(w, q4) for w in (5, 7, 13) for q4 in (69, 72, 73)]
    theorem_roots = [5, 7] if quick else [1, 4, 5, 7, 8, 11, 25]
    x_max = 2**13 if quick else 2**18

    check_tables(checker)
    weights = check_certificate(checker)
    check_frontier(checker)
    check_mirror(checker, weights)
    check_window(checker, window_top)
    check_step_a(checker, step_a_top)
    check_recursion(checker, rec_w_top, rec_q4_top, deep)
    check_theorem(checker, theorem_roots, x_max)

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
