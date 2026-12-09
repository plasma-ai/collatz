#!/usr/bin/env python3
"""Evidence for L58 (window-schedule certificates).

What this checks
----------------
1. Lemma A (one-step difference inequalities) on true tree data,
   both signs, k in {2, 5}: over backward-BFS enumerations of
   tree_eps(1), at every class d and a geometric off-lattice grid of
   arguments z, f_d(z) >= f_{2^-1 d}(z/2) + g_{a'(d),d}((3z+eps)/2),
   and the partition identity sum_lifts g_{a,d}(y) = f_a(y) as an
   EXACT equality at every available class.
2. Lemma B (canonical-argument compatibility): the X-free residues
   of inequalities (i) and (ii) are >= 0 for all o <= 30, both
   signs, in exact rational arithmetic -- with equality at eps = -1
   in (ii) (the all-odd path is tight); (iii) reduces to beta <= Bhi
   and s(o) <= s(D), checked per window cell of the k = 2 witness.
3. Proposition P1 (trivial windows = L15 certificates), the
   regression gate: the coefficient flow with a point window and
   full retirement at the single top cell equals the L15 game DP
   index-by-index at EVERY cell, and the flow-side Bellman
   iteration (30 rounds, gcd-normalized, unit-indicator seed --
   identical algorithm to L15's evidence) reproduces the L15
   certificate table rows bit-identically: k = 2 at (12, 3) with
   gamma = 283/1000, k = 3 at (14, 5) with 3881/10000, k = 4 at
   (14, 5) with 1093/2500, both signs, exact r^q >= beta^p.
4. The windowed k = 2 table row, certified FRESH: window top
   Bhi = 2^19/3^4, window [Bhi/2, Bhi], D = 18 -- the window
   contains exactly the 5 cells (12,0), (13,1), (13,2), (14,3),
   (14,4) -- full retirement at all 5, Bellman 30 rounds, both
   signs independently: r > 1 bit-identical across signs, weight
   vectors exactly N-related, gamma truncation 3668/10000, exact
   integer certification r^2500 >= Bhi^917, and the strict-gain
   comparison 917/2500 > 283/1000.
5. Lemma C (round inequality) on true tree data, eps = +1, bases 1
   and 5 (a proper subtree), for both the windowed and the trivial
   k = 2 certificates, on a geometric off-lattice X grid: exact
   rational cross-multiplication, zero violations. (At eps = -1 the
   shift s(18) = (3/2)^18 - 1 blanks the right side at any
   enumerable scale -- those instances are vacuous here and their
   content is carried by the transport check of leg 7 plus leg 1's
   both-sign Lemma A; recorded honestly, as in the claim's
   scrutiny notes.)
6. Proposition P2 (k = 1 emptiness persists): (a) the v1
   threshold-policy family over all width-2 windows with tops
   e + o <= 6 certifies nothing (Bellman, both signs); (b) beyond
   interval windows entirely: for EVERY nonempty binary retirement
   subset of the 14 cells at D = 4 (16383 subsets, a superset of
   all window-gated binary schedules), both signs, several weight
   seeds, the min certificate ratio never exceeds 1, and the two
   structural facts of the proof hold per subset (T_0 <= c_0;
   total mass conserved when c_0 = 0).
7. Corollary S (sign transport): the transported +1 windowed
   witness (N*c, same class-blind retire cells) is a bona fide
   eps = -1 certificate with the SAME r, and the retired totals
   transport exactly (T^-_d = T^+_{-d}); plus leg 4's independent
   two-sign search bit-identity.
8. Remark R2 (the split is load-bearing): at k = 1, retiring at
   cells (1,0) and (2,0) in window [2, 4], the split-compliant flow
   retires exactly T = c (ratio 1, no certificate), while the
   retire-AND-continue cheat variant would fake T = 2c (ratio 2,
   i.e. gamma >= 1/2 at level 1, contradicting P2).
9. The stored witness assets (assets/*.json -- the k = 2..9
   certificate and transport witnesses behind the statement's
   windowed-exponent table): every witness re-verified from
   scratch (shape and nondegeneracy, window/depth membership of
   every retire cell, the flow recursion's retired totals
   T_d >= r c_d by exact cross-multiplication, and the exact
   exponent test r^q >= Bhi^p), each table row's gamma pinned
   digit-exact to the loaded witness, the trivial-baseline
   coverage pinned to the table's honesty notes (k = 8 at eps = +1
   only, none at k = 9), and each m1_transport witness checked to
   BE the Corollary S relabel of its p1_win source (c negated
   class-wise, every class-blind component equal). --quick
   flow-verifies the k = 5 witnesses and structurally checks the
   rest (shape, gammas, transport identity); full mode
   flow-verifies every stored witness including the k = 9 pair.

Exact integer/Fraction arithmetic only; no floats. Deterministic.
Exit 0 iff all checks pass.

Runtime: ~4 s (--quick: tree bound 20000, Lemma A at k = 2 only,
table row k = 2 only, P2 subsets at D = 3, witness flow at k = 5
only), ~90 s (default = full: tree bound 200000, Lemma A also at
k = 5, the full P1 table with k = 4, the complete 16383-subset P2
sweep at D = 4 both signs 3 seeds, and every stored witness
flow-verified -- the k = 8/k = 9 witnesses at moduli 6561/19683
dominate).
"""

from __future__ import annotations

import json
import sys
from fractions import Fraction
from math import gcd
from pathlib import Path
from typing import Any

from tools import Checker, evidence_parser

# ------------------------------------------------------------- system


def avail(a: Any, eps: Any) -> Any:
    """Odd preimage exists exactly at residues == 2 eps (mod 3)."""
    return a % 3 == (2 * eps) % 3


def odd_edges(a: Any, k: Any, eps: Any) -> Any:
    """The 3 lifts d with 3d == 2a - eps (mod 3^k), for available a."""
    if not avail(a, eps):
        return []
    m = 3**k
    c = (2 * a - eps) % m
    base = c // 3
    return [(base + j * 3 ** (k - 1)) % m for j in range(3)]


def preimages(m: Any, eps: Any) -> Any:
    """Positive-integer preimages of m under T_eps."""
    out = [2 * m]
    if (2 * m - eps) % 3 == 0:
        u = (2 * m - eps) // 3
        if u >= 1:
            out.append(u)
    return out


def tree_elements(eps: Any, bound: Any, base: Any = 1) -> Any:
    """tree_eps(base) cap [1, bound], by backward BFS."""
    seen, frontier = {base}, [base]
    while frontier:
        nxt = []
        for m in frontier:
            for u in preimages(m, eps):
                if u <= bound and u not in seen:
                    seen.add(u)
                    nxt.append(u)
        frontier = nxt
    return sorted(seen)


def beta(e: Any, o: Any) -> Any:
    """Compute beta."""
    return Fraction(2 ** (e + o), 3**o)


def shift(o: Any, eps: Any) -> Any:
    """s(o): 0 at eps = +1, (3/2)^o - 1 at eps = -1."""
    return Fraction(0) if eps == +1 else Fraction(3, 2) ** o - 1


# ----------------------------------------------- the coefficient flow


def flow_run(
    k: Any, eps: Any, D: Any, retire_cells: Any, c: Any, keep_f: Any = False
) -> Any:
    """Definition G1 flow with binary full retirement at retire_cells.

    Returns (T, F) where T is the retired-totals vector and F maps
    each cell to its arriving-flow vector (kept only if keep_f).
    """
    mod = 3**k
    lifts = [odd_edges(a, k, eps) for a in range(mod)]
    phi = {(0, 0): list(c)}
    T = [0] * mod
    F_out = {(0, 0): list(c)}
    for depth in range(1, D + 1):
        for e in range(depth + 1):
            o = depth - e
            cur = [0] * mod
            for d in range(mod):
                v = 0
                if e > 0:
                    v += phi[(e - 1, o)][(2 * d) % mod]
                if o > 0 and lifts[d]:
                    v += min(phi[(e, o - 1)][b] for b in lifts[d])
                cur[d] = v
            if keep_f:
                F_out[(e, o)] = list(cur)
            if (e, o) in retire_cells:
                for d in range(mod):
                    T[d] += cur[d]
                phi[(e, o)] = [0] * mod
            else:
                phi[(e, o)] = cur
    return T, F_out


def game_values(k: Any, eps: Any, e_tot: Any, o_tot: Any, c: Any) -> Any:
    """L15 game DP W_c at every cell (e, o) with e <= e_tot, o <= o_tot."""
    mod = 3**k
    lifts = [odd_edges(a, k, eps) for a in range(mod)]
    W = {(0, 0): list(c)}
    for d in range(1, e_tot + o_tot + 1):
        for e in range(max(0, d - o_tot), min(d, e_tot) + 1):
            o = d - e
            cur = [0] * mod
            for a in range(mod):
                v = 0
                if e > 0:
                    v += W[(e - 1, o)][(2 * a) % mod]
                if o > 0 and lifts[a]:
                    v += min(W[(e, o - 1)][b] for b in lifts[a])
                cur[a] = v
            W[(e, o)] = cur
    return W


def flow_bellman(k: Any, eps: Any, D: Any, retire_cells: Any, rounds: Any = 30) -> Any:
    """Bellman weight iteration through the flow (30 rounds, gcd normalize, unit-indicator seed -- the L15 evidence algorithm with the flow in place of the game).

    Returns (c, r), re-verified.
    """
    mod = 3**k
    c = [0 if a % 3 == 0 else 1 for a in range(mod)]
    for _ in range(rounds):
        T, _ = flow_run(k, eps, D, retire_cells, c)
        w = [T[a] if a % 3 != 0 else 0 for a in range(mod)]
        g = 0
        for v in w:
            g = gcd(g, v)
        if g == 0:
            return c, Fraction(0)
        c = [v // g for v in w]
    T, _ = flow_run(k, eps, D, retire_cells, c)
    ratios = [Fraction(T[a], c[a]) for a in range(mod) if c[a] > 0]
    if not ratios:
        return c, Fraction(0)
    r = min(ratios)
    if not (
        all(T[a] * r.denominator >= r.numerator * c[a] for a in range(mod) if c[a] > 0)
    ):
        raise AssertionError(
            'check failed: all(T[a] * r.denominator >= r.numerator * c[a] for a in range(mod) if c[a] > 0)'
        )
    return c, r


def gamma_truncation(r: Any, bhi: Any, digits: Any = 4) -> Any:
    """Largest p/10^digits with r^q >= bhi^p, exact integer test."""
    if r <= 1:
        return Fraction(0)
    q = 10**digits
    lo, hi, rq = 0, q, r**q
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if rq >= bhi**mid:
            lo = mid
        else:
            hi = mid - 1
    return Fraction(lo, q)


def window_cells(k_bhi: Any, D: Any) -> Any:
    """Cells (e, o) with 1 <= e + o <= D and Bhi/2 <= beta <= Bhi."""
    blo = k_bhi / 2
    out = []
    for depth in range(1, D + 1):
        for e in range(depth + 1):
            o = depth - e
            if blo <= beta(e, o) <= k_bhi:
                out.append((e, o))
    return out


# --------------------------------------------- leg 1: Lemma A on trees


def z_grid(zmax: Any) -> Any:
    """Geometric off-lattice grid of Fractions in [10, zmax]."""
    grid, z = [], Fraction(21, 2)
    while z <= zmax:
        grid.append(z)
        z = z * 7 // 4 + Fraction(1, 3)
    return grid


def check_lemma_a(eps: Any, k: Any, bound: Any) -> Any:
    """Lemma A inequality + exact partition identity on tree_eps(1)."""
    mod = 3**k
    inv2 = pow((mod + 1) // 2, 1, mod)  # 2^-1 = (3^k + 1)/2 mod 3^k
    elements = tree_elements(eps, bound)
    child_class = {}
    for m in elements:
        a = m % mod
        if avail(a, eps):
            child_class[m] = ((2 * m - eps) // 3) % mod
    zmax = Fraction(2 * bound - eps, 3)
    for z in z_grid(zmax):
        f = [0] * mod
        g = {}
        y_odd = (3 * z + eps) / 2
        f_half = [0] * mod
        for m in elements:
            a = m % mod
            if m <= z:
                f[a] += 1
            if 2 * m <= z:
                f_half[a] += 1
            if m <= y_odd and m in child_class:
                g[(a, child_class[m])] = g.get((a, child_class[m]), 0) + 1
        for d in range(mod):
            ad = (inv2 * (3 * d + eps)) % mod
            odd_term = g.get((ad, d), 0)
            if f[d] < f_half[(inv2 * d) % mod] + odd_term:
                return False
        # partition identity at y = z (exact), every available class
        f_y = [0] * mod
        g_y = {}
        for m in elements:
            if m <= z:
                a = m % mod
                f_y[a] += 1
                if m in child_class:
                    g_y[(a, child_class[m])] = g_y.get((a, child_class[m]), 0) + 1
        for a in range(mod):
            if avail(a, eps):
                total = sum(g_y.get((a, d), 0) for d in odd_edges(a, k, eps))
                if total != f_y[a]:
                    return False
    return True


# --------------------------------------------- leg 2: Lemma B residues


def check_lemma_b(omax: Any = 30) -> Any:
    """X-free residues of B(i) and B(ii); B(ii) tight at eps = -1."""
    for eps in (+1, -1):
        for o in range(omax + 1):
            s, s1 = shift(o, eps), shift(o + 1, eps)
            if s / 2 > s:  # (i): s/2 <= s
                return False
            residue = s1 - (Fraction(3, 2) * s - Fraction(eps, 2))
            if residue < 0:  # (ii)
                return False
            if eps == -1 and residue != 0:  # tightness
                return False
    return True


# ------------------------------------------- leg 5: Lemma C on trees


def check_lemma_c(
    eps: Any, base: Any, bound: Any, c: Any, r: Any, bhi: Any, D: Any
) -> Any:
    """Phi(X) >= r Phi(X/Bhi - s(D)) on true data, exact arithmetic.

    Returns (ok, nonvacuous_points).
    """
    mod = len(c)
    elements = tree_elements(eps, bound, base)
    s_d = shift(D, eps)
    checked = 0
    X = Fraction(41, 3)
    while bound >= X:
        arg = X / bhi - s_d
        phi_x = sum(c[m % mod] for m in elements if m <= X)
        phi_arg = sum(c[m % mod] for m in elements if m <= arg)
        if phi_x * r.denominator < r.numerator * phi_arg:
            return False, checked
        if phi_arg > 0:
            checked += 1
        X = X * 2 + Fraction(5, 7)
    return True, checked


# ----------------------------------------------- leg 6: P2 at level 1


def p2_threshold_family(rounds: Any = 10, top_depth: Any = 6) -> Any:
    """v1 threshold policies over all width-2 windows, k = 1: best r."""
    best = Fraction(0)
    for eps in (+1, -1):
        for tot in range(1, top_depth + 1):
            for o in range(tot + 1):
                e = tot - o
                bhi = beta(e, o)
                if bhi <= 1:
                    continue
                cells = window_cells(bhi, top_depth)
                depths = sorted({ce + co for ce, co in cells})
                for d0 in depths:
                    retire = {cell for cell in cells if cell[0] + cell[1] >= d0}
                    _, r = flow_bellman(1, eps, top_depth, retire, rounds=rounds)
                    best = max(best, r)
    return best


def p2_all_subsets(D: Any = 4, seeds: Any = ((0, 1, 1), (1, 1, 1), (1, 2, 2))) -> Any:
    """Every nonempty binary retirement subset of the depth <= D cells at k = 1, both signs, each seed: max min-ratio over the seed's support, plus the two structural facts.

    Returns (best_ratio, structure_ok, runs).
    """
    cells = [(e, d - e) for d in range(1, D + 1) for e in range(d + 1)]
    n = len(cells)
    best, structure_ok, runs = Fraction(0), True, 0
    for eps in (+1, -1):
        for mask in range(1, 1 << n):
            retire = {cells[i] for i in range(n) if mask >> i & 1}
            for c in seeds:
                T, _ = flow_run(1, eps, D, retire, list(c))
                runs += 1
                if T[0] > c[0]:  # fact (1)
                    structure_ok = False
                if c[0] == 0 and sum(T) > sum(c):  # fact (2)
                    structure_ok = False
                ratios = [Fraction(T[a], c[a]) for a in range(3) if c[a] > 0]
                best = max(best, min(ratios))
    return best, structure_ok, runs


def r2_cheat_totals() -> Any:
    """Split-compliant vs retire-AND-continue totals at k = 1, retiring at (1,0) and (2,0), c = (0, 1, 1).

    Returns (T_split, T_cheat).
    """
    c = [0, 1, 1]
    retire = {(1, 0), (2, 0)}
    T_split, _ = flow_run(1, +1, 2, retire, c)
    # cheat variant: retired cells forward their FULL flow anyway
    phi = {(0, 0): list(c)}
    T_cheat = [0, 0, 0]
    for depth in (1, 2):
        for e in range(depth + 1):
            o = depth - e
            cur = [0, 0, 0]
            for d in range(3):
                v = 0
                if e > 0:
                    v += phi[(e - 1, o)][(2 * d) % 3]
                if o > 0 and avail(d, +1):
                    v += min(phi[(e, o - 1)][b] for b in odd_edges(d, 1, +1))
                cur[d] = v
            if (e, o) in retire:
                for d in range(3):
                    T_cheat[d] += cur[d]
            phi[(e, o)] = cur  # forwarded anyway
    return T_split, T_cheat


# --------------------------------------------------------------- main

L15_TABLE = [
    (2, (12, 3), Fraction(283, 1000)),
    (3, (14, 5), Fraction(3881, 10000)),
    (4, (14, 5), Fraction(1093, 2500)),
]

K2_BHI = Fraction(2**19, 3**4)
K2_D = 18
K2_CELLS = {(12, 0), (13, 1), (13, 2), (14, 3), (14, 4)}
K2_GAMMA = Fraction(3668, 10000)


# --------------------------------------- stored witness assets (leg 9)

ASSETS = Path(__file__).resolve().parent / 'assets'

# The statement table's certified exponents, digit-exact:
# k -> (trivial baseline gamma or None, windowed gamma).
TABLE_GAMMAS = {
    2: (Fraction(283, 1000), Fraction(917, 2500)),
    5: (Fraction(4641, 10000), Fraction(3077, 5000)),
    6: (Fraction(99, 200), Fraction(6317, 10000)),
    7: (Fraction(2561, 5000), Fraction(82, 125)),
    8: (Fraction(661, 1250), Fraction(84, 125)),
    9: (None, Fraction(6887, 10000)),
}
# Trivial-baseline sign coverage per the table's honesty notes.
TRIVIAL_SIGNS = {2: (+1, -1), 5: (+1, -1), 6: (+1, -1), 7: (+1, -1), 8: (+1,), 9: ()}


def load_witness(name: Any) -> Any:
    """Compute load witness."""
    with open(ASSETS / name) as fh:
        return json.load(fh)


def witness_shape(cert: Any) -> Any:
    """Shape, nondegeneracy, and retire-cell window/depth membership (c2_1 Definition 4) -- the flow-free half of the re-check."""
    k, eps, D = cert['k'], cert['eps'], cert['D']
    mod = 3**k
    blo, bhi = Fraction(*cert['blo']), Fraction(*cert['bhi'])
    retire = {tuple(cell) for cell in cert['retire']}
    c, r = list(cert['c']), Fraction(*cert['r'])
    gamma = Fraction(*cert['gamma'])
    p, q = gamma.numerator, gamma.denominator
    return (
        k >= 1
        and eps in (+1, -1)
        and D >= 1
        and len(c) == mod
        and all(v >= 0 for v in c)
        and any(c[a] > 0 for a in range(mod) if a % 3 != 0)
        and r > 1
        and bhi > 1
        and 0 < blo <= bhi
        and retire
        and all(1 <= e + o <= D and blo <= beta(e, o) <= bhi for e, o in retire)
        and 0 <= gamma <= 1
        and r.numerator**q * bhi.denominator**p >= bhi.numerator**p * r.denominator**q
    )


def witness_flow(cert: Any) -> Any:
    """The flow half of the re-check: one Definition G1 flow pass, then T_d >= r c_d on the support by exact cross-multiplication."""
    retire = {tuple(cell) for cell in cert['retire']}
    c, r = list(cert['c']), Fraction(*cert['r'])
    T, _ = flow_run(cert['k'], cert['eps'], cert['D'], retire, c)
    return all(
        T[a] * r.denominator >= r.numerator * c[a] for a in range(len(c)) if c[a] > 0
    )


def transport_of(cert: Any) -> Any:
    """The Corollary S relabel of a stored +1 witness: flip eps, negate c class-wise, keep every class-blind component."""
    mod = 3 ** cert['k']
    return {
        'k': cert['k'],
        'eps': -cert['eps'],
        'D': cert['D'],
        'blo': list(cert['blo']),
        'bhi': list(cert['bhi']),
        'retire': sorted(tuple(cell) for cell in cert['retire']),
        'c': [cert['c'][(-a) % mod] for a in range(mod)],
        'r': list(cert['r']),
        'gamma': list(cert['gamma']),
    }


def same_certificate(a: Any, b: Any) -> Any:
    """Certificate-field equality (provenance metadata ignored)."""
    keys = ('k', 'eps', 'D')
    return (
        all(a[key] == b[key] for key in keys)
        and Fraction(*a['blo']) == Fraction(*b['blo'])
        and Fraction(*a['bhi']) == Fraction(*b['bhi'])
        and sorted(tuple(cell) for cell in a['retire'])
        == sorted(tuple(cell) for cell in b['retire'])
        and list(a['c']) == list(b['c'])
        and Fraction(*a['r']) == Fraction(*b['r'])
        and Fraction(*a['gamma']) == Fraction(*b['gamma'])
    )


def main() -> Any:
    """Run the evidence verification suite."""
    arguments = evidence_parser(
        'Verify L58: Lemma A/B/C, the trivial-window regression '
        'against the L15 table, the fresh windowed k=2 row, level-1 '
        'emptiness under windows, and sign transport.'
    ).parse_args()
    quick = arguments.quick
    checker = Checker()

    # leg 1: Lemma A on true trees
    bound = 20_000 if quick else 200_000
    levels = (2,) if quick else (2, 5)
    for eps in (+1, -1):
        for k in levels:
            checker.check(
                f'Lemma A + partition identity on tree_eps(1), '
                f'eps={eps:+d}, k={k}, bound {bound}',
                check_lemma_a(eps, k, bound),
            )

    # leg 2: Lemma B residues
    checker.check(
        'Lemma B (i)-(ii) X-free residues >= 0, o <= 30, '
        'both signs; (ii) tight at eps=-1',
        check_lemma_b(),
    )
    checker.check(
        'Lemma B (iii) ingredients on the k=2 window cells: '
        'beta <= Bhi and s(o) <= s(D)',
        all(
            beta(e, o) <= K2_BHI and shift(o, -1) <= shift(K2_D, -1)
            for e, o in K2_CELLS
        ),
    )

    # leg 3: P1 regression against the L15 table
    rows = L15_TABLE[:1] if quick else L15_TABLE
    for k, (e, o), gamma in rows:
        b_eo = beta(e, o)
        cell = {(e, o)}
        for eps in (+1, -1):
            # flow == game index-by-index at every cell below the top
            c_seed = [0 if a % 3 == 0 else 1 for a in range(3**k)]
            _, F = flow_run(k, eps, e + o, cell, c_seed, keep_f=True)
            W = game_values(k, eps, e, o, c_seed)
            checker.check(
                f'P1: flow = game DP index-by-index, k={k}, '
                f'eps={eps:+d}, all cells up to ({e},{o})',
                all(F[cw] == W[cw] for cw in W),
            )
        # Bellman through the flow reproduces the L15 row
        results = {}
        for eps in (+1, -1):
            c, r = flow_bellman(k, eps, e + o, cell)
            results[eps] = (c, r)
            checker.check(
                f'P1: trivial-window Bellman certifies r > 1, k={k}, eps={eps:+d}',
                r > 1,
            )
        r_plus, r_minus = results[+1][1], results[-1][1]
        checker.check(f'P1: k={k} r bit-identical for both signs', r_plus == r_minus)
        checker.check(
            f'P1: k={k} table row gamma = {gamma} reproduced through '
            f'the flow engine (exact truncation + r^q >= beta^p)',
            gamma_truncation(r_plus, b_eo) == gamma
            and r_plus**gamma.denominator >= b_eo**gamma.numerator,
        )

    # leg 4: the windowed k = 2 row, fresh
    cells = set(window_cells(K2_BHI, K2_D))
    checker.check(
        'windowed k=2: window [Bhi/2, Bhi], Bhi = 2^19/3^4, D = 18 '
        'contains exactly the 5 expected cells',
        cells == K2_CELLS,
    )
    win = {}
    for eps in (+1, -1):
        c, r = flow_bellman(2, eps, K2_D, cells)
        win[eps] = (c, r)
        checker.check(f'windowed k=2: certificate r > 1, eps={eps:+d}', r > 1)
    r_plus, r_minus = win[+1][1], win[-1][1]
    c_plus, c_minus = win[+1][0], win[-1][0]
    checker.check('windowed k=2: r bit-identical for both signs', r_plus == r_minus)
    checker.check(
        'windowed k=2: weight vectors exactly N-related',
        all(c_minus[a] == c_plus[(-a) % 9] for a in range(9)),
    )
    checker.check(
        'windowed k=2: gamma truncation = 3668/10000 and exact r^2500 >= Bhi^917',
        gamma_truncation(r_plus, K2_BHI) == K2_GAMMA and r_plus**2500 >= K2_BHI**917,
    )
    checker.check(
        'windowed k=2: strict gain over the fixed row, 917/2500 > 283/1000',
        Fraction(917, 2500) > Fraction(283, 1000),
    )

    # leg 5: Lemma C on true trees, eps = +1 (see docstring on -1)
    # (bound 100000 even in quick mode: below X ~ 65000 the windowed
    # right-hand argument X/Bhi sees no unit-class element of
    # tree_+1(5) and every point would be vacuous)
    tree_bound = 100_000 if quick else 200_000
    c_triv, r_triv = flow_bellman(2, +1, 15, {(12, 3)})
    for base in (1, 5):
        ok, pts = check_lemma_c(+1, base, tree_bound, c_plus, r_plus, K2_BHI, K2_D)
        checker.check(
            f'Lemma C, windowed k=2 witness on tree_+1({base}) '
            f'({pts} non-vacuous points)',
            ok and pts > 0,
        )
        ok, pts = check_lemma_c(+1, base, tree_bound, c_triv, r_triv, beta(12, 3), 15)
        checker.check(
            f'Lemma C, trivial k=2 witness on tree_+1({base}) '
            f'({pts} non-vacuous points)',
            ok and pts > 0,
        )

    # leg 6: P2 -- level 1 stays empty
    checker.check(
        'P2: threshold-policy family over all width-2 windows, '
        'tops e+o <= 6, both signs, certifies nothing',
        p2_threshold_family() <= 1,
    )
    d_sub = 3 if quick else 4
    best, structure_ok, runs = p2_all_subsets(D=d_sub)
    checker.check(
        f'P2: ALL binary retirement subsets at D = {d_sub}, both '
        f'signs, 3 seeds ({runs} runs): min-ratio never exceeds 1',
        best <= 1,
    )
    checker.check(
        'P2: structural facts hold in every run (T_0 <= c_0; mass '
        'conserved when c_0 = 0)',
        structure_ok,
    )

    # leg 7: Corollary S transport of the windowed k = 2 witness
    n_c = [c_plus[(-a) % 9] for a in range(9)]
    T_m, _ = flow_run(2, -1, K2_D, cells, n_c)
    T_p, _ = flow_run(2, +1, K2_D, cells, c_plus)
    checker.check(
        'Corollary S: transported +1 witness is a -1 certificate at '
        'the same r (T_d >= r c_d on the support)',
        all(
            T_m[a] * r_plus.denominator >= r_plus.numerator * n_c[a]
            for a in range(9)
            if n_c[a] > 0
        ),
    )
    checker.check(
        'Corollary S: retired totals transport exactly, T^-_d = T^+_{-d}',
        all(T_m[a] == T_p[(-a) % 9] for a in range(9)),
    )

    # leg 8: Remark R2 -- the split constraint is load-bearing
    T_split, T_cheat = r2_cheat_totals()
    checker.check(
        'R2: split-compliant flow retires exactly T = c (ratio 1, no certificate)',
        T_split == [0, 1, 1],
    )
    checker.check(
        'R2: the retire-AND-continue cheat would fake T = 2c (ratio 2, refuted by P2)',
        T_cheat == [0, 2, 2],
    )

    # leg 9: the stored witness assets behind the statement table
    flow_levels = {5} if quick else set(TABLE_GAMMAS)
    for k in sorted(TABLE_GAMMAS):
        triv_gamma, win_gamma = TABLE_GAMMAS[k]
        run_flow = k in flow_levels
        mode = 'flow-verified' if run_flow else 'shape-checked'
        witnesses = {}
        for eps, tag in ((+1, 'p1'), (-1, 'm1')):
            for kind in ('win', 'trivial', 'transport'):
                name = f'k{k}_{tag}_{kind}.json'
                if (ASSETS / name).exists():
                    witnesses[(eps, kind)] = load_witness(name)
        checker.check(
            f'assets: k={k} witness coverage matches the table notes',
            (+1, 'win') in witnesses
            and ((-1, 'win') in witnesses or (-1, 'transport') in witnesses)
            and all((eps, 'trivial') in witnesses for eps in TRIVIAL_SIGNS[k])
            and not any(
                (eps, 'trivial') in witnesses
                for eps in (+1, -1)
                if eps not in TRIVIAL_SIGNS[k]
            ),
        )
        checker.check(
            f'assets: k={k} witness gammas pinned digit-exact to the table',
            all(
                Fraction(*w['gamma'])
                == (triv_gamma if kind == 'trivial' else win_gamma)
                for (_, kind), w in witnesses.items()
            ),
        )
        if (-1, 'transport') in witnesses:
            checker.check(
                f'assets: k={k} m1_transport is the Corollary S relabel of p1_win',
                same_certificate(
                    witnesses[(-1, 'transport')], transport_of(witnesses[(+1, 'win')])
                ),
            )
        checker.check(
            f'assets: k={k} witnesses re-checked from scratch ({mode})',
            all(witness_shape(w) for w in witnesses.values())
            and (not run_flow or all(witness_flow(w) for w in witnesses.values())),
        )

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
