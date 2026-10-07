#!/usr/bin/env python3
"""Evidence for L257 (f3 bar verdict: the C2'b shift identity has no
pole slot and is never consumed at fixed integers).

What this checks
----------------
1. Window population, corrected scope implemented directly: 130
   full-window cells (r = 2: E <= 40, r = 3: E <= 30, r = 4:
   E <= 45, r = 5: E <= 16, r = 6: E <= 14) carrying 6609 realized
   chains, plus the three shifted r = 5 aggregate-only cells
   E in {86, 87, 88} carrying 80583 realized chains
   (12771/12834, 13391/13453, 14035/14099 at c = +1/-1 per cell);
   total 87192. Member <=> realized holds CELL-EXACTLY on all 133
   cells and the strict-sense blocked count is 0 (Lemma F3-M).
2. The six per-chain integrity flags on the 6609 full-window
   chains (the corrected scope): forward full-extraction replay,
   margin identity 2^E - 3^r v_0 = c*rho, rho odd, realized =>
   member, parity bit c = (-1)^{e_last} (F3-P), non-membership at
   -c (no word realized at both signs).
3. Published-anchor citation checks: mu_+(2,10) = 7 / mu_-(2,10) =
   11; bar classes mu_-(r, r) = 3^r - 2^r = 19/65/211/665 at
   r = 3..6; the r <= 5 non-bar census (179/635/601/2161/2621/4999
   with minimal words); the r = 6 census (1931/6995/8887/17045/
   20239 with words and v_0 = 3/11/15/29/39).
4. Shift-identity cross-check (evaluator consistency with the
   cited theorem, NOT a re-proof): mu_c(r, E) =
   mu_{-c}(r, E + 3^{r-1}) exact on all 127 realized in-window
   cell reads; 18 partner-only cells (transport one-directional).
5. f3-a: flip exhibit MA(+1; (2,8)) TRUE (rho = 7, chain
   113 -> 85 -> 1) / MA(-1; (2,8)) FALSE; 230 attaining
   (word, sign) reads, in-window minimizers UNIQUE, every read a
   flip with the true side's sign = the F3-P parity bit.
6. f3-b: SPA == MA on all 10154 in-window (word, sign) evaluations
   with in-window shifted partners, zero mismatches.
7. f3-c: on all 111 both-realized cells the two minima lie in the
   forced distinct C2'a residue classes +-2^E (mod 3^r); the F3-T
   reconstruction mu_c = M~(r, E; c) and DEF_c = signed-system
   reachability EXACT on all 260 (cell, sign) full-window reads.
8. f3-d: witness exhibit W_+(2,10) = 113 word (2,8) vs W_-(2,10) =
   115 word (3,7); selector bit sign(2^E - 3^r W_c) = c on all 236
   realized witnesses; F3-W pairing distinctness (v_0 differs,
   letter sums differ, 4-vs-2 obstruction) on all 127 pairs.
9. f3-e: flip exhibit RB(+-1; (2,8)); down-shift (S.3-sense)
   blocked inventory 6094 on the full-window cells, first instance
   the (2,2,-1) word (1,1); strict-sense blocked EMPTY (check 1).
10. Cross-lane count reproduction: the independent evaluator
    reproduces the C2'b lane's executed blocked-population count
    exactly — 2573 = 18/292/2263 at r = 2/3/4 (partner-exponent
    caps 40/40/45, base E >= r, e_last <= delta_3(r)).
11. f3-f: self-loops at v = 1 with loop letters v_2(3 + c) = 2/1;
    append law rho' = 3*rho + 2^E exact with realization preserved
    on all 6588 full-window chains at r <= 5.
12. f3-g: ladder bracket evaluated exactly; named both-defined
    flip at (2, 6) (LAD(-1) = [169 = 3*35 + 64] TRUE, LAD(+1) =
    [47 != 121] FALSE); 14 both-defined flips in-window, all
    L(+1) = FALSE / L(-1) = TRUE; the six observed -1-side census
    ladder instances reproduce (citation check of observed-grade
    data, no reliance on the unproved law).
13. f3-h: definedness flip DEF(-1; 2, 2) TRUE (word (1,1), chain
    1 -> 1 -> 1) vs DEF(+1; 2, 2) FALSE; the labeled tables are
    NOT mutual E-translates ((2,2,-1) => (2,5,+1) up-transport
    with witness word (1,4), while (2,6,+1) realized and (2,3,-1)
    not); conjugation value-exactness spot check.
14. Mechanical gate: independent T-window evaluator vs the
    canonical evaluator (marf, runtime import from L167's evidence
    home — cited, never copied) on 144 windows.

Exact integer arithmetic only; no floats. Deterministic.
Exit 0 iff all checks pass.

Runtime: ~7 s (--quick == full; the window fences are the
statement's fences and run whole in both modes).
"""

import os
import sys

from tools import Checker, evidence_parser
from tools.core.dyadic import v2

HERE = os.path.dirname(os.path.abspath(__file__))
MATH_ROOT = os.path.abspath(os.path.join(HERE, *(['..'] * 5)))
L167_UTIL = os.path.join(MATH_ROOT, 'g0_cycles',
                         'L167_marf_no_decrease_certificate',
                         'evidence', 'util')

WIN = {2: range(2, 41), 3: range(3, 31), 4: range(4, 46),
       5: range(5, 17), 6: range(6, 15)}
R5_SHIFT_BASES = (5, 6, 7)
DELTA = {r: 3 ** (r - 1) for r in (1, 2, 3, 4, 5, 6)}
BIG_W = 1 << 160


def syr_step(c, v):
    assert v % 2 != 0
    t = 3 * v + c
    e = v2(t)
    return t >> e, e


def rho_of_letters(letters):
    r = len(letters)
    rho, e_prefix = 0, 0
    for i in range(r):
        rho += 3 ** (r - 1 - i) * (1 << e_prefix)
        e_prefix += letters[i]
    return rho


def backward_walk(c, letters):
    """INTO-1 realization test: backward walk from v_r = 1; value
    list if integral at every step, else None. Positivity/oddness
    asserted fail-loud (automatic for INTO-1 chains at q = 3)."""
    v = 1
    vals = [1]
    for e in reversed(letters):
        y = (v << e) - c
        if y % 3 != 0:
            return None
        v = y // 3
        assert v >= 1 and v % 2 == 1
        vals.append(v)
    vals.reverse()
    return vals


def signed_backward_walk(target, letters):
    """F3-T invariant evaluator: the ONE (3, +1) system over signed
    odds, backward from the fixed point target in {+1, -1}."""
    w = target
    vals = [w]
    for e in reversed(letters):
        y = (w << e) - 1
        if y % 3 != 0:
            return None
        w = y // 3
        assert w % 2 != 0 and w != 0
        vals.append(w)
    vals.reverse()
    return vals


def words_of_class(r, E):
    """All length-r words with letter sum E (letters >= 1), with rho
    computed incrementally; deterministic order."""
    if E < r:
        return
    if r == 1:
        yield (E,), 1
        return

    def rec(prefix, used, rho, three_pow, i):
        if i == r - 1:
            e_last = E - used
            if e_last >= 1:
                yield tuple(prefix) + (e_last,), rho + (1 << used)
            return
        for e in range(1, E - used - (r - 1 - i) + 1):
            prefix.append(e)
            yield from rec(prefix, used + e,
                           rho + three_pow * (1 << used),
                           three_pow // 3, i + 1)
            prefix.pop()

    yield from rec([], 0, 0, 3 ** (r - 1), 0)


def main():
    evidence_parser('L257: f3 bar verdict (lemmas F3-P/M/T/W + '
                    'eight named classes; the C2\'b shift identity '
                    'is never consumed)').parse_args()
    checker = Checker()

    # -- window analysis (one enumeration pass per cell) ---------------------
    integ = dict(replay=True, margin=True, odd=True, c2a=True,
                 parity=True, nonmem=True, inv_conj=True)
    tab = {}
    win_cells = []
    cell_exact_mr = True     # member <=> realized, per cell
    n_strict_blocked = 0
    n_win_realized = 0
    agg_realized = {}

    def analyze_cell(r, E, full):
        nonlocal cell_exact_mr, n_strict_blocked, n_win_realized
        mod = 3 ** r
        pw = pow(2, E, mod)
        targets = {1: pw % mod, -1: (-pw) % mod}
        cell = {c: dict(mu=None, wit=None, v0=None, members=0,
                        realized=0, s3=0, first_s3=None, words=set())
                for c in (1, -1)}
        inv = {t: dict(mu=None, reach=False) for t in (1, -1)}
        for w, rho in words_of_class(r, E):
            rmod = rho % mod
            for c in (1, -1):
                is_member = rmod == targets[c]
                vals = backward_walk(c, w)
                if is_member:
                    cell[c]['members'] += 1
                    if vals is None:
                        n_strict_blocked += 1
                        cell_exact_mr = False
                elif vals is not None:
                    cell_exact_mr = False
                if vals is None:
                    continue
                cell[c]['realized'] += 1
                if full:
                    n_win_realized += 1
                    cell[c]['words'].add(w)
                if w[-1] <= DELTA[r]:
                    cell[c]['s3'] += 1
                    if cell[c]['first_s3'] is None:
                        cell[c]['first_s3'] = w
                if cell[c]['mu'] is None or rho < cell[c]['mu']:
                    cell[c]['mu'] = rho
                    cell[c]['wit'] = w
                    cell[c]['v0'] = vals[0]
                if full:
                    integ['margin'] &= ((1 << E) - 3 ** r * vals[0]
                                        == c * rho)
                    v = vals[0]
                    letters = []
                    for _ in range(r):
                        v, e = syr_step(c, v)
                        letters.append(e)
                    integ['replay'] &= tuple(letters) == w and v == 1
                    integ['odd'] &= rho % 2 == 1
                    integ['c2a'] &= is_member
                    integ['parity'] &= (1 if w[-1] % 2 == 0
                                        else -1) == c
                    integ['nonmem'] &= ((1 << E) + c * rho) % mod != 0
            if full:
                for t in (1, -1):
                    if signed_backward_walk(t, w) is not None:
                        inv[t]['reach'] = True
                        if inv[t]['mu'] is None or rho < inv[t]['mu']:
                            inv[t]['mu'] = rho
        if full:
            for c in (1, -1):
                integ['inv_conj'] &= inv[c]['mu'] == cell[c]['mu']
                integ['inv_conj'] &= inv[c]['reach'] == (
                    cell[c]['mu'] is not None)
        return cell

    for r in sorted(WIN):
        for E in WIN[r]:
            tab[(r, E)] = analyze_cell(r, E, full=True)
            win_cells.append((r, E))
    for E in R5_SHIFT_BASES:
        cell = analyze_cell(5, E + DELTA[5], full=False)
        tab[(5, E + DELTA[5])] = cell
        agg_realized[E + DELTA[5]] = (cell[1]['realized'],
                                      cell[-1]['realized'])

    def mu_of(r, E, c):
        cell = tab.get((r, E))
        return None if cell is None else cell[c]['mu']

    def wit_of(r, E, c):
        cell = tab.get((r, E))
        return ((None, None) if cell is None
                else (cell[c]['wit'], cell[c]['v0']))

    n_agg = sum(a + b for (a, b) in agg_realized.values())

    # -- 1. population + F3-M cell-exact bracket -----------------------------
    checker.check(f'window population, corrected scope: '
                  f'{len(win_cells)} full-window cells == 130 with '
                  f'{n_win_realized} realized chains == 6609; three '
                  f'shifted r = 5 aggregate-only cells with '
                  f'{n_agg} == 80583 realized chains, per-cell '
                  f'splits (+1/-1) 12771/12834, 13391/13453, '
                  f'14035/14099; total 87192',
                  len(win_cells) == 130 and n_win_realized == 6609
                  and n_agg == 80583
                  and agg_realized[86] == (12771, 12834)
                  and agg_realized[87] == (13391, 13453)
                  and agg_realized[88] == (14035, 14099)
                  and n_win_realized + n_agg == 87192)
    checker.check('Lemma F3-M bracket, cell-exact on all 133 cells '
                  '(130 full-window + 3 aggregate): member <=> '
                  'realized at every (cell, sign); strict-sense '
                  'blocked count == 0 — membership at full '
                  'congruence depth IS realization',
                  cell_exact_mr and n_strict_blocked == 0
                  and len(tab) == 133)

    # -- 2. six per-chain integrity flags (corrected scope: the 6609) --------
    checker.check('six per-chain integrity flags on the 6609 '
                  'full-window chains (the corrected scope; on the '
                  '80583 aggregate-cell chains the same facts hold '
                  'as theorems F3-P/F3-M/M0): forward replay, '
                  'margin identity 2^E - 3^r v_0 = c*rho, rho odd, '
                  'realized => member, parity bit c = '
                  '(-1)^{e_last}, non-membership at -c (no word '
                  'realized at both signs)',
                  all(integ[k] for k in ('replay', 'margin', 'odd',
                                         'c2a', 'parity', 'nonmem')))

    # -- 3. published-anchor citation checks ---------------------------------
    checker.check('anchor: mu_+(2,10) = 7 and mu_-(2,10) = 11 (the '
                  'sign-variance pair of the C2\'b pages)',
                  mu_of(2, 10, 1) == 7 and mu_of(2, 10, -1) == 11)
    checker.check('anchor: bar classes (r, r, -1) for r in '
                  '{3,4,5,6}: mu_- = bar_3(r) = 19/65/211/665',
                  all(mu_of(r, r, -1) == 3 ** r - 2 ** r
                      for r in (3, 4, 5, 6)))
    census_r5 = {(4, 6): (179, (3, 1, 1, 1)),
                 (4, 8): (635, (5, 1, 1, 1)),
                 (5, 7): (601, (3, 1, 1, 1, 1)),
                 (5, 9): (2161, (5, 1, 1, 1, 1)),
                 (5, 10): (2621, (2, 5, 1, 1, 1)),
                 (5, 11): (4999, (1, 7, 1, 1, 1))}
    checker.check('anchor: the r <= 5 non-bar census, all six '
                  'classes: mu_- = 179/635/601/2161/2621/4999 with '
                  'the pages\' minimal INTO-1 ORBIT words',
                  all(mu_of(r, E, -1) == mu_pin
                      and tab[(r, E)][-1]['wit'] == w_pin
                      for (r, E), (mu_pin, w_pin)
                      in census_r5.items()))
    census_r6 = {(6, 8): (1931, (3, 1, 1, 1, 1, 1), 3),
                 (6, 10): (6995, (5, 1, 1, 1, 1, 1), 11),
                 (6, 11): (8887, (2, 5, 1, 1, 1, 1), 15),
                 (6, 12): (17045, (1, 7, 1, 1, 1, 1), 29),
                 (6, 13): (20239, (2, 1, 7, 1, 1, 1), 39)}
    checker.check('anchor: the r = 6 census, all five classes: '
                  'mu_- = 1931/6995/8887/17045/20239, words and '
                  'v_0 = 3/11/15/29/39',
                  all(tab[(r, E)][-1]['mu'] == mu_pin
                      and tab[(r, E)][-1]['wit'] == w_pin
                      and tab[(r, E)][-1]['v0'] == v0_pin
                      for (r, E), (mu_pin, w_pin, v0_pin)
                      in census_r6.items()))

    # -- 4. shift-identity cross-check ---------------------------------------
    shift_reads, shift_ok, one_way = 0, True, 0
    for (r, E) in sorted(tab):
        if (r, E + DELTA[r]) not in tab:
            continue
        for c in (1, -1):
            mu_here = mu_of(r, E, c)
            mu_there = mu_of(r, E + DELTA[r], -c)
            if mu_here is not None:
                shift_reads += 1
                shift_ok = shift_ok and mu_there == mu_here
            elif mu_there is not None:
                one_way += 1
    checker.check(f'shift identity cross-check (evaluator '
                  f'consistency with the cited theorem, NOT a '
                  f're-proof): mu_c(r, E) = mu_{{-c}}(r, E + '
                  f'3^{{r-1}}) exact on {shift_reads} == 127 '
                  f'realized in-window cell reads; {one_way} == 18 '
                  f'partner-only cells (transport is '
                  f'one-directional, up only)',
                  shift_ok and shift_reads == 127 and one_way == 18)

    # -- 5. f3-a min-attainment ----------------------------------------------
    w_ex = (2, 8)
    rho_ex = rho_of_letters(w_ex)
    checker.check('f3-a flip exhibit: MA(+1; (2,8)) TRUE (rho = 7 '
                  '= mu_+(2,10), chain 113 -> 85 -> 1) and '
                  'MA(-1; (2,8)) FALSE (e_last = 8 even: the F3-P '
                  'parity bit denies realization at c = -1)',
                  backward_walk(1, w_ex) is not None
                  and backward_walk(1, w_ex)[0] == 113
                  and rho_ex == 7 == mu_of(2, 10, 1)
                  and backward_walk(-1, w_ex) is None)
    ma_flips, ma_ok = 0, True
    for (r, E) in win_cells:
        cell = tab[(r, E)]
        for c in (1, -1):
            mu_c = cell[c]['mu']
            if mu_c is None:
                continue
            attaining = [w for w in cell[c]['words']
                         if rho_of_letters(w) == mu_c]
            ma_flips += len(attaining)
            ma_ok = ma_ok and len(attaining) == 1
            for w in attaining:
                ma_ok = ma_ok and w not in cell[-c]['words']
                ma_ok = ma_ok and (1 if w[-1] % 2 == 0 else -1) == c
    checker.check(f'f3-a kill census: {ma_flips} == 230 attaining '
                  f'(word, sign) reads in-window, minimizers '
                  f'UNIQUE per realized cell-sign, EVERY one a '
                  f'flip with the true side\'s sign = the F3-P '
                  f'parity bit — killing leg (iv)',
                  ma_ok and ma_flips == 230)

    # -- 6. f3-b shift-paired attainment (transport) -------------------------
    spa_domain, spa_mismatch = 0, 0
    for (r, E) in win_cells:
        if (r, E + DELTA[r]) not in tab:
            continue
        cell = tab[(r, E)]
        for w, rho in words_of_class(r, E):
            for c in (1, -1):
                realized = w in cell[c]['words']
                ma = realized and rho == mu_of(r, E, c)
                spa = realized and rho == mu_of(r, E + DELTA[r], -c)
                spa_domain += 1
                if ma != spa:
                    spa_mismatch += 1
    checker.check(f'f3-b transport: SPA == MA at every one of '
                  f'{spa_domain} == 10154 in-window (word, sign) '
                  f'evaluations ({spa_mismatch} mismatches) — the '
                  f'shift-marginal read admits NO flip exhibit on '
                  f'the theorem range: killing leg (ii); r = 6 by '
                  f'citation (fence)',
                  spa_domain == 10154 and spa_mismatch == 0)

    # -- 7. f3-c labeled table reads ------------------------------------------
    samecell, samecell_ok = 0, True
    for (r, E) in sorted(tab):
        mod = 3 ** r
        mp, mm = mu_of(r, E, 1), mu_of(r, E, -1)
        if mp is None or mm is None:
            continue
        samecell += 1
        samecell_ok = (samecell_ok
                       and mp % mod == (1 << E) % mod
                       and mm % mod == (-(1 << E)) % mod
                       and mp != mm
                       and (2 * (1 << E)) % mod != 0)
    checker.check(f'f3-c same-cell reads: on all {samecell} == 111 '
                  f'both-realized cells the minima lie in the '
                  f'FORCED distinct C2\'a residue classes +-2^E '
                  f'(mod 3^r) (2*2^E never == 0; exhibit (2,10): '
                  f'7 != 11) — killing leg (iv)',
                  samecell_ok and samecell == 111)
    checker.check(f'f3-c/f3-h T3 reconstruction (Lemma F3-T machine '
                  f'leg): mu_c(r, E) = M~(r, E; c) and DEF_c(r, E) '
                  f'= signed-system reachability of fixed point c, '
                  f'EXACT on all {2 * len(win_cells)} == 260 '
                  f'(cell, sign) full-window reads incl. unrealized '
                  f'cells — the c-slot is target-point LOCATION: '
                  f'killing leg (iii) T3',
                  integ['inv_conj'] and 2 * len(win_cells) == 260)

    # -- 8. f3-d witness reads -------------------------------------------------
    w_p, v0_p = wit_of(2, 10, 1)
    w_m, v0_m = wit_of(2, 10, -1)
    checker.check('f3-d witness-value flip exhibit: W_+(2,10) = 113 '
                  '(word (2,8)) vs W_-(2,10) = 115 (word (3,7)) — '
                  'distinct reads at the same fixed labels',
                  v0_p == 113 and w_p == (2, 8)
                  and v0_m == 115 and w_m == (3, 7))
    sel, sel_ok = 0, True
    for (r, E) in sorted(tab):
        for c in (1, -1):
            wv, v0 = wit_of(r, E, c)
            if wv is None:
                continue
            sel += 1
            margin = (1 << E) - 3 ** r * v0
            sel_ok = sel_ok and margin != 0 and (
                1 if margin > 0 else -1) == c
    checker.check(f'f3-d selector bit: sign(2^E - 3^r W_c(r, E)) = '
                  f'c on all {sel} == 236 realized witnesses '
                  f'(margin = c*rho, rho > 0) — the F2-D margin '
                  f'sign of the SELECTED chain: killing leg (iii) '
                  f'T2/T3',
                  sel_ok and sel == 236)
    pairs, pair_ok = 0, True
    for (r, E) in sorted(tab):
        if r < 2 or (r, E + DELTA[r]) not in tab:
            continue
        for c in (1, -1):
            wv, v0 = wit_of(r, E, c)
            wv2, v02 = wit_of(r, E + DELTA[r], -c)
            if wv is None or wv2 is None:
                continue
            pairs += 1
            pair_ok = pair_ok and v0 != v02 and sum(wv) != sum(wv2)
            lhs = (1 << E) * ((1 << DELTA[r]) - 1)
            pair_ok = pair_ok and lhs % 4 == 0 and (
                2 * rho_of_letters(wv)) % 4 == 2
    checker.check(f'f3-d pairing distinctness (Lemma F3-W machine '
                  f'leg): on all {pairs} == 127 in-window '
                  f'shift-paired witness pairs (r >= 2), v_0 '
                  f'differs, letter sums differ, and the exact '
                  f'4-vs-2 obstruction 4 | 2^E(2^delta - 1) vs '
                  f'2 || 2*rho holds per pair — the pairing NEVER '
                  f'co-locates: killing legs (i)/(ii)',
                  pair_ok and pairs == 127)

    # -- 9. f3-e realization/blocked -------------------------------------------
    checker.check('f3-e flip exhibit: RB(+1; (2,8)) TRUE / '
                  'RB(-1; (2,8)) FALSE; by F3-M the realization '
                  'read IS the C2\'a congruence at full depth '
                  '(member <=> realized, cell-exact above): '
                  'killing leg (iv)',
                  backward_walk(1, w_ex) is not None
                  and backward_walk(-1, w_ex) is None)
    s3_total, first_s3 = 0, None
    for (r, E) in win_cells:
        for c in (1, -1):
            s3_total += tab[(r, E)][c]['s3']
            if first_s3 is None and tab[(r, E)][c]['first_s3']:
                first_s3 = (r, E, c, tab[(r, E)][c]['first_s3'])
    checker.check(f'f3-e blocked refinement (down-shift sense, the '
                  f'C2\'b lane\'s usage): {s3_total} == 6094 '
                  f'realized full-window chains have e_last <= '
                  f'delta_3(r) (first instance the (2,2,-1) word '
                  f'(1,1)) — the blockedness bit is the c-FREE '
                  f'skeleton comparison [e_last <= 3^{{r-1}}]; '
                  f'strict-sense blocked is EMPTY (F3-M)',
                  s3_total == 6094
                  and first_s3 == (2, 2, -1, (1, 1)))
    x4 = {}
    for r, cap in ((2, 40), (3, 40), (4, 45)):
        delta = DELTA[r]
        n = 0
        for Ep in range(r + delta, cap + 1):
            for w, rho in words_of_class(r, Ep):
                if w[-1] <= delta and backward_walk(1, w) is not None:
                    n += 1
        x4[r] = n
    checker.check(f'cross-lane count reproduction: the independent '
                  f'evaluator reproduces the C2\'b lane\'s executed '
                  f'blocked-population count exactly — '
                  f'{sum(x4.values())} == 2573 blocked +1 chains '
                  f'({x4[2]}/{x4[3]}/{x4[4]} == 18/292/2263 at '
                  f'r = 2/3/4; partner-exponent caps 40/40/45, base '
                  f'E >= r, e_last <= delta_3(r)) — the down-shift '
                  f'reading of "blocked" is definitionally aligned '
                  f'with the executed sweep',
                  x4 == {2: 18, 3: 292, 4: 2263})

    # -- 10. f3-f append/pacing --------------------------------------------------
    v_p, e_p = syr_step(1, 1)
    v_m, e_m = syr_step(-1, 1)
    checker.check('f3-f self-loops: the terminus 1 self-loops on '
                  'both sides with loop letter v_2(3 + c): letter 2 '
                  'at c = +1, letter 1 at c = -1 — the pacing read '
                  'P(c) = v_2(3 + c) reads NO fixed integer data: '
                  'killing leg (i)',
                  (v_p, e_p) == (1, 2) and (v_m, e_m) == (1, 1))
    app_n, app_ok = 0, True
    for (r, E) in win_cells:
        if r >= 6:
            continue  # append target r + 1 = 7 would cross the fence
        cell = tab[(r, E)]
        for c in (1, -1):
            e_loop = 2 if c == 1 else 1
            for w in sorted(cell[c]['words']):
                rho = rho_of_letters(w)
                w2 = w + (e_loop,)
                app_n += 1
                app_ok = app_ok and (rho_of_letters(w2)
                                     == 3 * rho + (1 << E))
                app_ok = app_ok and backward_walk(c, w2) is not None
    checker.check(f'f3-f append law on {app_n} == 6588 full-window '
                  f'chains (r <= 5): appending the c-side loop '
                  f'letter v_2(3 + c) preserves realization with '
                  f'rho\' = 3*rho + 2^E exactly — coefficients '
                  f'c-FREE (the general-q form rho\' = q*rho + 2^E '
                  f'is cited as L253\'s proved general append law, '
                  f'never re-proved)',
                  app_ok and app_n == 6588)

    # -- 11. f3-g ladder bracket ---------------------------------------------------
    lad_flips = []
    for r in (2, 3, 4, 5):
        for E in WIN[r]:
            if (r + 1, E + 1) not in tab:
                continue
            reads = {}
            for c in (1, -1):
                a, b = mu_of(r, E, c), mu_of(r + 1, E + 1, c)
                reads[c] = (None if a is None or b is None
                            else b == 3 * a + (1 << E))
            if (reads[1] is not None and reads[-1] is not None
                    and reads[1] != reads[-1]):
                lad_flips.append((r, E, reads[1], reads[-1]))
    named = (mu_of(2, 6, -1), mu_of(3, 7, -1),
             mu_of(2, 6, 1), mu_of(3, 7, 1))
    checker.check('f3-g named both-defined flip at (2, 6): '
                  'LAD(-1) = [169 = 3*35 + 64] TRUE, LAD(+1) = '
                  '[47 != 3*19 + 64 = 121] FALSE',
                  named == (35, 169, 19, 47)
                  and 169 == 3 * 35 + 64 and 47 != 3 * 19 + 64)
    checker.check(f'f3-g flip census: {len(lad_flips)} == 14 '
                  f'both-defined ladder flips in-window, ALL with '
                  f'L(+1) = FALSE / L(-1) = TRUE — the flip '
                  f'pattern reads the c-free phase alignment of '
                  f'the r and r+1 tables, not the pole: killing '
                  f'leg (iii) T3',
                  len(lad_flips) == 14
                  and all(p is False and m is True
                          for (_, _, p, m) in lad_flips))
    checker.check('f3-g citation check: the six observed -1-side '
                  'census ladder instances reproduce exactly '
                  '(observed-grade data; no reliance on the '
                  'unproved ladder law)',
                  mu_of(5, 7, -1) == 3 * mu_of(4, 6, -1) + (1 << 6)
                  and mu_of(5, 9, -1) == 3 * mu_of(4, 8, -1) + (1 << 8)
                  and mu_of(6, 8, -1) == 3 * mu_of(5, 7, -1) + (1 << 7)
                  and mu_of(6, 10, -1) == 3 * mu_of(5, 9, -1) + (1 << 9)
                  and mu_of(6, 11, -1) == 3 * mu_of(5, 10, -1) + (1 << 10)
                  and mu_of(6, 12, -1) == 3 * mu_of(5, 11, -1) + (1 << 11))

    # -- 12. f3-h definedness ---------------------------------------------------
    checker.check('f3-h flip exhibit + one-directionality: '
                  'DEF(-1; 2, 2) TRUE (word (1,1), chain 1 -> 1 -> '
                  '1) vs DEF(+1; 2, 2) FALSE; (2,2,-1) realized => '
                  '(2,5,+1) realized (up-transport, witness word '
                  '(1,4)) while (2,6,+1) is realized and (2,3,-1) '
                  'is NOT — the labeled tables are NOT mutual '
                  'E-translates (a translation-based kill would be '
                  'dishonest); the honest kill is the F3-T '
                  'location reconstruction (checked above): '
                  'killing legs (iii) T3 + (iv)',
                  mu_of(2, 2, 1) is None
                  and mu_of(2, 2, -1) is not None
                  and tab[(2, 2)][-1]['wit'] == (1, 1)
                  and mu_of(2, 5, 1) is not None
                  and tab[(2, 5)][1]['wit'] == (1, 4)
                  and mu_of(2, 6, 1) is not None
                  and mu_of(2, 3, -1) is None)
    checker.check('conjugation value-exactness spot check: the '
                  'labeled (3,-1) chain (1,1,1) into 1 (word (1,1)) '
                  'maps under v -> -v to the signed (3,+1) chain '
                  '(-1,-1,-1) into -1, letterwise identical',
                  backward_walk(-1, (1, 1)) == [1, 1, 1]
                  and signed_backward_walk(-1, (1, 1)) == [-1, -1, -1])

    # -- 13. mechanical gate ---------------------------------------------------
    sys.path.insert(0, L167_UTIL)
    import marf
    forms = ((1, 1), (1, -1), (3, 1))
    starts_g = {'CLIMB': lambda K, t, w, tw: marf.climb_start(t, w, tw),
                'DESC': lambda K, t, w, tw: marf.desc_start(t, w),
                'JUMP_X1': lambda K, t, w, tw: marf.jump_x1_start(K, t, w, tw),
                'JUMP_X': lambda K, t, w, tw: marf.jump_x_start(K, t, w, tw)}
    cross_n, ok = 0, True
    for twin in (False, True):
        tw_sign = -1 if twin else 1
        canon_step = marf.t_twin if twin else marf.t_honest
        for fam in ('CLIMB', 'DESC', 'JUMP_X1', 'JUMP_X'):
            for K in (2, 5, 8):
                for t in (60, 186):
                    for w in (0, 3, BIG_W):
                        x0 = starts_g[fam](K, t, w, twin)
                        xs = [x0]
                        for _ in range(K):
                            x = xs[-1]
                            xs.append((3 * x + tw_sign) // 2
                                      if x % 2 else x // 2)
                        o = sum(1 for x in xs[:-1] if x % 2)
                        d = {(cc, aa): v2(cc * xs[K] + aa)
                             - v2(cc * xs[0] + aa) for cc, aa in forms}
                        canon = marf.increment_vector(
                            x0, K, canon_step, 8, forms)
                        ok = ok and (o == canon['o'] and d == canon['d']
                                     and (x0 % 256, xs[K] % 256)
                                     == canon['h'])
                        cross_n += 1
    checker.check(f'mechanical gate: independent T-window evaluator '
                  f'matches the canonical evaluator (marf, runtime '
                  f'import from the L167 evidence home) on '
                  f'{cross_n} windows == 144 — the INTO-1 class '
                  f'arithmetic itself is new surface with no '
                  f'canonical analog, stated loud',
                  ok and cross_n == 144)

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
