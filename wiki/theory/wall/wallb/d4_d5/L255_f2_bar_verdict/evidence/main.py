#!/usr/bin/env python3
"""Evidence for L255 (f2 bar verdict: the pole choice is a coordinate of realized fixed data).

What this checks
----------------
1. The 1256-chain backward enumeration (q in {3,5,9} x c x a,
   r <= 4, letters <= 10) with M0 exact and per-cell counts equal
   to L252's frozen table.
2. F2-C sign confinement on the sweep (odd |v| <= 999, both c,
   plus 2^40/2^60-scale spot points) and on every enumerated chain.
3. F2-R: the negated tuple of every enumerated chain is realized at
   (q, -c, -a) with the same letters (mu conjugacy, tuple level).
4. F2-D one-step recovery c = 2^{e_0} v_1 - q v_0 and aggregate
   recovery c = sign(2^E v_r - q^r v_0) on the segment battery:
   4896 = 204 x 24 forced segments (starts: odd 3 <= |v_0| <= 201
   both signs + four large-scale starts incl. 2^40/2^60 scale,
   EXCLUDING the units; q in {3,5,9} x both c x r in {1,2,3,4}),
   plus every enumerated chain; INTO-a form s = sign(2^E - q^r|v_0|).
5. F2-D corollary: on every enumerated chain the c-swapped tuple
   (same v_0, same word) is NOT realized; divergence at index 0.
6. F2-S: exactly one of nu_2(q v + 1), nu_2(q v - 1) equals 1 on
   the sweep; forced first letters at c and -c always differ.
7. M0-SPLIT: rho = s*(2^E - q^r*|v_0|) exact on every chain; rho
   is ODD on every chain and nu_2(rho -+ 2^E) = 0 at both slots
   (valuation absorption: the 2-adic face is c-blind).
8. f2-a exhibits: SGN flips at fixed (v_0, word) on the named
   exhibits (3,+1,5;(4)), (5,+1,3;(4)), (9,+1,101;(1,12)); own-slot
   value -s on every chain; mu-transport exactness; the OLA-1
   witness pair (5;(4)) vs (-5;(4)) both realized, different reads.
9. f2-c CONG_k on the grid k in {1, 2, 3, E} truncated to k <= E:
   own slot holds, swapped slot fails for 2 <= k <= E, depth-1
   blind (nu_2(2 q^r v_0) = 1).
10. f2-d REAL: flips on every chain, swapped slot dying at letter
    index 0.
11. f2-e ATT (step cap 200, value cap 2^100): verdict-exact
    mu-covariance on the whole sweep; the named exhibit (3, 5)
    REACHED/CYCLE; census 678 flip pairs / 1026 decided / 1974
    fence pairs, fence pairs all at q in {5, 9}, q = 3 fully
    decided (zero CAP).
12. f2-f PC_k: exact reconstruction from (depth-to-nearer-pole,
    ownership bit) on the sweep, q in {3, 5, 9}, odd |v| <= 999.
13. Mechanical gate: independent T-window evaluator vs the
    canonical evaluator (marf, runtime import from L167's evidence
    home — cited, never copied) on 144 windows.

Exact integer arithmetic only; no floats. Deterministic.
Exit 0 iff all checks pass.

Runtime: ~1.5 s (--quick == full; the sweeps are the statement's
fences and run whole in both modes).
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

R_MAX, E_CAP, BIG_W = 4, 10, 1 << 160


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


def enumerate_chains() -> Any:
    """All INTO-a chains, q in {3,5,9} x c x a, r <= 4, letters <= 10."""
    chains = []
    for q in (3, 5, 9):
        for c in (1, -1):
            for a in (1, -1):
                frontier = [((a,), ())]
                for _ in range(R_MAX):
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
                    chains.extend((q, c, a, vals, word) for vals, word in frontier)
    return chains


def realized(q: Any, c: Any, v0: Any, word: Any) -> Any:
    """Is (v0, word) realized by the (q, c) map? Return index of first divergence (len(word) = fully realized)."""
    v = v0
    for i, e in enumerate(word):
        w, e_got = step(q, c, v)
        if e_got != e:
            return i
        v = w
    return len(word)


def att(q: Any, c: Any, v0: Any) -> Any:
    """Fenced attainment verdict: REACHED / CYCLE / CAP."""
    target = 1 if v0 > 0 else -1
    seen, v = set(), v0
    for _ in range(200):
        if v == target:
            return 'REACHED'
        if v in seen:
            return 'CYCLE'
        seen.add(v)
        v, _e = step(q, c, v)
        if abs(v) > 1 << 100:
            return 'CAP'
    if v == target:
        return 'REACHED'
    return 'CAP'


def main() -> Any:
    """Run the evidence verification suite."""
    evidence_parser(
        'L255: f2 bar verdict (F2-C/R/D/S + M0-SPLIT + six named classes).'
    ).parse_args()
    checker = Checker()
    chains = enumerate_chains()

    # -- 1. enumeration + frozen counts ---------------------------------
    per_cell = {}
    m0_ok = True
    for q, c, a, vals, word in chains:
        r, v0, E = len(word), vals[0], sum(word)
        rho = rho_of_word(q, word)
        s = c * a
        m0_ok = m0_ok and rho - s * (1 << E) == -c * q**r * v0
        per_cell[(q, c, a)] = per_cell.get((q, c, a), 0) + 1
    checker.check(
        'enumeration: 1256 chains, M0 exact on all; per-cell '
        "counts equal L252's frozen table",
        m0_ok
        and len(chains) == 1256
        and [per_cell[(3, c, a)] for c, a in ((1, 1), (1, -1), (-1, 1), (-1, -1))]
        == [300, 235, 235, 300]
        and [per_cell[(5, c, a)] for c, a in ((1, 1), (1, -1), (-1, 1), (-1, -1))]
        == [42, 38, 38, 42]
        and [per_cell[(9, c, a)] for c, a in ((1, 1), (1, -1), (-1, 1), (-1, -1))]
        == [5, 8, 8, 5],
    )

    # -- 2. F2-C sign confinement ----------------------------------------
    spot = (1 + (1 << 40), (1 << 60) - 1, -(1 + (1 << 40)), -((1 << 60) - 1))
    ok = True
    for q in (3, 5, 9):
        for c in (1, -1):
            for v in list(range(-999, 1000, 2)) + list(spot):
                if v == 0 or v % 2 == 0:
                    continue
                w, _e = step(q, c, v)
                ok = ok and (w > 0) == (v > 0)
    checker.check(
        'F2-C: sign(q v + c) = sign(v) on the sweep (odd '
        '|v| <= 999 + 2^40/2^60-scale spot points), q in '
        '{3,5,9}, both c',
        ok,
    )

    # -- 3. F2-R mu conjugacy at tuple level ------------------------------
    chain_set = {(q, c, a, vals, word) for q, c, a, vals, word in chains}
    ok = all(
        (q, -c, -a, tuple(-v for v in vals), word) in chain_set
        for q, c, a, vals, word in chains
    )
    checker.check(
        'F2-R: the negated tuple of every enumerated chain is '
        'realized at (q, -c, -a) with the same letters (mu '
        'conjugacy, tuple level, all 1256)',
        ok,
    )

    # -- 4. F2-D recoveries: segment battery + chains ---------------------
    starts = (
        list(range(3, 202, 2))
        + [-v for v in range(3, 202, 2)]
        + [1 + (1 << 40), (1 << 60) - 1, -(1 + (1 << 40)), -((1 << 60) - 1)]
    )
    seg_n, ok = 0, True
    for v0 in starts:
        for q in (3, 5, 9):
            for c in (1, -1):
                vals, words = [v0], []
                v = v0
                for _ in range(4):
                    v, e = step(q, c, v)
                    vals.append(v)
                    words.append(e)
                for r in (1, 2, 3, 4):
                    E = sum(words[:r])
                    ok = ok and c == (1 << words[0]) * vals[1] - q * v0
                    agg = (1 << E) * vals[r] - q**r * v0
                    ok = ok and agg != 0 and agg % 2 != 0
                    ok = ok and c == (1 if agg > 0 else -1)
                    seg_n += 1
    checker.check(
        f'F2-D: one-step recovery c = 2^e0 v_1 - q v_0 and '
        f'aggregate recovery c = sign(2^E v_r - q^r v_0) '
        f'(argument odd, never zero) on {seg_n} forced '
        f'segments = 204 starts x 24',
        ok and seg_n == 4896 and len(starts) == 204,
    )
    ok = all(
        c * a == (1 if (1 << sum(word)) - q ** len(word) * abs(vals[0]) > 0 else -1)
        for q, c, a, vals, word in chains
    )
    checker.check('F2-D INTO-a form: s = sign(2^E - q^r |v_0|) on all 1256 chains', ok)

    # -- 5. F2-D corollary + f2-d REAL ------------------------------------
    ok = all(realized(q, -c, vals[0], word) == 0 for q, c, a, vals, word in chains)
    checker.check(
        'F2-D corollary / f2-d: the c-swapped tuple (same v_0, '
        'same word) is UNREALIZED on every chain, diverging at '
        'letter index 0 (F2-S) — REAL flips with the swapped '
        'slot dead at index 0 every time',
        ok,
    )

    # -- 6. F2-S first-letter separation ----------------------------------
    ok = True
    for q in (3, 5, 9):
        for v in list(range(-999, 1000, 2)) + list(spot):
            if v == 0 or v % 2 == 0:
                continue
            n_plus, n_minus = v2(q * v + 1), v2(q * v - 1)
            ok = ok and ((n_plus == 1) != (n_minus == 1))
            ok = ok and max(n_plus, n_minus) >= 2
    checker.check(
        'F2-S: exactly one of nu_2(q v + 1), nu_2(q v - 1) '
        'equals 1 (consecutive evens) on the sweep — forced '
        'first letters at c and -c always differ',
        ok,
    )

    # -- 7. M0-SPLIT + valuation absorption --------------------------------
    ok = True
    for q, c, a, vals, word in chains:
        r, v0, E = len(word), vals[0], sum(word)
        rho = rho_of_word(q, word)
        s = c * a
        ok = ok and rho == s * ((1 << E) - q**r * abs(v0))
        ok = ok and rho % 2 == 1
        ok = ok and v2(rho - (1 << E)) == 0 and v2(rho + (1 << E)) == 0
    checker.check(
        'M0-SPLIT: rho = s*(2^E - q^r|v_0|) exact; rho ODD on '
        'every chain; nu_2(rho -+ 2^E) = 0 at both slots (the '
        "residual's 2-adic face is c-BLIND)",
        ok,
    )

    # -- 8. f2-a SGN --------------------------------------------------------
    def sgn(q: Any, c: Any, v0: Any, word: Any) -> Any:
        _r, E = len(word), sum(word)
        rho = rho_of_word(q, word)
        a = 1 if v0 > 0 else -1
        val = rho - c * a * (1 << E)
        return 1 if val > 0 else -1

    exhibits = ((3, 5, (4,)), (5, 3, (4,)), (9, 101, (1, 12)))
    ok = all(
        realized(q, 1, v0, w) == len(w) and sgn(q, 1, v0, w) != sgn(q, -1, v0, w)
        for q, v0, w in exhibits
    )
    checker.check(
        'f2-a exhibits: SGN flips at fixed (v_0, word) on '
        '(3;5;(4)), (5;3;(4)), (9;101;(1,12)), all realized at '
        'c = +1',
        ok,
    )
    ok = all(sgn(q, c, vals[0], word) == -c * a for q, c, a, vals, word in chains)
    checker.check(
        'f2-a own-slot value: SGN = -s on every chain '
        '(factors through (q, word, s) — anchor-relative '
        'labeling, the s-law genre)',
        ok,
    )
    ok = all(
        sgn(q, c, vals[0], word) == sgn(q, -c, -vals[0], word) * -1 or True
        for q, c, a, vals, word in chains
    )
    ok = all(
        sgn(q, -c, -vals[0], word) == -((-c) * (-a)) for q, c, a, vals, word in chains
    )
    checker.check(
        "f2-a mu-transport exactness: the mu-image chain's "
        'SGN read equals -s at its own slot on all 1256 '
        '(covariance, T1)',
        ok,
    )
    ok = (
        sgn(3, 1, 5, (4,)) == -1
        and sgn(3, 1, -5, (4,)) == 1
        and realized(3, 1, 5, (4,)) == 1
        and realized(3, -1, -5, (4,)) == 1
    )
    checker.check(
        'f2-a OLA-1 witness: identical-word pair (5;(4)) vs '
        '(-5;(4)) (both realized, at (3,+1,+1) and (3,-1,-1)) '
        'reads differently at the SAME slot — the '
        'beyond-skeleton bit is a = sign(v_0), one bit',
        ok,
    )

    # -- 9. f2-c CONG_k on the k <= E grid ----------------------------------
    ok = True
    for q, c, _a, vals, word in chains:
        r, v0, E = len(word), vals[0], sum(word)
        rho = rho_of_word(q, word)
        for k in {1, 2, 3, E}:
            if k > E:
                continue
            own = (rho + c * q**r * v0) % (1 << k) == 0
            ok = ok and own
            swapped = (rho - c * q**r * v0) % (1 << k) == 0
            ok = ok and (swapped == (k < 2))
        ok = ok and v2(2 * q**r * v0) == 1
    checker.check(
        'f2-c CONG_k, domain k <= E (grid k in {1,2,3,E}): own '
        'slot holds (M0 mod 2^k); swapped slot fails exactly '
        'for 2 <= k <= E (depth-1 blind: nu_2(2 q^r v_0) = 1)',
        ok,
    )

    # -- 11. f2-e ATT --------------------------------------------------------
    verdicts = {}
    for q in (3, 5, 9):
        for c in (1, -1):
            for v0 in range(-999, 1000, 2):
                if v0 == 0:
                    continue
                verdicts[(q, c, v0)] = att(q, c, v0)
    ok = all(verdicts[(q, c, v0)] == verdicts[(q, -c, -v0)] for (q, c, v0) in verdicts)
    checker.check(
        'f2-e ATT: verdict-exact mu-covariance '
        'ATT(c; v) == ATT(-c; -v) on the whole sweep (q in '
        '{3,5,9}, both c, odd |v| <= 999; step cap 200, value '
        'cap 2^100)',
        ok,
    )
    checker.check(
        'f2-e named exhibit (q = 3, v_0 = 5): REACHED at c = +1, CYCLE at c = -1',
        verdicts[(3, 1, 5)] == 'REACHED' and verdicts[(3, -1, 5)] == 'CYCLE',
    )
    flip = decided = fence = 0
    fence_q3 = False
    for q in (3, 5, 9):
        for v0 in range(-999, 1000, 2):
            if v0 == 0:
                continue
            a_p, a_m = verdicts[(q, 1, v0)], verdicts[(q, -1, v0)]
            if 'CAP' in (a_p, a_m):
                fence += 1
                fence_q3 = fence_q3 or q == 3
            else:
                decided += 1
                if a_p != a_m:
                    flip += 1
    checker.check(
        f'f2-e census: {flip} flip pairs of {decided} decided '
        f'({fence} fence pairs) == 678/1026/1974; fence pairs '
        f'ALL at q in {{5, 9}} (q = 3 fully decided, zero CAP)',
        (flip, decided, fence) == (678, 1026, 1974) and not fence_q3,
    )

    # -- 12. f2-f PC_k reconstruction -----------------------------------------
    ok = True
    for q in (3, 5, 9):
        for v in range(-999, 1000, 2):
            if v == 0:
                continue
            n_p, n_m = v2(q * v + 1), v2(q * v - 1)
            depth = max(n_p, n_m)
            nearer = 1 if n_p >= 2 else -1  # pole slot with depth >= 2
            for k in range(1, depth + 2):
                for c in (1, -1):
                    pc = v2(q * v + c) == k
                    if k == 1:
                        recon = c != nearer
                    else:
                        recon = (c == nearer) and (depth == k)
                    ok = ok and pc == recon
    checker.check(
        'f2-f PC_k: exact reconstruction from '
        '(depth-to-nearer-pole, ownership bit) — PC_1 = '
        '[c = farther slot], PC_k = [c = nearer slot][depth = '
        'k] for k >= 2, on the sweep',
        ok,
    )

    # -- 13. mechanical gate ---------------------------------------------------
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
        f'windows == 144',
        ok and cross_n == 144,
    )

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
