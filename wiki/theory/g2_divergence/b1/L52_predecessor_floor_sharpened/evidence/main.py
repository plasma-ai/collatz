#!/usr/bin/env python3
"""Evidence for L52 (predecessor floor sharpened to 27/64).

What this checks
----------------
1. Term tables: the six class rows (four (s, gamma) pairs each) are
   RE-DERIVED from the map (powers of 2 mod 9, the mod-9 window rule)
   and must equal the pinned tables of _proof.md; smax = 12.
2. Truncation classification: the exact branch rule at delta = 1/16
   (3^16 > 2^15 -> truncate s = 1; 3^16 < 2^31 -> keep s = 2, and
   2^{16s-1} only grows with s).
3. Weight soundness, hypothesis (a): this script constructs its OWN
   rational weights w(s) (integer 64th/1024th roots at denominator
   2^48 -- NOT the historical table; lower bounds are one-sided-safe)
   and certifies each as a pure integer inequality:
   w(s)^64 2^{27s} <= 3^27 (s >= 2), w(1)^1024 2^27 <= 1.
4. Certificate inequalities, hypothesis (b): with the pinned class
   vector, c_m <= sum cmin_gamma w(s) for all six classes, margins
   strictly positive (exact rationals).
5. Min-normalization: min c_m = c_7 = 1, cmin_1 = c_7, cmin_2 = c_5.
6. The final constant: (c_* c_max)^64 2^486 <= 3^27 certifies
   c_* <= Delta (3/64)^{27/64} (Step F; tight to ~6e-8 relative), and
   c_*^64 2^162 <= 3^27 gives Step B's c_* <= (3/64)^{27/64}.
7. Frontier controls (a too-high exponent must FAIL): with the same
   class vector and freshly derived sound weights, theta = 28/64
   fails hypothesis (b) in EVERY class, and theta = 273/640 = 0.4265625
   (just above the J = 2 frontier ~0.4261) already fails in at least
   one class.
8. 3n-1 mirror (mandatory sign-blindness control): the mirror system
   (branch z == 2 mod 6, children (z+1)/3, fertile classes {2,5,8}
   mod 9) has term tables EXACTLY the negation relabeling
   m -> 9 - m, gamma -> 3 - gamma of C's, and the relabeled class
   vector satisfies the mirror certificate with IDENTICAL margins --
   bit-identical frontier.
9. Step A worked instances (m = 1 -> u = 5 at s = 4; m = 2 -> u = 5
   at s = 3; m = 4 -> u = 5 at s = 2) and, for every root m <= M with
   3 nmid m: the first branch-node triple of R(m) yields a designated
   child u fertile, odd, non-cycle (forward-orbit check), u in
   Pred(m), 3u + 1 = 2^s m with s <= 6.
10. Recursion control (Lemma F as stated): box-closure counts
    G_w(y) = P*_w(2^y w) computed by exact backward BFS; for every
    fertile odd non-cycle w <= W and every integer y in [k0(w), 12],
    G_w(y) >= sum over usable fertile terms (s_i <= y) of
    G_{u_i}(X_i) with the EXACT per-term box X_i = 2^{y-s_i}(z_i - 1).
    0 violations required. (Integer-y sampling; real-y coverage in
    the proof is by monotonicity, not sampling -- see _proof.md
    Remark 5.)
11. The theorem end-to-end at real-x resolution: for each root m in a
    battery (odd, even, trivial-cycle members), enumerate
    Pred(m) cap [1, X] by forward sweep; P_m is a step function
    jumping at the sorted arrivals, so checking the pure-integer
    inequality (i den)^64 m^27 >= num^64 p_{i+1}^27 at consecutive
    arrivals (plus the tail at X) verifies
    P_m(x) >= c_* (x/m)^{27/64} for ALL real x in [m, X].

Exact integer/rational arithmetic only (Fraction; floats appear only
in printed margins for scale). Deterministic. Exit 0 iff all checks
pass.

Runtime: ~1 s (--quick), ~15 s (default = full; the cost is the
backward-BFS recursion control over 184 (w, y) pairs and the forward
sweeps to X = 2^18).
"""

from __future__ import annotations

import sys
from fractions import Fraction
from typing import Any

from tools import Checker, c_step, evidence_parser

# ---------------------------------------------------------- pinned data

THETA_P, THETA_Q = 27, 64
DELTA_NUM, DELTA_DEN = 1, 16
SMAX = 12
C_STAR = Fraction(8095023335726428583502783, 2166063406385685928716795904)

CLASS_VECTOR = {
    1: Fraction(94042664, 52399949),
    2: Fraction(86978903, 39502253),
    4: Fraction(134294724, 79196015),
    5: Fraction(128843837, 96175980),
    7: Fraction(1),
    8: Fraction(189169462, 94560881),
}
C_MAX = CLASS_VECTOR[2]

TABLES = {
    1: [(2, 1), (4, 2), (8, 1), (10, 2)],
    2: [(1, 1), (3, 2), (7, 1), (9, 2)],
    4: [(2, 2), (6, 1), (8, 2), (12, 1)],
    5: [(3, 1), (5, 2), (9, 1), (11, 2)],
    7: [(4, 1), (6, 2), (10, 1), (12, 2)],
    8: [(1, 2), (5, 1), (7, 2), (11, 1)],
}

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
    """Is odd w off every C-cycle? Forward orbit: revisiting w means cycle; reaching the trivial cycle {1,2,4} without revisiting w means non-cycle (deterministic orbits)."""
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


def derive_tables(b: Any = 1, blocks: Any = 2) -> Any:
    """Re-derive the (s, gamma) term tables of Lemma G from the map: z_i = 2^{s_i} w with s_i = k0 + 2i, gamma from z_i mod 9 via the window rule.

    b=1: z mod 9 in {1,4,7} -> gamma 0,1,2; b=-1: z mod 9 in {8,2,5} -> gamma 0,1,2 (children (z+1)/3).
    """
    gamma_rule = {1: 0, 4: 1, 7: 2} if b == 1 else {8: 0, 2: 1, 5: 2}
    out = {}
    for m in F9:
        terms = []
        for i in range(3 * blocks):
            s = k0_of(m, b) + 2 * i
            gamma = gamma_rule[(pow(2, s, 9) * m) % 9]
            if gamma:
                terms.append((s, gamma))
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
    """Exact branch rule at delta = 1/16: truncate shift s iff alpha - s >= -delta, i.e.

    3^16 >= 2^{16s - 1} (the rule depends on delta only, not on theta).
    """
    return 2 ** (DELTA_DEN * s - DELTA_NUM) <= 3**DELTA_DEN


def derive_weight(s: Any, p: Any, q: Any, prec: Any = 48) -> Any:
    """A certified rational lower bound w(s) <= lambda^{-t(s)} at lambda = 2^{p/q}, denominator 2^prec, via integer roots.

    Untruncated: w^q <= 3^p 2^{q*prec - p*s}. Truncated: w^{q*16} <= 2^{q*16*prec - p}; when that root order is large the closed form 2^(-x) >= 1 - x (x = p/(16q) in [0, 1]) is used instead -- soundness is certified by the same integer check either way, and only s = 1 carries this weight.
    """
    if truncated(s):
        big_q = q * DELTA_DEN
        if big_q > 4096:
            return 1 - Fraction(p * DELTA_NUM, big_q)
        a = inth_root(2 ** (big_q * prec - p * DELTA_NUM), big_q)
        while a**big_q * 2 ** (p * DELTA_NUM) > 2 ** (big_q * prec):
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
    """rhs_m - c_m for hypothesis (b), exact Fractions."""
    cmin = {g: min(vector[m] for m in F9 if m % 3 == g) for g in (1, 2)}
    return {
        m: sum(cmin[g] * weights[s] for s, g in terms) - vector[m]
        for m, terms in tables.items()
    }


# --------------------------------------------------------------- checks


def check_tables(checker: Checker) -> None:
    """Check tables."""
    derived = derive_tables()
    checker.check('term tables re-derived from the map == pinned', derived == TABLES)
    smax = max(s for terms in TABLES.values() for s, _ in terms)
    checker.check('smax = 12', smax == SMAX)
    checker.check('truncation rule: 3^16 > 2^15 (truncate s = 1)', 3**16 > 2**15)
    checker.check('truncation rule: 3^16 < 2^31 (keep s = 2)', 3**16 < 2**31)


def check_certificate(checker: Checker) -> Any:
    """Check certificate."""
    shifts = sorted({s for terms in TABLES.values() for s, _ in terms})
    weights = {s: derive_weight(s, THETA_P, THETA_Q) for s in shifts}
    checker.check(
        'weights: own derivation, all sound (integer form)',
        all(weight_sound(s, w, THETA_P, THETA_Q) for s, w in weights.items()),
    )
    checker.check(
        'class vector min-normalized: min c_m = c_7 = 1',
        min(CLASS_VECTOR.values()) == CLASS_VECTOR[7] == 1,
    )
    cmin = {g: min(CLASS_VECTOR[m] for m in F9 if m % 3 == g) for g in (1, 2)}
    checker.check(
        'cmin_1 = c_7, cmin_2 = c_5',
        cmin[1] == CLASS_VECTOR[7] and cmin[2] == CLASS_VECTOR[5],
    )
    margins = cert_margins(CLASS_VECTOR, TABLES, weights)
    checker.check(
        'certificate inequalities: all six margins > 0',
        all(v > 0 for v in margins.values()),
        'margins '
        + ', '.join(f'm={m}: {float(v):.2e}' for m, v in sorted(margins.items())),
    )
    lhs = (C_STAR * C_MAX) ** 64 * 2**486
    checker.check(
        'Step F: (c_* c_max)^64 2^486 <= 3^27 (certifies c_* <= Delta (3/64)^(27/64))',
        lhs <= 3**27,
        f'relative slack {float(1 - lhs / 3**27):.1e}',
    )
    checker.check(
        'Step B: c_*^64 2^162 <= 3^27 (c_* <= (3/64)^(27/64))',
        C_STAR**64 * 2**162 <= 3**27,
    )
    return weights


def check_frontier(checker: Checker) -> None:
    """A too-high exponent must fail hypothesis (b) with this class vector (weights re-derived soundly at the higher exponent)."""
    for p, q, want_all, label in (
        (28, 64, True, '28/64 = 0.4375'),
        (273, 640, False, '273/640 = 0.4265625'),
    ):
        shifts = sorted({s for t in TABLES.values() for s, _ in t})
        weights = {s: derive_weight(s, p, q) for s in shifts}
        if not (all(weight_sound(s, w, p, q) for s, w in weights.items())):
            raise AssertionError(
                'check failed: all(weight_sound(s, w, p, q) for s, w in weights.items())'
            )
        margins = cert_margins(CLASS_VECTOR, TABLES, weights)
        failing = [m for m, v in margins.items() if v < 0]
        ok = (len(failing) == len(F9)) if want_all else bool(failing)
        checker.check(
            f'frontier: theta = {label} FAILS '
            f'{"every class" if want_all else "feasibility"}',
            ok,
            f'failing classes {sorted(failing)}',
        )


def check_mirror(checker: Checker, weights: Any) -> None:
    """3n-1 mirror: negation relabeling, identical margins."""
    mirror = derive_tables(b=-1)
    iso = all(mirror[9 - m] == [(s, 3 - g) for s, g in TABLES[m]] for m in F9)
    checker.check(
        '3n-1 mirror: term tables = negation relabeling '
        '(m -> 9-m, gamma -> 3-gamma) of C tables',
        iso,
    )
    relabeled = {9 - m: CLASS_VECTOR[m] for m in F9}
    mm = cert_margins(relabeled, mirror, weights)
    cm = cert_margins(CLASS_VECTOR, TABLES, weights)
    checker.check(
        '3n-1 mirror: relabeled vector satisfies the mirror '
        'certificate with IDENTICAL margins',
        sorted(mm.values()) == sorted(cm.values()) and all(v > 0 for v in mm.values()),
    )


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


def check_recursion(checker: Checker, w_top: Any, y_top: Any) -> None:
    """Lemma F on box-closure counts: 0 violations required."""
    pairs = violations = 0
    for w in range(5, w_top + 1, 2):
        if w % 3 == 0 or not is_noncycle(w):
            continue
        k0 = k0_of(w)
        for y in range(k0, y_top + 1):
            pairs += 1
            lhs = box_count(w, 2**y * w)
            rhs = 0
            for i in range(6):
                s = k0 + 2 * i
                if s > y:
                    break
                z = 2**s * w
                u = (z - 1) // 3
                if u % 3 != 0:
                    rhs += box_count(u, 2 ** (y - s) * (z - 1))
            if lhs < rhs:
                violations += 1
    checker.check(
        f'Lemma F recursion control: 0 violations on '
        f'{pairs} (w, y) pairs (fertile odd non-cycle '
        f'w <= {w_top}, k0 <= y <= {y_top})',
        violations == 0,
        f'{violations} violations',
    )


def check_theorem(checker: Checker, roots: Any, x_max: Any) -> None:
    """P_m(x) >= c_* (x/m)^(27/64) for all real x in [m, x_max] via arrival points: on [p_i, p_{i+1}) the count is i and the floor is increasing, so the pure-integer check (i den)^64 m^27 >= num^64 p_{i+1}^27 at every consecutive pair (plus the tail at x_max) covers every real x."""
    num, den = C_STAR.numerator, C_STAR.denominator
    num64, den64 = num**64, den**64
    for m in roots:
        cache = {}
        arrivals = [n for n in range(1, x_max + 1) if reaches(n, m, cache)]
        m27 = m**27
        ok = m in arrivals  # P_m(m) >= 1
        for i in range(1, len(arrivals)):
            if arrivals[i] <= m:
                continue  # below the claim's range x >= m
            if i**64 * den64 * m27 < num64 * arrivals[i] ** 27:
                ok = False
                break
        if len(arrivals) ** 64 * den64 * m27 < num64 * x_max**27:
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
        'Verify L52: the 27/64 predecessor-pressure floor and its '
        'exact-rational Perron certificate.'
    ).parse_args()
    quick = arguments.quick
    checker = Checker()

    step_a_top = 60 if quick else 400
    rec_w_top, rec_y_top = (13, 8) if quick else (50, 12)
    theorem_roots = [5, 7] if quick else [1, 4, 5, 7, 8, 11, 25]
    x_max = 2**13 if quick else 2**18

    check_tables(checker)
    weights = check_certificate(checker)
    check_frontier(checker)
    check_mirror(checker, weights)
    check_step_a(checker, step_a_top)
    check_recursion(checker, rec_w_top, rec_y_top)
    check_theorem(checker, theorem_roots, x_max)

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
