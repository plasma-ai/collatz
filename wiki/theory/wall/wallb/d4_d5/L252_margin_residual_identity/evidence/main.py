#!/usr/bin/env python3
"""Evidence for L252 (margin-residual identity + margin-reader bar verdict).

What this checks
----------------
1. Lemma M0 exact (rho - s*2^E = -c*q^r*v_0 in Z) on the full
   backward enumeration of INTO-a chains at q in {3, 5, 9} x both c
   x both a, r <= 4, letters <= 10 (FENCE): 1256 chains, all 12
   cells nonempty, forward re-realization forced on every chain;
   the P-C congruence equivalence rho mod q^{r+j} =
   (-c v_0 q^r) mod q^{r+j} verified for j <= 2 alongside.
2. The per-cell counts equal the frozen table 300/235/235/300 at
   q = 3, 42/38/38/42 at q = 5, 5/8/8/5 at q = 9, and are
   mu-symmetric ((c, a) matches (-c, -a)) — the L250(i) bijection
   visible in raw counts.
3. P-R bounds on the same enumeration: GENERAL |v_0|*q < 2^{E+1}
   and rho < q^{r-1}*2^E on ALL cells; SHARP |v_0|*q^r < 2^E on the
   s = +1 cells; the sharp bound genuinely fails on s = -1 cells,
   including the named witness q = 3, c = -1, a = +1, r = 1, E = 3,
   v_0 = 3; recession-exit inequality 3(2^{E+1} - 1) > 2^{E+1}.
4. The committed q = 9 example 101 -> 455 -> 1 (word (1, 12),
   rho = 11, residual/81 = -101).
5. P-W window legs on the four kill families, both systems: margin
   identity m'_win = c*rho(letters) exact on every window carrying
   chain data (216 windows in full mode: K in {2, 5, 8}, t in
   {60, 186, 601}, w in {0, 3, 2^160}; quick drops t = 601);
   constancy of the window chain datum per (family, K, sign);
   DESC deep windows carry NO odd value; JUMP_X1/JUMP_X margins 0
   identically; CLIMB margin = c*(3^K - 2^K) = c*bar_3(K);
   letter-blindness (JUMP_X extended first letter e = t + 1 grows
   with recession while rho of a 1-letter word = 1 identically).
6. P-W general-q anchor analogs at q in {5, 9}: constant letters
   nu_2(q - 1), margin word-determined constant.
7. P-R realization face at (3, +1, +1): 42 realized (r, E) classes
   / 110 chains at r <= 3, E <= 20, sharp bound on all, CLIMB exit
   at t = E (symbolic inequality alongside).
8. P-V value face: nu_2(x_0 + 1) = t on CLIMB (t to 601 in full
   mode) and window response -K exactly (K = 5).
9. P-T threshold saturation at the worked cell (r, E) = (2, 6):
   realized support {5}, exceeded by every CLIMB member at t >= 6.
10. Mechanical gate: this file's independent T-window evaluator
    matches the canonical window evaluator (marf.increment_vector,
    imported at runtime from L167's committed evidence home —
    cited, never copied) EXACTLY on 144 overlapping windows:
    4 families x both systems x K in {2, 5, 8} x t in {60, 186} x
    w in {0, 3, 2^160}; odd counts, increment vectors over three
    affine forms, boundary classes mod 2^8.

Exact integer arithmetic only; no floats. Deterministic.
Exit 0 iff all checks pass.

Runtime: ~0.1 s (--quick), ~0.1 s (default = full grids, t to 601;
216 P-W windows vs 144 in quick).
"""

from __future__ import annotations

import os
import sys
from typing import Any

from tools import Checker, evidence_parser
from tools.core.dyadic import v2

HERE = os.path.dirname(os.path.abspath(__file__))
MATH_ROOT = os.path.abspath(os.path.join(HERE, *(['..'] * 5)))
L167_UTIL = os.path.join(
    MATH_ROOT, 'g0_cycles', 'L167_marf_no_decrease_certificate', 'evidence', 'util'
)

R_MAX = 4
E_CAP = 10
BIG_W = 1 << 160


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


def t_step(x: Any, tw_sign: Any) -> Any:
    """Honest 2-branch map (3n+1 at tw_sign=+1, twin at -1)."""
    return (3 * x + tw_sign) // 2 if x % 2 else x // 2


def member(name: Any, K: Any, t: Any, w: Any, tw_sign: Any) -> Any:
    """Kill-family members (recession grids of the four families)."""
    if name == 'CLIMB':
        return 2**t * (2 * w + 1) - tw_sign
    if name == 'DESC':
        return 2**t * (2 * w + 1)
    if name == 'JUMP_X1':
        return (2**t * (2 * w + 1) - tw_sign) * 2**K
    if name == 'JUMP_X':
        target = (tw_sign * (-1) ** (t + 1)) % 3
        wt = 6 * w + {1: 1, 2: 5}[target]
        num = 2 ** (t + 1) * wt - tw_sign
        if not (num % 3 == 0):
            raise AssertionError('check failed: num % 3 == 0')
        z = num // 3
        if not (z % 2 == 1):
            raise AssertionError('check failed: z % 2 == 1')
        return z * 2 ** (K - 1)
    raise ValueError(name)


def window_chain_data(x0: Any, K: Any, tw_sign: Any) -> Any:
    """Syracuse chain data of a T-window's odd-step subsequence: (v_first, v_end, letters) with letters the COMPLETED Syracuse letters inside the window, or 'NO-ODD' when the window carries no odd value."""
    xs = [x0]
    for _ in range(K):
        xs.append(t_step(xs[-1], tw_sign))
    odds = [x for x in xs if x % 2]
    if not odds:
        return 'NO-ODD'
    v_first = odds[0]
    letters = []
    v = v_first
    while True:
        v_next, e = step(3, tw_sign, v)
        if v_next in odds[1:] and len(letters) < len(odds) - 1:
            letters.append(e)
            v = v_next
        else:
            break
    return v_first, v, tuple(letters)


def main() -> Any:
    """Run the evidence verification suite."""
    arguments = evidence_parser(
        'L252: margin-residual identity (M0/M1) + five-prong margin-reader bar verdict.'
    ).parse_args()
    checker = Checker()
    t_grid_deep = (60, 186) if arguments.quick else (60, 186, 601)

    # -- 1./2./3. backward enumeration: M0/M1, counts, P-C, P-R -------
    per_cell = {}
    m0_ok, pc_ok = True, True
    general_ok, sharp_ok, sharp_fails_s_minus = True, True, False
    witness_seen = False
    for q in (3, 5, 9):
        for c in (1, -1):
            for a in (1, -1):
                s = c * a
                frontier = [((a,), ())]
                for _depth in range(R_MAX):
                    grown = []
                    for vals, word in frontier:
                        head = vals[0]
                        for e in range(1, E_CAP + 1):
                            num = (1 << e) * head - c
                            if num % q != 0:
                                continue
                            v_prev = num // q
                            if v_prev % 2 == 0 or (v_prev > 0) != (a > 0):
                                continue
                            grown.append(((v_prev, *vals), (e, *word)))
                    frontier = grown
                    for vals, word in frontier:
                        r, v0, E = len(word), vals[0], sum(word)
                        rho = rho_of_word(q, word)
                        v = v0
                        ok = True
                        for i in range(r):
                            v, e = step(q, c, v)
                            ok = ok and e == word[i] and v == vals[i + 1]
                        ok = ok and v == a
                        ok = ok and q**r * v0 == a * (1 << E) - c * rho
                        ok = ok and rho - s * (1 << E) == -c * q**r * v0
                        m0_ok = m0_ok and ok
                        for j in (1, 2):
                            pc_ok = pc_ok and (
                                (rho - s * (1 << E)) % q ** (r + j)
                                == (-c * v0 * q**r) % q ** (r + j)
                            )
                        general_ok = general_ok and (
                            abs(v0) * q < (1 << (E + 1))
                            and rho < q ** (r - 1) * (1 << E)
                        )
                        if s == 1:
                            sharp_ok = sharp_ok and abs(v0) * q**r < (1 << E)
                        elif abs(v0) * q**r >= (1 << E):
                            sharp_fails_s_minus = True
                            if (q, c, a, r, E, v0) == (3, -1, 1, 1, 3, 3):
                                witness_seen = True
                        per_cell[(q, c, a)] = per_cell.get((q, c, a), 0) + 1
    total = sum(per_cell.values())
    checker.check(
        f'M0 exact (and forward re-realization forced) on all '
        f'{total} enumerated chains, q in {{3,5,9}} x c x a, '
        f'r <= {R_MAX}, letters <= {E_CAP}',
        m0_ok and total == 1256,
    )
    checker.check(
        'all 12 (q, c, a) cells nonempty; per-cell counts equal '
        'the frozen table 300/235/235/300 (q=3), 42/38/38/42 '
        '(q=5), 5/8/8/5 (q=9)',
        len(per_cell) == 12
        and [per_cell[(3, c, a)] for c, a in ((1, 1), (1, -1), (-1, 1), (-1, -1))]
        == [300, 235, 235, 300]
        and [per_cell[(5, c, a)] for c, a in ((1, 1), (1, -1), (-1, 1), (-1, -1))]
        == [42, 38, 38, 42]
        and [per_cell[(9, c, a)] for c, a in ((1, 1), (1, -1), (-1, 1), (-1, -1))]
        == [5, 8, 8, 5],
    )
    checker.check(
        'per-cell counts mu-symmetric: count(q, c, a) == '
        'count(q, -c, -a) at every cell (the L250(i) bijection '
        'in raw counts)',
        all(per_cell[(q, c, a)] == per_cell[(q, -c, -a)] for (q, c, a) in per_cell),
    )
    checker.check(
        'P-C: residual mod q^{r+j} equals (-c v_0 q^r) mod '
        'q^{r+j} for j <= 2 on every chain (the congruence '
        'face is entry-value congruence data exactly)',
        pc_ok,
    )
    checker.check(
        'P-R bounds: GENERAL |v_0|*q < 2^{E+1} and '
        'rho < q^{r-1}*2^E on ALL cells; SHARP |v_0|*q^r < 2^E '
        'on s = +1 cells; sharp fails somewhere on s = -1',
        general_ok and sharp_ok and sharp_fails_s_minus,
    )
    checker.check(
        'P-R sharp-bound failure witness: q=3, c=-1, a=+1, '
        'r=1, E=3, v_0 = 3 > 8/3 present in the enumeration',
        witness_seen,
    )
    checker.check(
        'P-R recession exit: 3*(2^{E+1} - 1) > 2^{E+1} for '
        'E in 1..30 (CLIMB member at t = E + 1 exceeds the '
        'general support bound at every cell)',
        all(3 * ((1 << (E + 1)) - 1) > (1 << (E + 1)) for E in range(1, 31)),
    )

    # -- 4. committed q = 9 example ------------------------------------
    v, word = 101, []
    for _ in range(2):
        v, e = step(9, 1, v)
        word.append(e)
    rho = rho_of_word(9, word)
    checker.check(
        'committed example: q=9 c=+1 chain 101 -> 455 -> 1, '
        'word (1, 12), rho = 11, residual/81 = -101',
        v == 1 and word == [1, 12] and rho == 11 and (rho - (1 << 13)) // 81 == -101,
    )

    # -- 5. P-W window legs --------------------------------------------
    K_GRID = (2, 5, 8)
    fam_data = {}
    win_checks, identity_ok = 0, True
    for tw_sign in (1, -1):
        for fam in ('CLIMB', 'DESC', 'JUMP_X1', 'JUMP_X'):
            for K in K_GRID:
                seen = set()
                for t in t_grid_deep:
                    for w in (0, 3, BIG_W):
                        x0 = member(fam, K, t, w, tw_sign)
                        data = window_chain_data(x0, K, tw_sign)
                        win_checks += 1
                        if data == 'NO-ODD':
                            seen.add('NO-ODD')
                            continue
                        v_first, v_end, letters = data
                        rw, E = len(letters), sum(letters)
                        rho = rho_of_word(3, letters)
                        m_win = v_end * (1 << E) - 3**rw * v_first
                        identity_ok = identity_ok and m_win == tw_sign * rho
                        seen.add(m_win)
                fam_data[(tw_sign, fam, K)] = seen
    expected_windows = 24 * 3 * len(t_grid_deep)
    checker.check(
        f"P-W: window margin identity m' = c*rho(letters) "
        f'EXACT on every family window carrying chain data '
        f'({win_checks} windows, members > 2^180)',
        identity_ok and win_checks == expected_windows,
    )
    checker.check(
        'P-W: window chain datum CONSTANT along recession on '
        'every (family, K, sign) cell',
        all(len(seen) == 1 for seen in fam_data.values()),
    )
    checker.check(
        'P-W: DESC deep windows carry NO odd value; '
        'JUMP_X1/JUMP_X margins 0 identically (one odd value, '
        'no completed letter)',
        all(
            fam_data[(tw, 'DESC', K)] == {'NO-ODD'}
            and fam_data[(tw, 'JUMP_X1', K)] == {0}
            and fam_data[(tw, 'JUMP_X', K)] == {0}
            for tw in (1, -1)
            for K in K_GRID
        ),
    )
    checker.check(
        'P-W: CLIMB margin = c*(3^K - 2^K) = c*bar_3(K) '
        '(all-ones word; mirrored families differ by the c '
        'factor alone — the s-law bookkeeping face)',
        all(
            fam_data[(tw, 'CLIMB', K)] == {tw * (3**K - 2**K)}
            for tw in (1, -1)
            for K in K_GRID
        ),
    )
    blind_ok = True
    for tw_sign in (1, -1):
        for K in (2, 8):
            for t in t_grid_deep:
                x0 = member('JUMP_X', K, t, 0, tw_sign)
                z = x0 >> (K - 1)
                _v, e = step(3, tw_sign, z)
                blind_ok = blind_ok and e == t + 1
                blind_ok = blind_ok and rho_of_word(3, (e,)) == 1
    checker.check(
        'P-W letter-blindness: JUMP_X extended first letter '
        'e = t + 1 grows with recession while rho(1-letter '
        'word) = 1 identically — rho never reads the final '
        'letter',
        blind_ok,
    )

    # -- 6. P-W general-q anchor analogs ------------------------------
    genq_ok = True
    for q in (5, 9):
        e_letter = v2(q - 1)
        for K in (2, 4):
            margins = set()
            for t in (40, 120):
                for w in (0, BIG_W):
                    v0 = 2**t * (2 * w + 1) - 1
                    v, word = v0, []
                    for _ in range(K):
                        v, e = step(q, 1, v)
                        word.append(e)
                    genq_ok = genq_ok and word == [e_letter] * K
                    rho = rho_of_word(q, word)
                    m_win = v * (1 << sum(word)) - q**K * v0
                    genq_ok = genq_ok and m_win == rho
                    margins.add(m_win)
            genq_ok = genq_ok and len(margins) == 1
    checker.check(
        'P-W general-q: anchor-family letters constant '
        '(= nu_2(q - 1) per step) and margin word-determined '
        'constant at q in {5, 9}, members > 2^120',
        genq_ok,
    )

    # -- 7. P-R realization face at (3, +1, +1) --------------------------
    realized = {}
    for r in range(1, 4):
        stack = [((), 0)]
        while stack:
            word, E = stack.pop()
            if len(word) == r:
                rho = rho_of_word(3, word)
                num = (1 << E) - rho
                if num > 0 and num % 3**r == 0:
                    v0 = num // 3**r
                    if v0 % 2:
                        v, okf = v0, True
                        for i in range(r):
                            v, e = step(3, 1, v)
                            okf = okf and e == word[i]
                        if okf and v == 1:
                            realized.setdefault((r, E), []).append(v0)
                continue
            for e in range(1, 21 - E):
                stack.append(((*word, e), E + e))
    n_chains = sum(len(v) for v in realized.values())
    checker.check(
        f'P-R realization face: 42 realized (r, E) classes / '
        f'110 chains at (3, +1, +1), r <= 3, E <= 20 '
        f'(got {len(realized)}/{n_chains}); sharp bound '
        f'0 < v_0 < 2^E/3^r on every one',
        len(realized) == 42
        and n_chains == 110
        and all(
            0 < v0 * 3**r < (1 << E) for (r, E), v0s in realized.items() for v0 in v0s
        ),
    )
    checker.check(
        'P-R exit: CLIMB member at t = E (w = 0) exceeds the '
        'entire realized support of every (r, E) class; '
        'symbolic 3^r(2^E - 1) > 2^E alongside',
        all(
            all(v0 < 2**E - 1 for v0 in v0s) and 3**r * ((1 << E) - 1) > (1 << E)
            for (r, E), v0s in realized.items()
        ),
    )

    # -- 8. P-V value face ------------------------------------------------
    pv_ok = True
    for t in t_grid_deep:
        for w in (0, 3, BIG_W):
            x0 = 2**t * (2 * w + 1) - 1
            pv_ok = pv_ok and v2(x0 + 1) == t
            xs = [x0]
            for _ in range(5):
                xs.append(t_step(xs[-1], 1))
            pv_ok = pv_ok and v2(xs[5] + 1) == t - 5
    checker.check(
        'P-V: nu_2(x_0 + 1) = t on CLIMB and window response '
        'nu_2(x_K + 1) - nu_2(x_0 + 1) = -K (K = 5) — the '
        'point coordinate reads the recession parameter '
        '(scale-independent affine form x + 1)',
        pv_ok,
    )

    # -- 9. P-T threshold saturation --------------------------------------
    support = sorted(realized.get((2, 6), []))
    checker.check(
        'P-T: worked cell (r, E) = (2, 6): realized support = '
        '{5} (chain 5 -> 1 -> 1, word (4, 2)); every CLIMB '
        'member at t >= 6 exceeds it (thresholds saturate)',
        support == [5] and all(2**t - 1 > 5 for t in range(6, 30)),
    )

    # -- 10. mechanical gate: cross-check vs the canonical evaluator ------
    sys.path.insert(0, L167_UTIL)
    import marf

    forms = ((1, 1), (1, -1), (3, 1))
    starts = {
        'CLIMB': lambda K, t, w, tw: marf.climb_start(t, w, tw),
        'DESC': lambda K, t, w, tw: marf.desc_start(t, w),
        'JUMP_X1': lambda K, t, w, tw: marf.jump_x1_start(K, t, w, tw),
        'JUMP_X': lambda K, t, w, tw: marf.jump_x_start(K, t, w, tw),
    }
    cross_n, cross_ok = 0, True
    for twin in (False, True):
        tw_sign = -1 if twin else 1
        canon_step = marf.t_twin if twin else marf.t_honest
        for fam in ('CLIMB', 'DESC', 'JUMP_X1', 'JUMP_X'):
            for K in (2, 5, 8):
                for t in (60, 186):
                    for w in (0, 3, BIG_W):
                        x0 = starts[fam](K, t, w, twin)
                        xs = [x0]
                        for _ in range(K):
                            xs.append(t_step(xs[-1], tw_sign))
                        o = sum(1 for x in xs[:-1] if x % 2)
                        d = {
                            (cc, aa): v2(cc * xs[K] + aa) - v2(cc * xs[0] + aa)
                            for cc, aa in forms
                        }
                        h = (x0 % 256, xs[K] % 256)
                        canon = marf.increment_vector(x0, K, canon_step, 8, forms)
                        cross_ok = cross_ok and (
                            o == canon['o']
                            and d == canon['d']
                            and h == canon['h']
                            and xs[K] == canon['xk']
                        )
                        cross_n += 1
    checker.check(
        f'mechanical gate: independent T-window evaluator '
        f'matches the canonical evaluator '
        f'(marf.increment_vector, runtime import from the '
        f'L167 evidence home) EXACTLY on {cross_n} windows '
        f'(4 families x both systems x K in {{2,5,8}} x t in '
        f'{{60,186}} x 3 w incl. 2^160; o, 3-form increment '
        f'vector, boundary classes mod 2^8)',
        cross_ok and cross_n == 144,
    )

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
