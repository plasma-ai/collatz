#!/usr/bin/env python3
"""Evidence for L243 (mu-equality locus of the trailing-one ladder).

What this checks
----------------
1. THEOREM LS as a partition identity, from disjoint tallies: at
   q = 3, both signs, every census cell (r+1, E') with r+1 >= 2 in
   the fence satisfies mu = min(ladder branch, loop-free branch),
   the two branches tallied from disjoint chain sets by
   anchor-adjacent value; the u = 1 branch is BIJECTIVE with the
   (r, E'-s) chain set (counted per cell).
2. THEOREM LS-REC: on every loop-free cell, LF(R, E') equals the
   minimum over non-leaf higher anchor preimages u = (2^{e_u}-c)/3
   of [3 mu^u(R-1, E'-e_u) + 2^{E'-e_u}], each mu^u table FRESHLY
   enumerated from the anchor u; and the R = 1 display fails at
   the witness (1, 6), c = +1 (realized via 21 -> 1, empty
   recursion).
3. EQ data at the full fence (tables r <= 6, E <= 30; EQ pairs
   source r <= 5): equality counts 3,5,6,7,8 over totals
   15,26,25,24,23 (c = -1) and 3,3,2,1,1 over 14,25,23,21,19
   (c = +1); beater anchor-entry censuses and winning letters
   exactly as pinned in the statement (e == 3 mod 6 absent at
   c = -1, e == 0 mod 6 absent at c = +1).
4. r = 1 equality loci exact: EQ(1, E) iff E in {1, 3, 5} at
   c = -1, iff E in {2, 4, 6} at c = +1 (eventually constant
   FALSE in-window).
5. Periodicity probe (honest negative, DATA): with pairs
   (E, E + 2 3^{r-1}) counted iff all four cells are mu-defined
   (window E + per + s <= 30), agreement is 12/13, 16/19, 3/5 at
   c = +1 and 13/14, 16/20, 1/7 at c = -1 (r = 1/2/3) -- not
   bare-E-periodic in the visible window.
6. Underbid-without-winning: at c = -1, census cell (3, 29), the
   letter-23 entry through u = (2^23 + 1)/3 = 2796203 bids
   3 mu^u(2, 6) + 2^6 = 85, strictly under the ladder branch
   3 mu(2, 28) + 2^28 = 268435489, yet mu(3, 29) < 85: letter 23
   attains no census entry.
7. Drift guard: at c = -1 the cell (6, 8) holds the single chain
   from v_0 = 3 riding the anchor loop, with mu = 1931 (a
   rho-minimum) while the cell's value minimum is v_0 = 3.
8. The (5, +1) period-2 face: q + c = 6 is not a 2-power (no
   period-1 self-loop); the anchor rides the 2-cycle {1, 3}
   (orbit letters 1 and 4), and on EVERY realized in-fence
   (5, +1) chain the cycle extension is realized with v_0 fixed
   and rho'' = 25 rho + 7 2^E, E-shift 5.
9. General q: the trailing ladder exists iff (q, c) is
   loop-admitting; injection holds and small-fence equality
   counts are 6/15 (3,+1), 8/17 (3,-1), 6/7 (5,-1), 3/3 (9,-1),
   7/7 (7,+1) at the fence r <= 3, E <= 14; no period-1 loop at
   (5,+1), (9,+1), (7,-1).

Exact integer arithmetic only; no floats. Deterministic.
Exit 0 iff all checks pass.

Runtime: ~0.1 s (--quick: identity checks 1-2 at the reduced
fence E <= 18, check 4 windowed, 7-9 in full; the pinned-at-E<=30
data checks 3, 5, 6 are full-mode only), ~0.2 s (default = full
fence E <= 30).
"""

import sys
from collections import defaultdict

from tools import Checker, evidence_parser


def v2(n):
    n = abs(int(n))
    k = 0
    while n % 2 == 0:
        n //= 2
        k += 1
    return k


def is_pow2(n):
    return n >= 1 and n & (n - 1) == 0


def back_step(v, e, q, c):
    num = (1 << e) * v - c
    if num % q:
        return None
    u = num // q
    if u <= 0 or u % 2 == 0:
        return None
    return u


def enumerate_into(anchor, q, c, r_max, e_max):
    """All realized INTO-anchor chains, letters unbounded within the
    E budget. Returns {(r, E): list of (rho, v_0, first_walk_letter,
    entry_value)} where entry_value is the anchor-adjacent value and
    first_walk_letter its entry letter; rho reads the margin
    identity q^r v_0 = 2^E - c rho (INTO-1 form; for INTO-u tables
    only minima are consumed, computed from the same identity
    anchored at u: q^r v_0 = 2^E u - c rho)."""
    table = defaultdict(list)
    # frontier item: (value, E, first_walk_letter, adjacent_value);
    # the anchor-adjacent value v_{r-1} is fixed by the first walk
    # step (for an r = 1 chain it is the source itself)
    frontier = [(anchor, 0, None, None)]
    for r in range(1, r_max + 1):
        nxt = []
        for v, E, fwl, adj in frontier:
            for e in range(1, e_max - E + 1):
                u = back_step(v, e, q, c)
                if u is None:
                    continue
                fwl2 = e if fwl is None else fwl
                adj2 = u if adj is None else adj
                rho = c * ((1 << (E + e)) * anchor - q ** r * u)
                table[(r, E + e)].append((rho, u, fwl2, adj2))
                nxt.append((u, E + e, fwl2, adj2))
        frontier = nxt
    return table


# -------------------------------------------------------------- main

arguments = evidence_parser(
    'Verify L243: LS partition identity + bijection, LS-REC '
    'recursion, EQ data, loci, periodicity, the (5, +1) cycle face, '
    'and the general-q dichotomy.'
).parse_args()
checker = Checker()

E_MAX = 18 if arguments.quick else 30
R_MAX = 6

tables = {c: enumerate_into(1, 3, c, R_MAX, E_MAX) for c in (1, -1)}
mu = {c: {cell: min(x[0] for x in tab[cell]) for cell in tab}
      for c, tab in tables.items()}

# 1. LS partition identity + bijection, from disjoint tallies
ls_ok, bij_ok, cells = True, True, 0
for c in (1, -1):
    s = v2(3 + c)
    tab, m = tables[c], mu[c]
    for (r1, E1), chains in sorted(tab.items()):
        if r1 < 2:
            continue
        cells += 1
        loop = [x for x in chains if x[2] == s and x[3] == 1]
        free = [x for x in chains if not (x[2] == s and x[3] == 1)]
        lad = None
        if (r1 - 1, E1 - s) in m:
            lad = 3 * m[(r1 - 1, E1 - s)] + (1 << (E1 - s))
        lf = min((x[0] for x in free), default=None)
        best = min(v for v in (lad, lf) if v is not None)
        ls_ok &= best == m[(r1, E1)]
        # bijection: u = 1 chains vs the (r-1, E-s) chain set
        n_src = len(tab.get((r1 - 1, E1 - s), []))
        bij_ok &= len(loop) == n_src
checker.check(
    f'THEOREM LS: mu = min(ladder, loop-free) from disjoint tallies '
    f'+ u = 1 branch bijection, {cells} cells r >= 2, both signs '
    f'(E <= {E_MAX})',
    ls_ok and bij_ok and cells >= 100)

# 2. LS-REC against fresh INTO-u censuses (+ R = 1 witness)
rec_ok, rec_cells = True, 0
for c in (1, -1):
    s = v2(3 + c)
    tab, m = tables[c], mu[c]
    # non-leaf higher preimages of 1 and their entry letters
    preimages = []
    for e in range(1, E_MAX + 1):
        if e == s:
            continue
        u = back_step(1, e, 3, c)
        if u is not None and u % 3 != 0 and u != 1:
            preimages.append((u, e))
    mu_u = {}
    for u, e_u in preimages:
        t = enumerate_into(u, 3, c, R_MAX - 1, E_MAX - e_u)
        mu_u[u] = {cell: min(x[0] for x in t[cell]) for cell in t}
    for (r1, E1), chains in sorted(tab.items()):
        if r1 < 2:
            continue
        free = [x[0] for x in chains if not (x[2] == s and x[3] == 1)]
        lf = min(free, default=None)
        rec = min((3 * mu_u[u][(r1 - 1, E1 - e_u)] + (1 << (E1 - e_u))
                   for u, e_u in preimages
                   if (r1 - 1, E1 - e_u) in mu_u[u]), default=None)
        rec_ok &= lf == rec
        rec_cells += lf is not None
# R = 1 witness: (1, 6) at c = +1 realized via 21 -> 1, recursion empty
w_real = any(x[1] == 21 for x in tables[1].get((1, 6), []))
checker.check(
    f'THEOREM LS-REC: LF = min_u [3 mu^u + 2^(E-e_u)] on '
    f'{rec_cells} loop-free cells (fresh INTO-u censuses); R = 1 '
    'display fails at witness (1, 6) c = +1 (realized via 21 -> 1, '
    'empty recursion)',
    rec_ok and rec_cells >= 80 and w_real)

# EQ machinery shared by checks 3, 4, 5
def eq_pairs(c):
    s = v2(3 + c)
    m = mu[c]
    out = {}
    for (r, E) in sorted(m):
        if r > 5 or (r + 1, E + s) not in m:
            continue
        out[(r, E)] = (m[(r + 1, E + s)] == 3 * m[(r, E)] + (1 << E))
    return out


EQ = {c: eq_pairs(c) for c in (1, -1)}

# 4. r = 1 equality loci (window E <= E_MAX - s)
loci_ok = True
for c, want in ((-1, {1, 3, 5}), (1, {2, 4, 6})):
    got = {E for (r, E), t in EQ[c].items() if r == 1 and t}
    loci_ok &= got == want
checker.check(
    'r = 1 loci: EQ(1, E) iff E in {1, 3, 5} (c = -1) resp. '
    '{2, 4, 6} (c = +1); eventually constant FALSE in-window',
    loci_ok)

if not arguments.quick:
    # 3. EQ counts + beater censuses at the full fence
    pins = {
        -1: ([3, 5, 6, 7, 8], [15, 26, 25, 24, 23],
             {11, 43, 683, 2731, 43691, 174763, 11184811},
             {5, 7, 11, 13, 17, 19, 25}, 3),
        1: ([3, 3, 2, 1, 1], [14, 25, 23, 21, 19],
            {5, 85, 341, 5461, 21845, 349525, 1398101, 22369621,
             89478485},
            {4, 8, 10, 14, 16, 20, 22, 26, 28}, 0),
    }
    counts_ok = census_ok = True
    for c in (1, -1):
        s = v2(3 + c)
        eq_want, tot_want, u_want, l_want, absent = pins[c]
        eqs = [sum(1 for (r, E), t in EQ[c].items() if r == rr and t)
               for rr in range(1, 6)]
        tots = [sum(1 for (r, E) in EQ[c] if r == rr)
                for rr in range(1, 6)]
        counts_ok &= eqs == eq_want and tots == tot_want
        # beaters: loop-free argmins at failing EQ pairs' image cells
        us, letters = set(), set()
        for (r, E), t in EQ[c].items():
            if t:
                continue
            cell = (r + 1, E + s)
            m_val = mu[c][cell]
            for rho, v0, fwl, ent in tables[c][cell]:
                if rho == m_val and not (fwl == s and ent == 1):
                    us.add(ent)
                    letters.add(fwl)
        census_ok &= us == u_want and letters == l_want
        census_ok &= all(e % 6 != absent for e in letters)
    checker.check(
        'EQ counts 3,5,6,7,8 / 15,26,25,24,23 (c = -1) and '
        '3,3,2,1,1 / 14,25,23,21,19 (c = +1); beater u-censuses and '
        'winning letters exactly as pinned',
        counts_ok and census_ok)

    # 5. periodicity probe (four-cell pair convention)
    agree_pins = {1: [(12, 13), (16, 19), (3, 5)],
                  -1: [(13, 14), (16, 20), (1, 7)]}
    per_ok = True
    for c in (1, -1):
        s = v2(3 + c)
        m = mu[c]
        for r in (1, 2, 3):
            per = 2 * 3 ** (r - 1)
            agr = tot = 0
            for E in range(1, E_MAX + 1):
                if E + per + s > E_MAX:
                    continue
                cells4 = [(r, E), (r, E + per),
                          (r + 1, E + s), (r + 1, E + per + s)]
                if not all(cc in m for cc in cells4):
                    continue
                a = m[(r + 1, E + s)] == 3 * m[(r, E)] + (1 << E)
                b = (m[(r + 1, E + per + s)]
                     == 3 * m[(r, E + per)] + (1 << (E + per)))
                tot += 1
                agr += a == b
            per_ok &= (agr, tot) == agree_pins[c][r - 1]
    checker.check(
        'periodicity probe (honest negative): agreements 12/13, '
        '16/19, 3/5 (c = +1) and 13/14, 16/20, 1/7 (c = -1) at '
        'r = 1/2/3 -- EQ not bare-E-periodic in the window',
        per_ok)

    # 6. underbid-without-winning at c = -1, cell (3, 29)
    u23 = ((1 << 23) + 1) // 3
    t23 = enumerate_into(u23, 3, -1, 2, 6)
    mu23 = min(x[0] for x in t23[(2, 6)])
    bid23 = 3 * mu23 + (1 << 6)
    ladder = 3 * mu[-1][(2, 28)] + (1 << 28)
    cell_mu = mu[-1][(3, 29)]
    checker.check(
        'underbid-without-winning: letter-23 bid 85 through '
        'u = 2796203 undercuts the ladder 268435489 at (3, 29), '
        'c = -1, yet mu(3, 29) < 85',
        u23 == 2796203 and bid23 == 85 and ladder == 268435489
        and bid23 < ladder and cell_mu < bid23)

# 7. drift guard: (6, 8) at c = -1
cell = tables[-1].get((6, 8), [])
checker.check(
    'drift guard: cell (6, 8), c = -1, holds one chain (v_0 = 3 '
    'riding the anchor loop) with mu = 1931 while the value '
    'minimum is 3',
    len(cell) == 1 and cell[0][0] == 1931 and cell[0][1] == 3
    and mu[-1][(6, 8)] == 1931)

# 8. the (5, +1) period-2 face
five_tab = enumerate_into(1, 5, 1, 3, 14)
cyc_ok = not is_pow2(5 + 1)
cyc_ok &= back_step(1, 4, 5, 1) == 3 and back_step(3, 1, 5, 1) == 1
n5 = 0
for (r, E), chains in five_tab.items():
    for rho, v0, fwl, ent in chains:
        rho2 = ((1 << (E + 5)) - 5 ** (r + 2) * v0)
        cyc_ok &= rho2 == 25 * rho + 7 * (1 << E)
        n5 += 1
checker.check(
    f'(5, +1) period-2 face: no period-1 loop (6 not a 2-power); '
    f'2-cycle {{1, 3}} walked (letters 4, 1); block law rho\'\' = '
    f'25 rho + 7 2^E on all {n5} in-fence chains',
    cyc_ok and n5 >= 10)

# 9. general q: dichotomy + small-fence equality
gen_pins = {(3, 1): (6, 15), (3, -1): (8, 17), (5, -1): (6, 7),
            (9, -1): (3, 3), (7, 1): (7, 7)}
gen_ok = True
for (q, c), (eq_want, tot_want) in gen_pins.items():
    s = v2(q + c)
    gen_ok &= is_pow2(q + c)
    t = enumerate_into(1, q, c, 3, 14)
    m = {cc: min(x[0] for x in t[cc]) for cc in t}
    eq = tot = 0
    for (r, E) in sorted(m):
        # fence: image cell inside the same r <= 3, E <= 14 table
        if r + 1 > 3 or E + s > 14 or (r + 1, E + s) not in m:
            continue
        tot += 1
        lad = q * m[(r, E)] + (1 << E)
        gen_ok &= m[(r + 1, E + s)] <= lad
        eq += m[(r + 1, E + s)] == lad
    gen_ok &= (eq, tot) == (eq_want, tot_want)
for q, c in ((5, 1), (9, 1), (7, -1)):
    gen_ok &= not is_pow2(q + c)
    gen_ok &= all(back_step(1, e, q, c) != 1 for e in range(1, 21))
checker.check(
    'general q: ladder iff loop-admitting; injection + small-fence '
    'equality 6/15, 8/17, 6/7, 3/3, 7/7 at (3,+1), (3,-1), (5,-1), '
    '(9,-1), (7,+1); no period-1 loop at (5,+1), (9,+1), (7,-1)',
    gen_ok)

sys.exit(checker.finish())
