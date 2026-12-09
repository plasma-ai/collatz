#!/usr/bin/env python3
"""Evidence for L256 (f1 bar verdict: the both-signs duty factorizes at fixed integers).

What this checks
----------------
1. Cycle harvest (fenced: q in {3,5,9}, both c, odd |n| <= 999,
   step cap 400, value cap 2^100, fences loud): every harvested
   cycle is sign-confined with adjacent-|value| ties absent on
   multi-element cycles; the q = 3 populations are EXACTLY the
   known ones (both chiralities of the 17-cycle, letters
   (1,1,1,2,1,1,4) at both); the verdict histogram is
   q = 3 fully decided (zero CAP), q = 5 146/1000 per c,
   q = 9 2/1000 per c.
2. Block protocol: canonical min-to-min blocks tile every
   harvested cycle's word exactly once; tie-impossibility on the
   harvest.
3. Lemma F1-B + F1-COH on every cycle block: the ledger
   2^{E_b} x_{b+1} = q^{ell_b} x_b + c*rho_b with rho_b > 0,
   q never dividing rho_b, and residual sign = c.
4. Centerpiece battery EXACT: the (3, -1) 17-cycle blocks
   [17->41 (1,1,1,2) rho 65, 41->17 (1,1,4) rho 19], residuals
   (-65, -19) both reading c = -1, Lambda-signs (32<81, 64>27)
   MIXED; plus the mu image with residuals (+65, +19) reading
   c = +1 and the SAME words and Lambda-signs.
5. F1-B/COH on all 12240 contiguous sub-segment windows of forced
   walks (odd 3 <= |v_0| <= 201 both signs + four large-scale
   starts, q in {3,5,9} x both c x r <= 4), and on 1190
   interior-minima segment blocks (q = 3, odd |v_0| <= 401,
   12-step walks) — block pool 1210 = 20 cycle + 1190 segment.
6. f1-a BC_j: own slot TRUE / swapped slot FALSE at every
   j in {1, 2, ell_b} (truncated to j <= ell_b) on all 1210
   pooled blocks, mu-transport exact; named exhibit j = 1..4.
7. f1-b BLS: own TRUE / swapped FALSE / mu-exact on the pool;
   the counterfactual slot diverges at letter index 0 (F2-S).
8. f1-c BFS: the Lambda_b-sign is a function of the
   (q, ell_b, E_b) skeleton alone; all 41 realized skeleton
   classes occur at BOTH c with the same read (41/41 portability).
9. f1-d BSD: mu-covariant verdict-exactly and localization
   BSD(c; n) = BSD(+1; c*n) on the entire decided sweep; named
   exhibit BSD(-1;17)/BSD(+1;17)/BSD(+1;-17); census 360 flip
   pairs / 1024 decided pairs / 1976 fence pairs.
10. f1-e CS: CS(c; n) = c*sign(n) = sign(c*n) on every decided
    orbit, mu-covariant, localization-exact; named exhibit at 5.
11. f1-f citation check (exact rationals, cited constants):
    Lambda_hi*(q42 + q43) < 3/100 < 693/1000 <= ln 2, and the
    CORRECTED witness-window floor 3.745000e21 = 3745000*10^15
    exceeds 2^71 (exact integer comparison).
12. Mechanical gate: independent T-window evaluator vs the
    canonical evaluator (marf, runtime import from L167's
    evidence home — cited, never copied) on 144 windows.

Exact integer/rational arithmetic only; no floats. Deterministic.
Exit 0 iff all checks pass.

Runtime: ~2 s (--quick == full; the harvest and segment caps are
the statement's fences and run whole in both modes).
"""

from __future__ import annotations

import itertools
import os
import sys
from fractions import Fraction
from typing import Any

from tools import Checker, evidence_parser
from tools.core.dyadic import v2

HERE = os.path.dirname(os.path.abspath(__file__))
MATH_ROOT = os.path.abspath(os.path.join(HERE, *(['..'] * 5)))
L167_UTIL = os.path.join(
    MATH_ROOT, 'g0_cycles', 'L167_marf_no_decrease_certificate', 'evidence', 'util'
)

STEP_CAP, VAL_CAP, BIG_W = 400, 1 << 100, 1 << 160
C17 = (17, 25, 37, 55, 41, 61, 91)
N17 = tuple(-v for v in C17)


def sgn(n: Any) -> Any:
    """Compute sgn."""
    if not (n != 0):
        raise AssertionError('check failed: n != 0')
    return 1 if n > 0 else -1


def step(q: Any, c: Any, v: Any) -> Any:
    """Compute step."""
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


def walk(q: Any, c: Any, v0: Any, r: Any) -> Any:
    """Compute walk."""
    vals, letters = [v0], []
    v = v0
    for _ in range(r):
        v, e = step(q, c, v)
        vals.append(v)
        letters.append(e)
    return vals, letters


def orbit_cycle(q: Any, c: Any, n: Any) -> Any:
    """Fenced orbit runner: ('CYCLE', cycle) or ('CAP',)."""
    traj, seen, v = [n], {n: 0}, n
    for _ in range(STEP_CAP):
        v, _ = step(q, c, v)
        if abs(v) > VAL_CAP:
            return ('CAP',)
        if v in seen:
            return ('CYCLE', tuple(traj[seen[v] :]))
        seen[v] = len(traj)
        traj.append(v)
    return ('CAP',)


def canon_cycle(cyc: Any) -> Any:
    """Compute canon cycle."""
    i = min(range(len(cyc)), key=lambda k: abs(cyc[k]))
    return cyc[i:] + cyc[:i]


def cycle_letters(q: Any, c: Any, cyc: Any) -> Any:
    """Compute cycle letters."""
    letters = []
    for i, v in enumerate(cyc):
        w, e = step(q, c, v)
        if not (w == cyc[(i + 1) % len(cyc)]):
            raise AssertionError('check failed: w == cyc[(i + 1) % len(cyc)]')
        letters.append(e)
    return tuple(letters)


def cycle_blocks(q: Any, c: Any, cyc: Any) -> Any:
    """Canonical min-to-min decomposition (single block if <= 1 min)."""
    L = len(cyc)
    letters = cycle_letters(q, c, cyc)
    mins = [
        i
        for i in range(L)
        if abs(cyc[i]) < abs(cyc[(i - 1) % L]) and abs(cyc[i]) < abs(cyc[(i + 1) % L])
    ]
    if L == 1 or len(mins) <= 1:
        return [(cyc[0], cyc[0], letters)]
    blocks = []
    for k, i in enumerate(mins):
        j = mins[(k + 1) % len(mins)]
        idx = [(i + t) % L for t in range(((j - i) % L) or L)]
        blocks.append((cyc[i], cyc[j], tuple(letters[t] for t in idx)))
    return blocks


def main() -> Any:
    """Run the evidence verification suite."""
    evidence_parser(
        'L256: f1 bar verdict (block ledger F1-B, '
        'coherence F1-COH, skeleton F1-SK + six named '
        'classes)'
    ).parse_args()
    checker = Checker()
    sweep = [n for n in range(-999, 1000, 2) if n != 0] if (-999) % 2 else []
    sweep = list(range(-999, 0, 2)) + list(range(1, 1000, 2))

    # -- 1. cycle harvest ------------------------------------------------------
    orbits, cycles, hist = {}, {}, {}
    for q in (3, 5, 9):
        for c in (1, -1):
            cycles[(q, c)] = set()
            for n in sweep:
                res = orbit_cycle(q, c, n)
                if res[0] == 'CYCLE':
                    cyc = canon_cycle(res[1])
                    cycles[(q, c)].add(cyc)
                    orbits[(q, c, n)] = ('CYCLE', cyc)
                else:
                    orbits[(q, c, n)] = res
                hist[(q, c, res[0])] = hist.get((q, c, res[0]), 0) + 1
    ok, n_cycles = True, 0
    for (q, c), cycs in sorted(cycles.items()):
        for cyc in cycs:
            n_cycles += 1
            ok = ok and len({sgn(v) for v in cyc}) == 1
            L = len(cyc)
            if L > 1:
                ok = ok and all(abs(cyc[i]) != abs(cyc[(i + 1) % L]) for i in range(L))
            cycle_letters(q, c, cyc)
    checker.check(
        'cycle harvest (fenced sweep, caps loud): every '
        'harvested cycle sign-confined, adjacent-|value| '
        'ties absent on multi-element cycles, forward '
        're-realization forced',
        ok and n_cycles > 0,
    )
    known = (
        cycles[(3, 1)] == {(1,), (-1,), (-5, -7), N17}
        and cycles[(3, -1)] == {(1,), (-1,), (5, 7), C17}
        and cycle_letters(3, -1, C17) == (1, 1, 1, 2, 1, 1, 4)
        and cycle_letters(3, 1, N17) == (1, 1, 1, 2, 1, 1, 4)
    )
    checker.check(
        'known q=3 populations EXACT: (3,+1) = {(1), (-1), '
        '(-5,-7), -17-cycle}, (3,-1) = {(1), (-1), (5,7), '
        '17-cycle}; 17-cycle letters (1,1,1,2,1,1,4) at '
        'BOTH chiralities',
        known,
    )
    hist_ok = (
        all(hist.get((3, c, 'CAP'), 0) == 0 for c in (1, -1))
        and all(hist[(5, c, 'CYCLE')] == 146 for c in (1, -1))
        and all(hist[(9, c, 'CYCLE')] == 2 for c in (1, -1))
    )
    checker.check(
        'harvest verdict histogram: q = 3 fully decided '
        '(zero CAP), q = 5 146/1000 decided per c, q = 9 '
        '2/1000 per c — CAP verdicts fence data, loud',
        hist_ok,
    )

    # -- 2/3. block protocol + F1-B/COH on cycle blocks ------------------------
    cyc_blocks, ok = [], True
    for (q, c), cycs in sorted(cycles.items()):
        for cyc in sorted(cycs):
            blocks = cycle_blocks(q, c, cyc)
            letters = cycle_letters(q, c, cyc)
            ok = ok and sum(len(b[2]) for b in blocks) == len(cyc)
            ok = ok and sum(sum(b[2]) for b in blocks) == sum(letters)
            cyc_blocks.extend((q, c, xb, xn, w) for xb, xn, w in blocks)
    checker.check(
        'block protocol: canonical min-to-min blocks tile '
        'every harvested cycle word exactly once '
        f'({len(cyc_blocks)} cycle blocks)',
        ok,
    )
    ok = True
    for q, c, xb, xn, w in cyc_blocks:
        ell, E = len(w), sum(w)
        rho = rho_of_word(q, w)
        ok = ok and rho > 0 and rho % q != 0
        ok = ok and (1 << E) * xn == q**ell * xb + c * rho
        ok = ok and sgn((1 << E) * xn - q**ell * xb) == c
    checker.check(
        'F1-B + F1-COH on cycle blocks: ledger exact, '
        'rho_b > 0, q never divides rho_b, residual sign '
        '= c on EVERY block (both c, both value signs)',
        ok,
    )

    # -- 4. centerpiece battery ------------------------------------------------
    b17 = cycle_blocks(3, -1, C17)
    battery = (
        b17 == [(17, 41, (1, 1, 1, 2)), (41, 17, (1, 1, 4))]
        and rho_of_word(3, (1, 1, 1, 2)) == 65
        and rho_of_word(3, (1, 1, 4)) == 19
        and (1 << 5) * 41 - 3**4 * 17 == -65
        and (1 << 6) * 17 - 3**3 * 41 == -19
        and not ((1 << 5) > 3**4)
        and ((1 << 6) > 3**3)
    )
    checker.check(
        'centerpiece EXACT: 17-cycle blocks [17->41 '
        '(1,1,1,2) rho 65, 41->17 (1,1,4) rho 19], '
        'residuals (-65, -19) BOTH reading c = -1, '
        'Lambda-signs (32<81, 64>27) MIXED — duty-signs '
        'mix while pole-signs cohere on the SAME integers',
        battery,
    )
    bn17 = cycle_blocks(3, 1, N17)
    mu_battery = (
        bn17 == [(-17, -41, (1, 1, 1, 2)), (-41, -17, (1, 1, 4))]
        and (1 << 5) * (-41) - 3**4 * (-17) == 65
        and (1 << 6) * (-17) - 3**3 * (-41) == 19
    )
    checker.check(
        'mu image: the (3,+1) negative 17-cycle carries the '
        'SAME block words and Lambda-signs, residuals '
        '(+65, +19) reading c = +1 — the Lambda series is '
        'blind to the c-swap, the residual series re-reads '
        'the coordinate',
        mu_battery,
    )

    # -- 5. segments: F1-B/COH on windows + interior-minima blocks --------------
    sample = (
        list(range(3, 202, 2))
        + [-v for v in range(3, 202, 2)]
        + [(1 << 40) + 1, (1 << 40) - 1, -(1 << 40) - 1, 3**25 + 2]
    )
    ok, seg_n = True, 0
    for q in (3, 5, 9):
        for c in (1, -1):
            for v0 in sample:
                vals, letters = walk(q, c, v0, 4)
                for i in range(4):
                    for j in range(i + 1, 5):
                        w = tuple(letters[i:j])
                        E, r = sum(w), j - i
                        rho = rho_of_word(q, w)
                        lhs = (1 << E) * vals[j] - q**r * vals[i]
                        ok = ok and lhs == c * rho and rho > 0
                        ok = ok and sgn(lhs) == c
                        seg_n += 1
    checker.check(
        f'F1-B/COH on ALL {seg_n} == 12240 contiguous '
        'windows of forced walks (204 starts, q in '
        '{3,5,9}, both c, r <= 4): every window of every '
        'realized chain reads the SAME c',
        ok and seg_n == 12240,
    )
    seg_blocks, ok = [], True
    for c in (1, -1):
        for v0 in list(range(3, 402, 2)) + [-v for v in range(3, 402, 2)]:
            vals, letters = walk(3, c, v0, 12)
            mins = [
                i
                for i in range(1, 12)
                if abs(vals[i]) < abs(vals[i - 1]) and abs(vals[i]) < abs(vals[i + 1])
            ]
            for a, b in itertools.pairwise(mins):
                w = tuple(letters[a:b])
                ell, E = len(w), sum(w)
                rho = rho_of_word(3, w)
                lhs = (1 << E) * vals[b] - 3**ell * vals[a]
                ok = ok and lhs == c * rho and sgn(lhs) == c
                seg_blocks.append((3, c, vals[a], vals[b], w))
    pool = cyc_blocks + seg_blocks
    checker.check(
        f'interior-minima segment blocks (q = 3, both c, '
        f'odd |v_0| <= 401, 12-step walks): '
        f'{len(seg_blocks)} blocks, F1-B/COH exact on '
        f'every one; pool = {len(pool)} == 1210',
        ok and len(pool) == 1210,
    )

    # -- 6. f1-a BC_j ------------------------------------------------------------
    def bc(q: Any, c_slot: Any, xb: Any, xn: Any, w: Any, j: Any) -> Any:
        ell, E = len(w), sum(w)
        rho = rho_of_word(q, w)
        return ((1 << E) * xn - q**ell * xb - c_slot * rho) % q**j == 0

    ok = True
    for q, c, xb, xn, w in pool:
        ell = len(w)
        for j in sorted({1, 2, ell}):
            if j > ell:
                continue
            ok = ok and bc(q, c, xb, xn, w, j)
            ok = ok and not bc(q, -c, xb, xn, w, j)
            for c_slot in (1, -1):
                ok = ok and (
                    bc(q, c_slot, xb, xn, w, j) == bc(q, -c_slot, -xb, -xn, w, j)
                )
    checker.check(
        'f1-a BC_j: own slot TRUE / swapped FALSE at every '
        'j in {1, 2, ell_b} on all 1210 pooled blocks, '
        'mu-transport exact — the flip exists at every '
        'depth j >= 1 because q never divides rho_b '
        '(theorem-backed by F1-B, not a scan)',
        ok,
    )
    checker.check(
        'f1-a named exhibit: 17-cycle block (17, 41, '
        '(1,1,1,2)): BC_j(-1) TRUE and BC_j(+1) FALSE for '
        'j = 1..4',
        all(bc(3, -1, 17, 41, (1, 1, 1, 2), j) for j in (1, 2, 3, 4))
        and not any(bc(3, 1, 17, 41, (1, 1, 1, 2), j) for j in (1, 2, 3, 4)),
    )

    # -- 7. f1-b BLS + counterfactual -------------------------------------------
    def bls(q: Any, c_slot: Any, xb: Any, xn: Any, w: Any) -> Any:
        ell, E = len(w), sum(w)
        return sgn((1 << E) * xn - q**ell * xb) == c_slot

    ok = True
    for q, c, xb, xn, w in pool:
        ok = ok and bls(q, c, xb, xn, w)
        ok = ok and not bls(q, -c, xb, xn, w)
        for c_slot in (1, -1):
            ok = ok and (bls(q, c_slot, xb, xn, w) == bls(q, -c_slot, -xb, -xn, w))
    checker.check(
        'f1-b BLS: own TRUE / swapped FALSE / mu-exact on '
        'all pooled blocks — the inner sign IS the F2-D '
        'coordinate (F1-COH), pure data-determination',
        ok,
    )
    checker.check(
        'f1-b counterfactual slot: the c-swapped forced '
        'first letter differs from the block letter-0 on '
        'EVERY pooled block (F2-S) — the swapped tuple '
        'exits the realized set immediately',
        all(step(q, c, xb)[1] != step(q, -c, xb)[1] for (q, c, xb, _, _) in pool),
    )

    # -- 8. f1-c BFS skeleton ----------------------------------------------------
    groups = {}
    for q, c, _xb, _xn, w in pool:
        key = (q, len(w), sum(w))
        groups.setdefault(key, {'reads': set(), 'cs': set()})
        groups[key]['reads'].add((1 << sum(w)) > q ** len(w))
        groups[key]['cs'].add(c)
    fn_ok = all(len(g['reads']) == 1 for g in groups.values())
    portable = [k for k, g in groups.items() if g['cs'] == {1, -1}]
    checker.check(
        'f1-c BFS: the Lambda_b-sign is a function of the '
        f'(q, ell_b, E_b) skeleton alone; all '
        f'{len(groups)} == 41 realized skeleton classes '
        f'occur at BOTH c with the same read '
        f'({len(portable)}/41 portability) — c-free word '
        'skeleton, no c-slot in the formula',
        fn_ok and len(groups) == 41 and len(portable) == 41,
    )

    # -- 9. f1-d BSD -------------------------------------------------------------
    def cyc_bsd(q: Any, c: Any, cyc: Any) -> Any:
        lams = {(1 << sum(w)) > q ** len(w) for (_, _, w) in cycle_blocks(q, c, cyc)}
        return lams == {True, False}

    def cyc_cs(q: Any, c: Any, cyc: Any) -> Any:
        letters = cycle_letters(q, c, cyc)
        return sgn((1 << sum(letters)) - q ** len(letters))

    bsd, cs = {}, {}
    for (q, c, n), res in orbits.items():
        if res[0] == 'CYCLE':
            bsd[(q, c, n)] = cyc_bsd(q, c, res[1])
            cs[(q, c, n)] = cyc_cs(q, c, res[1])
    ok = True
    for (q, c, n), val in bsd.items():
        ok = ok and bsd.get((q, -c, -n)) == val
        ok = ok and bsd.get((q, 1, c * n)) == val
    checker.check(
        'f1-d BSD: mu-covariant verdict-exactly AND '
        'localization BSD(c; n) = BSD(+1; c*n) on the '
        'ENTIRE decided sweep — the read is the point '
        'LOCATION in one fixed system',
        ok,
    )
    flips = sum(
        1
        for (q, c, n) in bsd
        if c == 1 and (q, -1, n) in bsd and bsd[(q, 1, n)] != bsd[(q, -1, n)]
    )
    decided = sum(1 for (q, c, n) in bsd if c == 1 and (q, -1, n) in bsd)
    fence = sum(
        1
        for q in (3, 5, 9)
        for n in sweep
        if orbits[(q, 1, n)][0] == 'CAP' or orbits[(q, -1, n)][0] == 'CAP'
    )
    checker.check(
        'f1-d named exhibit + census: BSD(-1;17) TRUE, '
        'BSD(+1;17) FALSE, BSD(+1;-17) TRUE (the flip is '
        'location); census 360 flip pairs / 1024 decided '
        '/ 1976 fence pairs',
        bsd.get((3, -1, 17)) is True
        and bsd.get((3, 1, 17)) is False
        and bsd.get((3, 1, -17)) is True
        and (flips, decided, fence) == (360, 1024, 1976),
    )

    # -- 10. f1-e CS -------------------------------------------------------------
    ok = True
    for (q, c, n), val in cs.items():
        ok = ok and val == c * sgn(n) == sgn(c * n)
        ok = ok and cs.get((q, -c, -n)) == val
        ok = ok and cs.get((q, 1, c * n)) == val
    checker.check(
        'f1-e CS: CS(c; n) = c*sign(n) = sign(c*n) on '
        'EVERY decided orbit, mu-covariant, localization '
        'exact — the F2-D coordinate in cycle clothes; '
        'the entire content is the sign of the invariant '
        'point c*n',
        ok,
    )
    checker.check(
        'f1-e named exhibit: CS(+1; 5) = +1 (enters {1}) '
        'and CS(-1; 5) = -1 (enters {5,7}) — flip at the '
        'fixed integer 5, c recoverable from the read',
        cs.get((3, 1, 5)) == 1 and cs.get((3, -1, 5)) == -1,
    )

    # -- 11. f1-f citation check ---------------------------------------------------
    q42 = 127940101513462006853
    q43 = 205632218873398596256
    lambda_hi = Fraction(8900755225, 10**32)
    ln2_lo = Fraction(693, 1000)
    window_lo = 3745000 * 10**15  # corrected strict floor print
    checker.check(
        'f1-f citation check (exact rationals, cited '
        'constants): Lambda_hi*(q42 + q43) < 3/100 < '
        '693/1000 <= ln 2, hence eps43 < 1/(q42 + q43); '
        'the corrected witness-window floor 3.745000e21 '
        'exceeds 2^71 by exact integer comparison — no '
        'fixed-integer enumeration of the corner is in '
        'range',
        lambda_hi * (q42 + q43) < Fraction(3, 100)
        and Fraction(3, 100) < ln2_lo
        and window_lo > (1 << 71),
    )

    # -- 12. mechanical gate -------------------------------------------------------
    sys.path.insert(0, L167_UTIL)
    import marf

    forms = ((1, 1), (1, -1), (3, 1))
    starts_g = {
        'CLIMB': lambda K, t, w, tw: marf.climb_start(t, w, tw),
        'DESC': lambda K, t, w, tw: marf.desc_start(t, w),
        'JUMP_X1': lambda K, t, w, tw: marf.jump_x1_start(K, t, w, tw),
        'JUMP_X': lambda K, t, w, tw: marf.jump_x_start(K, t, w, tw),
    }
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
                            xs.append((3 * x + tw_sign) // 2 if x % 2 else x // 2)
                        o = sum(1 for x in xs[:-1] if x % 2)
                        d = {
                            (cc, aa): v2(cc * xs[K] + aa) - v2(cc * xs[0] + aa)
                            for cc, aa in forms
                        }
                        canon = marf.increment_vector(x0, K, canon_step, 8, forms)
                        ok = ok and (
                            o == canon['o']
                            and d == canon['d']
                            and (x0 % 256, xs[K] % 256) == canon['h']
                        )
                        cross_n += 1
    checker.check(
        f'mechanical gate: independent T-window evaluator '
        f'matches the canonical evaluator (marf, runtime '
        f'import from the L167 evidence home) on {cross_n} '
        f'windows == 144 — block arithmetic itself is new '
        f'surface with no canonical analogue, stated loud',
        ok and cross_n == 144,
    )

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
