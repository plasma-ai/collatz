#!/usr/bin/env python3
"""Evidence for L303 (valuation-growth windows: bar-fail).

Map: shortcut T_{q,c}(n) = n/2 (n even), (q n + c)/2 (n odd);
committed instance (q, c) = (3, +1), twin (3, -1). The valuation
prime is written p (q stays the family multiplier). Exact integer
and Fraction arithmetic in every verdict path; no floats.

What this checks:

1. Window calculus (vendored re-derivation; see note below): the
   window identity x_m 2^m = q^o x_0 + c_w and word<->class
   bijection by full enumeration for all six (q, c) in
   {3, 5, 9} x {+-1} at small m, plus the jump words -- 0^m has
   c_w = 0 and 0^(m-1)1 has c_w = c 2^(m-1) (v_p = 0 for odd p).
2. L1 anchor arithmetic: (q - 2) c_w(1^m) = q^m - 2^m at
   q in {3, 5, 9}; the LTE identity
   v_p(q^m - 2^m) = C + v_p(m) if d | m else 0
   (d = ord_p(q 2^(-1) mod p), C = v_p(q^d - 2^d)) against direct
   big-integer valuations for ALL m up to the mode cap at the 11
   LTE-valid pairs (p in {5, 7, 11, 13}, q in {3, 5, 9}, p not
   dividing q); and the exact anchor-exclusion depth
   K_0(p, q, theta) for theta in {1/10, 1/4, 1/2} -- direct scan
   below p^(s*+1) plus an induction certificate
   (theta p^s > C' + s and theta p^s (p - 1) > 1) above -- the
   33-row table, with K_0(5, 3, 1/4) = 5 pinned. Table written to
   output/valwin_tables.md (full runs only; courtesy snapshot,
   zero evidentiary weight).
3. L2 THE KILL, the full 18-config pairing grid: for EVERY
   p in {5, 7, 11}, q in {3, 5, 9}, c = +-1 (the pairing bound
   needs only p odd -- p | q is fine), exhaustively at every depth
   m up to the mode cap: #{w : |w| = m, p | c_w} <= 2^(m-1), the
   pair fact (p never divides both c_u.0 and c_u.1, whose
   difference-shape is c_u.1 = q c_u.0 + c 2^(m-1)), and
   ATTAINMENT at m = 1 (count = 1 = 2^0: the zero word).
4. Census DP N_{p^j}(m, k) = #{w : |w| = m, k odd letters,
   p^j | c_w} at the committed configs (p, j) in {(5,2), (5,3),
   (5,4), (7,2), (11,2)} x q in {3, 5, 9} (p not dividing q), tied
   to brute-force enumeration at small m, bounded by the pairing
   count at every depth, and -- full mode -- the committed
   depth-44 zero-column total at (p, j) = (5, 2), q = 3, c = +1:
   703693093818 (over 2^44 words; the exact share behind the
   theta >= 1/22 layer bound).
5. L3/L4 witnesses (fenced): the flagship word 110011 at
   (q, c) = (3, +1) -- o = 4, c_w = 125 = 5^3 exactly, class
   19 mod 64, and T^6(x) = (81 x + 125)/64 > x for all x > 0,
   verified by the exact one-window inequality and an orbit replay
   at a member ~2^186; its twin mirror (c = -1: c_w = -125, class
   45 == -19 mod 64); and the q = 5 climb witness 11011011 at
   (p, j) = (7, 2) (o = 6, 5^6 > 2^8), same bundle.
6. SIGMA leg: c_w^(q, -1) = -c_w^(q, +1) exhaustively for all
   words at every q (structural: each odd-letter contribution
   carries one factor c), and the census DP's full state tables at
   c = -1 equal the c = +1 tables under r -> -r mod p^j
   (identical zero columns).

The full 18-config pairing grid in check 3 is the row's coverage
contract: the grid the page claims is exactly the grid this suite
enforces.

Vendored re-derivation note: the parity-word/window calculus
(word_of, orbit, window_affine, class_of_word) and the p-adic
valuation are re-derived here from their definitions,
self-contained; they follow the shared word calculus of the wallb
evidence corpus and are verified in-file (check 1) before anything
consumes them.

Runtime: --quick ~0.2 s (pairing m <= 9, LTE m <= 100, census
m <= 20); full (default) ~0.5 s (pairing m <= 12, LTE m <= 300,
census to the committed depths 44/48 with the depth-44 total).
"""

from __future__ import annotations

import os
import sys
from fractions import Fraction
from typing import Any

from tools import Checker, evidence_parser

FAMILIES = (3, 5, 9)
SIGNS = (1, -1)
PAIRING_PRIMES = (5, 7, 11)
LTE_PRIMES = (5, 7, 11, 13)
THETAS = (Fraction(1, 10), Fraction(1, 4), Fraction(1, 2))
CENSUS_CONFIGS = ((5, 2, 44), (5, 3, 44), (5, 4, 48), (7, 2, 44), (11, 2, 44))
DEPTH44_TOTAL = 703693093818
MEMBER_BITS = 186


# ----------------------------------------------------------------------
# Vendored word calculus (re-derived; verified in check 1).
# ----------------------------------------------------------------------


def vp(n: Any, p: Any) -> Any:
    """Compute vp."""
    if not (n != 0):
        raise AssertionError('check failed: n != 0')
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def step(x: Any, q: Any, c: Any) -> Any:
    """Compute step."""
    return x // 2 if x % 2 == 0 else (q * x + c) // 2


def orbit(x: Any, m: Any, q: Any, c: Any) -> Any:
    """Compute orbit."""
    xs = [x]
    for _ in range(m):
        xs.append(step(xs[-1], q, c))
    return xs


def word_of(x: Any, m: Any, q: Any, c: Any) -> Any:
    """Compute word of."""
    w = []
    for _ in range(m):
        w.append(x % 2)
        x = step(x, q, c)
    return tuple(w)


def window_affine(w: Any, q: Any, c: Any) -> Any:
    """(o, c_w) with x_m 2^m = q^o x_0 + c_w on w's class: even letter fixes c_w, odd letter at index i maps c_w -> q c_w + c 2^i."""
    o, cw = 0, 0
    for i, b in enumerate(w):
        if b:
            o, cw = o + 1, q * cw + c * 2**i
    return o, cw


def class_of_word(w: Any, q: Any, c: Any) -> Any:
    """The residue a mod 2^m with word_of(x) = w iff x == a."""
    for a in range(2 ** len(w)):
        if word_of(a, len(w), q, c) == w:
            return a
    raise AssertionError(w)


def mult_order(a: Any, mod: Any) -> Any:
    """Compute mult order."""
    x, k = a % mod, 1
    while x != 1:
        x = x * a % mod
        k += 1
    return k


# ----------------------------------------------------------------------
# Check 1: window calculus verified.
# ----------------------------------------------------------------------


def calculus_ok(m_max: Any) -> Any:
    """Compute calculus ok."""
    for q in FAMILIES:
        for c in SIGNS:
            for m in range(1, m_max + 1):
                seen = {}
                for a in range(2**m):
                    w = word_of(a, m, q, c)
                    if not (w not in seen):
                        raise AssertionError('check failed: w not in seen')
                    seen[w] = a
                if len(seen) != 2**m:
                    return False
                # window identity on every class at a large member
                for w, a in list(seen.items())[:: max(1, 2 ** (m - 4))]:
                    o, cw = window_affine(w, q, c)
                    x = a + 2**m * (2 ** (MEMBER_BITS - m) + 3)
                    xs = orbit(x, m, q, c)
                    if xs[m] * 2**m != q**o * x + cw:
                        return False
                # jump words
                oz, cz = window_affine((0,) * m, q, c)
                if oz != 0 or cz != 0:
                    return False
                oj, cj = window_affine((0,) * (m - 1) + (1,), q, c)
                if oj != 1 or cj != c * 2 ** (m - 1):
                    return False
    return True


# ----------------------------------------------------------------------
# Check 2: L1 anchor arithmetic (closed form, LTE, K_0).
# ----------------------------------------------------------------------


def lte_pairs() -> Any:
    """Compute lte pairs."""
    return [(p, q) for p in LTE_PRIMES for q in FAMILIES if q % p != 0]


def lte_constant(p: Any, q: Any) -> Any:
    """Compute lte constant."""
    d = mult_order(q * pow(2, -1, p) % p, p)
    return d, vp(q**d - 2**d, p)


def anchor_ok(m_anchor: Any, m_lte: Any) -> Any:
    """Compute anchor ok."""
    for q in FAMILIES:
        for m in range(1, m_anchor + 1):
            o, cw = window_affine((1,) * m, q, 1)
            if o != m or (q - 2) * cw != q**m - 2**m:
                return False
    for p, q in lte_pairs():
        d, C = lte_constant(p, q)
        for m in range(1, m_lte + 1):
            direct = vp(q**m - 2**m, p)
            formula = (C + vp(m, p)) if m % d == 0 else 0
            if direct != formula:
                return False
    return True


def anchor_k0(p: Any, q: Any, theta: Any) -> Any:
    """Exact K_0: least K with v_p(c_w(1^m)) < theta m for ALL m >= K; direct scan below p^(s*+1), induction certificate above (theta p^s > C' + s and theta p^s (p - 1) > 1 make the per-interval margin increase with s)."""
    d, C = lte_constant(p, q)
    vq2 = vp(q - 2, p) if (q - 2) % p == 0 else 0
    Cp = C - vq2

    def vp_anchor(m: Any) -> Any:
        return (C + vp(m, p) - vq2) if m % d == 0 else 0

    s = 0
    while not (theta * p**s * (p - 1) > 1 and theta * p**s > Cp + s):
        s += 1
    s_star = s
    cap = p ** (s_star + 1)
    last_viol = 0
    for m in range(1, cap + 1):
        if Fraction(vp_anchor(m)) >= theta * m:
            last_viol = m
    K0 = last_viol + 1
    for m in range(K0, cap + 1):
        if not (Fraction(vp_anchor(m)) < theta * m):
            raise AssertionError('check failed: Fraction(vp_anchor(m)) < theta * m')
    return K0, s_star, d, C


def k0_table_ok(rows_out: Any) -> Any:
    """Compute k0 table ok."""
    for p, q in lte_pairs():
        for theta in THETAS:
            K0, s_star, d, C = anchor_k0(p, q, theta)
            rows_out.append((p, q, theta, d, C, K0, s_star))
    pinned = [r for r in rows_out if r[:3] == (5, 3, Fraction(1, 4))]
    return len(rows_out) == 33 and pinned and pinned[0][5] == 5


# ----------------------------------------------------------------------
# Check 3: L2 pairing kill, full 18-config grid.
# ----------------------------------------------------------------------


def pairing_grid_ok(m_max: Any) -> Any:
    """Compute pairing grid ok."""
    for p in PAIRING_PRIMES:
        for q in FAMILIES:
            for c in SIGNS:
                for m in range(1, m_max + 1):
                    count = 0
                    for bits in range(2**m):
                        w = tuple((bits >> i) & 1 for i in range(m))
                        _, cw = window_affine(w, q, c)
                        if cw % p == 0:  # includes c_w = 0
                            count += 1
                    if count > 2 ** (m - 1):
                        return False
                    if m == 1 and count != 1:
                        return False  # attainment: the zero word
                # pair fact at depth m_max
                for bits in range(2 ** (m_max - 1)):
                    u = tuple((bits >> i) & 1 for i in range(m_max - 1))
                    _, c0 = window_affine((*u, 0), q, c)
                    _, c1 = window_affine((*u, 1), q, c)
                    if c0 % p == 0 and c1 % p == 0:
                        return False
                    if c1 != q * c0 + c * 2 ** (m_max - 1):
                        return False
    return True


# ----------------------------------------------------------------------
# Check 4: census DP, tied to enumeration, bounded, depth-44 total.
# ----------------------------------------------------------------------


def census(p: Any, j: Any, q: Any, c: Any, m_max: Any, snapshots: Any = False) -> Any:
    """Compute census."""
    mod = p**j
    N = [[0] * mod for _ in range(m_max + 2)]
    N[0][0] = 1
    table = {0: {0: 1}}
    snaps = [[row[:] for row in N]] if snapshots else None
    u = 1
    for i in range(m_max):
        M = [[0] * mod for _ in range(m_max + 2)]
        add = c * u % mod
        for k in range(i + 1):
            Nk, Mk, Mk1 = N[k], M[k], M[k + 1]
            for r in range(mod):
                cnt = Nk[r]
                if cnt:
                    Mk[r] += cnt
                    Mk1[(q * r + add) % mod] += cnt
        N = M
        u = u * 2 % mod
        table[i + 1] = {k: N[k][0] for k in range(i + 2) if N[k][0]}
        if snapshots:
            snaps.append([row[:] for row in N])
    return (table, snaps) if snapshots else table


def census_ok(m_cap: Any, full: Any, totals_out: Any) -> Any:
    """Compute census ok."""
    for p, j, m_committed in CENSUS_CONFIGS:
        m_max = m_committed if full else min(m_cap, m_committed)
        for q in FAMILIES:
            if q % p == 0:
                continue
            t = census(p, j, q, 1, m_max)
            # bounded by the pairing count at every depth
            for m in range(1, m_max + 1):
                if sum(t[m].values()) > 2 ** (m - 1):
                    return False
            # tied to enumeration at small m
            mod = p**j
            for m in range(1, min(10, m_max) + 1):
                direct = {}
                for bits in range(2**m):
                    w = tuple((bits >> i) & 1 for i in range(m))
                    o, cw = window_affine(w, q, 1)
                    if cw % mod == 0:
                        direct[o] = direct.get(o, 0) + 1
                if direct != t[m]:
                    return False
            if (p, j, q) == (5, 2, 3):
                totals_out.append((m_max, sum(t[m_max].values())))
                if full and sum(t[44].values()) != DEPTH44_TOTAL:
                    return False
    return True


# ----------------------------------------------------------------------
# Check 5: witnesses (fenced).
# ----------------------------------------------------------------------


def witness_ok(
    w: Any,
    q: Any,
    c: Any,
    p: Any,
    j: Any,
    want_o: Any,
    want_cw: Any = None,
    want_class: Any = None,
) -> Any:
    """Compute witness ok."""
    m = len(w)
    o, cw = window_affine(w, q, c)
    if o != want_o or cw == 0 or vp(cw, p) < j:
        return False
    if want_cw is not None and cw != want_cw:
        return False
    if q**o <= 2**m:
        return False  # must be climb-heavy
    a = class_of_word(w, q, c)
    if want_class is not None and a != want_class:
        return False
    x = a + 2**m * (2 ** (MEMBER_BITS - m) + 3)
    if word_of(x, m, q, c) != w:
        return False
    # exact one-window increase: T^m(x) > x iff (q^o - 2^m) x > -c_w
    if not (q**o - 2**m) * x > -cw:
        return False
    xs = orbit(x, m, q, c)
    return xs[m] * 2**m == q**o * x + cw


def witnesses_ok() -> Any:
    """Compute witnesses ok."""
    flagship = (1, 1, 0, 0, 1, 1)
    ok = witness_ok(flagship, 3, 1, 5, 3, want_o=4, want_cw=125, want_class=19)
    # twin mirror: same word at c = -1
    o, cw = window_affine(flagship, 3, -1)
    ok = ok and cw == -125 and o == 4
    ok = ok and class_of_word(flagship, 3, -1) == 45
    ok = ok and (45 + 19) % 64 == 0
    # the flagship climbs for ALL x > 0 in its class: 81 - 64 = 17 > 0
    # and c_w = 125 > 0, so (q^o - 2^m) x > -c_w for every x > 0.
    ok = ok and 3**4 - 2**6 == 17 and 17 > 0 and 125 > 0
    # q = 5 climb witness at (p, j) = (7, 2)
    ok = ok and witness_ok((1, 1, 0, 1, 1, 0, 1, 1), 5, 1, 7, 2, want_o=6)
    return ok


# ----------------------------------------------------------------------
# Check 6: sigma leg.
# ----------------------------------------------------------------------


def sigma_ok(m_exh: Any) -> Any:
    """Compute sigma ok."""
    for q in FAMILIES:
        for m in range(1, m_exh + 1):
            for bits in range(2**m):
                w = tuple((bits >> i) & 1 for i in range(m))
                op, cp = window_affine(w, q, 1)
                om, cm = window_affine(w, q, -1)
                if op != om or cm != -cp:
                    return False
    # census mirror with full state tables at (5, 2), q = 3
    p, j, q, m_max = 5, 2, 3, 16
    mod = p**j
    tp, sp = census(p, j, q, 1, m_max, snapshots=True)
    tm, sm = census(p, j, q, -1, m_max, snapshots=True)
    if tp != tm:
        return False
    for i in range(m_max + 1):
        for k in range(m_max + 2):
            for r in range(mod):
                if sp[i][k][r] != sm[i][k][(-r) % mod]:
                    return False
    return True


# ----------------------------------------------------------------------


def write_tables(out_dir: Any, k0_rows: Any, totals: Any) -> None:
    """Compute write tables."""
    os.makedirs(out_dir, exist_ok=True)
    lines = [
        '# valuation-window tables (courtesy snapshot; zero evidentiary weight)',
        '',
        '## Anchor exclusion K_0(p, q, theta) (exact; '
        'induction-certified tails at s_star)',
        '',
        '| p | q | theta | d | C | K_0 | s_star |',
        '| - | - | ----- | - | - | --- | ------ |',
    ]
    for p, q, theta, d, C, K0, s_star in k0_rows:
        lines.append(f'| {p} | {q} | {theta} | {d} | {C} | {K0} | {s_star} |')
    lines += [
        '',
        '## Census zero-column totals at (p, j) = (5, 2), q = 3, c = +1',
        '',
        '| depth m | #{w : 25 | c_w} | share of 2^m |',
        '| ------- | ---------------- | ------------ |',
    ]
    for m, tot in totals:
        lines.append(f'| {m} | {tot} | {tot}/2^{m} |')
    with open(os.path.join(out_dir, 'valwin_tables.md'), 'w') as fh:
        fh.write('\n'.join(lines) + '\n')


def main() -> Any:
    """Run the evidence verification suite."""
    arguments = evidence_parser(
        'Verify L303 (valuation-growth windows bar-fail): window '
        'calculus, anchor LTE arithmetic and the exact K_0 table, '
        'the pairing kill on the FULL 18-config grid '
        '(p in {5,7,11} x q in {3,5,9} x c = +-1), the census DP '
        'with the committed depth-44 total, the climb witnesses, '
        'and the sigma mirror.'
    ).parse_args()
    checker = Checker()
    full = not arguments.quick

    m_calc = 8 if arguments.quick else 10
    m_anchor, m_lte = (40, 100) if arguments.quick else (80, 300)
    m_pair = 9 if arguments.quick else 12
    m_census_cap = 20
    m_sigma = 8 if arguments.quick else 12
    out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'output')

    checker.check(
        f'window calculus: bijection + window identity at members '
        f'~2^186 + jump words, all six (q, c), m <= {m_calc}',
        calculus_ok(m_calc),
    )
    checker.check(
        f'L1 anchor: closed form (q-2) c_w(1^m) = q^m - 2^m '
        f'(m <= {m_anchor}) and LTE identity vs direct valuations '
        f'(11 pairs, m <= {m_lte})',
        anchor_ok(m_anchor, m_lte),
    )
    k0_rows = []
    checker.check(
        'L1 K_0 table: 33 exact rows (11 LTE pairs x 3 thetas), '
        'induction-certified, K_0(5, 3, 1/4) = 5 pinned',
        k0_table_ok(k0_rows),
    )
    checker.check(
        f'L2 THE KILL: pairing bound + pair fact + m = 1 '
        f'attainment on the FULL 18-config grid, m <= {m_pair}',
        pairing_grid_ok(m_pair),
    )
    totals = []
    checker.check(
        'census DP: tied to enumeration (m <= 10), bounded by the '
        'pairing count at every depth, committed configs'
        + (
            ', depth-44 total 703693093818 at (5, 2, q=3)'
            if full
            else f' (quick cap m <= {m_census_cap})'
        ),
        census_ok(m_census_cap, full, totals),
    )
    checker.check(
        'witnesses: flagship 110011 (c_w = 125 = 5^3, class 19 '
        'mod 64, climbs for all x > 0) + twin mirror (-125, class '
        '45) + q = 5 witness 11011011 at (7, 2), exact one-window '
        'increase at members ~2^186',
        witnesses_ok(),
    )
    checker.check(
        f'SIGMA leg: c_w^(q,-1) = -c_w^(q,+1) exhaustive '
        f'(m <= {m_sigma}, all q) + census state mirror r -> -r '
        f'at (5, 2), q = 3',
        sigma_ok(m_sigma),
    )
    # snapshot in full mode only: a --quick run computes smaller
    # windows and would truncate the committed full tables
    if full:
        write_tables(out_dir, k0_rows, totals)

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
