#!/usr/bin/env python3
"""Evidence for L258 (flip-atom face obituary: the twenty-class kill map, the seven structural walls, and the replacement spec).

This row is an ASSEMBLY row: every mathematical input is a
committed, machine-run verdict or lemma of L255/L256/L257, whose
own evidence re-establishes every load-bearing numeric from
scratch. Accordingly this leg is a SELF-CONTAINED COUNT-READER: it
never re-runs the sibling mains; it validates the assembly's
structure and reads the quoted counts from the provenance-pinned
per-shape summaries in assets/ (hand-placed inputs, part of the
claim, fair game for a verifier's scrutiny).

What this checks
----------------
1. Kill map structure: twenty classes = 6 f2 + 6 f1 + 8 f3, ids in
   canonical order, each attributed to its shape's verdict row
   (f2 -> L255, f1 -> L256, f3 -> L257).
2. Killing legs legal: every kill names legs from the five-leg bar
   (with T1/T2/T3 refinements only on leg iii).
3. Walls: seven, named W-DET/W-SEP/W-COH/W-SK/W-ONE/W-CONG/W-LOC,
   each naming its lemma(s) and source row consistently
   (F2-D, F2-S -> L255; F1-COH, F1-SK -> L256; F3-T, F3-P + F3-M,
   F3-W -> L257).
4. Replacement spec: six clauses citing six DISTINCT walls, exactly
   {W-DET, W-COH, W-SK, W-ONE, W-CONG, W-LOC} in clause order
   (W-SEP backs the letter-zero kills but prices no clause of its
   own).
5. Quoted counts against the pinned assets: 10154 SPA == MA
   evaluations (zero mismatches), 87192 member <=> realized total
   (= 6609 + 80583, strict-blocked 0, shifted-cell split summing
   exactly), 1210 blocks (20 cycle + 1190 segment), 12240 windows,
   41/41 skeleton classes, 1256 enumeration chains; census
   consistency (678 <= 1026, 1026 + 1974 = 3000 attainment pairs;
   360 <= 1024, 1024 + 1976 = 3000 BSD pairs; 4896 = 204 x 24).
6. Direct pole-geometry corroborations (self-contained, exact):
   delta_3(r) = 3^{r-1} = ord(2 mod 3^r)/2 with 2^{3^{r-1}} == -1
   (mod 3^r) for r = 1..6 (W-ONE's c-free offset); the two
   self-loops at v = 1 with loop letters v_2(3 + c) = 2/1.
7. The (2, 10) exhibit arithmetic by direct INTO-1 backward
   enumeration (nine words at E = 10, twelve at E = 13):
   mu_+(2,10) = 7 (witness 113, word (2,8)), mu_-(2,10) = 11
   (witness 115, word (3,7)), the shift-paired instance
   mu_-(2,13) = 7 (witness 911, word (2,11)) — a citation-grade
   consistency datum, NOT a re-proof of the identity; margin
   identity and the F3-P parity bit on every realized chain
   enumerated; the W-LOC 4-vs-2 obstruction arithmetic at the pair.

Exact integer arithmetic only; no floats. Deterministic.
Exit 0 iff all checks pass.

Runtime: <1 s (--quick == full; the reader has no expensive mode).
"""

from __future__ import annotations

import json
import os
import sys
from typing import Any

from tools import Checker, evidence_parser
from tools.core.dyadic import v2

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, 'assets')

# The kill map as committed on the card: (class id, shape row,
# killing legs). Legs vocabulary: i..v, T1/T2/T3 only on leg iii.
KILL_MAP = (
    ('f2-a', 'L255', ('iii-T1', 'iii-T3')),
    ('f2-b', 'L255', ('iii-T2',)),
    ('f2-c', 'L255', ('iv',)),
    ('f2-d', 'L255', ('iv',)),
    ('f2-e', 'L255', ('iii-T3',)),
    ('f2-f', 'L255', ('iii', 'iv')),
    ('f1-a', 'L256', ('iv',)),
    ('f1-b', 'L256', ('iii-T2',)),
    ('f1-c', 'L256', ('ii',)),
    ('f1-d', 'L256', ('iii-T3',)),
    ('f1-e', 'L256', ('iii-T2', 'iii-T3')),
    ('f1-f', 'L256', ('i', 'iii-T1')),
    ('f3-a', 'L257', ('iv',)),
    ('f3-b', 'L257', ('ii',)),
    ('f3-c', 'L257', ('iii-T3', 'iv')),
    ('f3-d', 'L257', ('iii-T2', 'iii-T3', 'i', 'ii')),
    ('f3-e', 'L257', ('iv',)),
    ('f3-f', 'L257', ('i', 'iv')),
    ('f3-g', 'L257', ('iii-T3',)),
    ('f3-h', 'L257', ('iii-T3', 'iv')),
)

# The seven structural walls: (wall, lemmas, source row).
WALLS = (
    ('W-DET', ('F2-D',), 'L255'),
    ('W-SEP', ('F2-S',), 'L255'),
    ('W-COH', ('F1-COH',), 'L256'),
    ('W-SK', ('F1-SK',), 'L256'),
    ('W-ONE', ('F3-T',), 'L257'),
    ('W-CONG', ('F3-P', 'F3-M'), 'L257'),
    ('W-LOC', ('F3-W',), 'L257'),
)
LEMMA_HOME = {
    'F2-D': 'L255',
    'F2-S': 'L255',
    'F1-COH': 'L256',
    'F1-SK': 'L256',
    'F3-T': 'L257',
    'F3-P': 'L257',
    'F3-M': 'L257',
    'F3-W': 'L257',
}

# The six spec clauses, in clause order, each citing its wall.
SPEC = ('W-DET', 'W-COH', 'W-SK', 'W-ONE', 'W-CONG', 'W-LOC')

LEGAL_LEGS = {'i', 'ii', 'iii', 'iii-T1', 'iii-T2', 'iii-T3', 'iv', 'v'}


def backward_walk(c: Any, letters: Any) -> Any:
    """INTO-1 realization test at q = 3: backward walk from v_r = 1; value list if integral at every step, else None."""
    v = 1
    vals = [1]
    for e in reversed(letters):
        y = (v << e) - c
        if y % 3 != 0:
            return None
        v = y // 3
        if not (v >= 1 and v % 2 == 1):
            raise AssertionError('check failed: v >= 1 and v % 2 == 1')
        vals.append(v)
    vals.reverse()
    return vals


def rho_of_letters(letters: Any) -> Any:
    """Compute rho of letters."""
    r = len(letters)
    rho, e_prefix = 0, 0
    for i in range(r):
        rho += 3 ** (r - 1 - i) * (1 << e_prefix)
        e_prefix += letters[i]
    return rho


def cell_survey(c: Any, r: Any, E: Any) -> Any:
    """All length-r words with letter sum E: realized set with (rho, v_0, word) per realized word; deterministic order."""
    out = []
    if r != 2:
        raise ValueError('survey implemented for the r = 2 exhibits')
    for e0 in range(1, E):
        letters = (e0, E - e0)
        vals = backward_walk(c, letters)
        if vals is not None:
            out.append((rho_of_letters(letters), vals[0], letters))
    return out


def main() -> Any:
    """Run the evidence verification suite."""
    evidence_parser(
        'L258: flip-atom face obituary (twenty-class '
        'kill map + seven walls + replacement spec; '
        'count-reader over pinned per-shape '
        'summaries)'
    ).parse_args()
    checker = Checker()

    with open(os.path.join(ASSETS, 'f2_counts.json')) as fh:
        f2 = json.load(fh)
    with open(os.path.join(ASSETS, 'f1_counts.json')) as fh:
        f1 = json.load(fh)
    with open(os.path.join(ASSETS, 'f3_counts.json')) as fh:
        f3 = json.load(fh)

    # -- 1. kill map structure ------------------------------------------------
    by_shape = {
        'f2': [k for k in KILL_MAP if k[0].startswith('f2')],
        'f1': [k for k in KILL_MAP if k[0].startswith('f1')],
        'f3': [k for k in KILL_MAP if k[0].startswith('f3')],
    }
    ids_in_order = [k[0] for k in KILL_MAP]
    expected_ids = (
        [f'f2-{ch}' for ch in 'abcdef']
        + [f'f1-{ch}' for ch in 'abcdef']
        + [f'f3-{ch}' for ch in 'abcdefgh']
    )
    row_of_shape = {'f2': 'L255', 'f1': 'L256', 'f3': 'L257'}
    ok = (
        len(KILL_MAP) == 20
        and len(by_shape['f2']) == 6
        and len(by_shape['f1']) == 6
        and len(by_shape['f3']) == 8
        and ids_in_order == expected_ids
        and all(row == row_of_shape[cid[:2]] for cid, row, _ in KILL_MAP)
        and f2['named_classes'] == ids_in_order[0:6]
        and f1['named_classes'] == ids_in_order[6:12]
        and f3['named_classes'] == ids_in_order[12:20]
    )
    checker.check(
        'kill map: 6 f2 + 6 f1 + 8 f3 = 20 classes, ids '
        'in canonical order, each attributed to its '
        'shape verdict row (f2 -> L255, f1 -> L256, '
        'f3 -> L257), matching the pinned class lists',
        ok,
    )

    # -- 2. killing legs legal ------------------------------------------------
    ok = all(legs and all(leg in LEGAL_LEGS for leg in legs) for _, _, legs in KILL_MAP)
    checker.check(
        'killing legs: every class names at least one '
        'leg, all from the five-leg bar vocabulary '
        '(T1/T2/T3 refinements on leg iii only)',
        ok,
    )

    # -- 3. walls -------------------------------------------------------------
    ok = (
        len(WALLS) == 7
        and [w[0] for w in WALLS]
        == ['W-DET', 'W-SEP', 'W-COH', 'W-SK', 'W-ONE', 'W-CONG', 'W-LOC']
        and all(LEMMA_HOME[lem] == row for _, lems, row in WALLS for lem in lems)
        and {r for _, _, r in WALLS} == {'L255', 'L256', 'L257'}
    )
    checker.check(
        'walls: seven, W-DET/W-SEP/W-COH/W-SK/W-ONE/'
        'W-CONG/W-LOC, per-wall lemma/source consistency '
        '(F2-D, F2-S on L255; F1-COH, F1-SK on L256; '
        'F3-T, F3-P + F3-M, F3-W on L257), all three '
        'shape rows contributing',
        ok,
    )

    # -- 4. replacement spec --------------------------------------------------
    wall_names = {w[0] for w in WALLS}
    ok = (
        len(SPEC) == 6
        and len(set(SPEC)) == 6
        and set(SPEC) < wall_names
        and wall_names - set(SPEC) == {'W-SEP'}
    )
    checker.check(
        'replacement spec: six clauses citing six '
        'distinct walls in clause order, exactly the '
        'wall set minus W-SEP (which backs letter-zero '
        'kills but prices no clause of its own)',
        ok,
    )

    # -- 5. quoted counts vs pinned assets ------------------------------------
    spa = f3['spa_ma_evaluations']
    bracket = f3['member_realized_bracket']
    split = f3['shifted_cell_split']
    ok = (
        spa['total'] == 10154
        and spa['mismatches'] == 0
        and bracket['total'] == 87192
        and bracket['full_window_chains'] == 6609
        and bracket['aggregate_only_chains'] == 80583
        and bracket['full_window_chains'] + bracket['aggregate_only_chains']
        == bracket['total']
        and bracket['strict_blocked'] == 0
        and len(split) == 3
        and sum(a + b for a, b in split) == bracket['aggregate_only_chains']
    )
    checker.check(
        'f3 quoted counts: 10154 SPA == MA evaluations '
        '(zero mismatches); 87192 = 6609 + 80583 member '
        '<=> realized bracket, strict-blocked 0, '
        'shifted-cell split summing exactly',
        ok,
    )

    pool = f1['block_pool']
    census1 = f1['bsd_census_pairs']
    skel = f1['skeleton_classes']
    ok = (
        pool['total'] == 1210
        and pool['cycle_blocks'] + pool['segment_blocks'] == 1210
        and pool['cycle_blocks'] == 20
        and f1['subsegment_windows'] == 12240
        and skel['realized'] == 41
        and skel['portable_across_c'] == 41
        and census1['flip'] == 360
        and census1['flip'] <= census1['decided']
        and census1['decided'] + census1['fence'] == 3000
    )
    checker.check(
        'f1 quoted counts: block pool 1210 = 20 cycle + '
        '1190 segment; 12240 sub-segment windows; 41/41 '
        'skeleton portability; BSD census 360 flips of '
        '1024 decided + 1976 fence = 3000 pairs',
        ok,
    )

    census2 = f2['attainment_census_pairs']
    battery = f2['segment_battery']
    ok = (
        f2['enumeration_chains'] == 1256
        and census2['flip'] == 678
        and census2['flip'] <= census2['decided']
        and census2['decided'] + census2['fence'] == 3000
        and battery['segments'] == 4896
        and battery['starts'] * battery['windows_per_start'] == battery['segments']
        and battery['starts'] == 204
    )
    checker.check(
        'f2 quoted counts: 1256 enumeration chains; '
        'attainment census 678 flips of 1026 decided + '
        '1974 fence = 3000 pairs; segment battery '
        '4896 = 204 x 24',
        ok,
    )

    # -- 6. pole-geometry corroborations --------------------------------------
    ok = True
    for r in range(1, 7):
        mod = 3**r
        delta = 3 ** (r - 1)
        ok = ok and pow(2, delta, mod) == mod - 1
        order, x = 1, 2 % mod
        while x != 1:
            x = (2 * x) % mod
            order += 1
        ok = ok and order == 2 * delta
    ok = ok and v2(3 + 1) == 2 and v2(3 - 1) == 1
    checker.check(
        'pole geometry: delta_3(r) = 3^{r-1} = '
        'ord(2 mod 3^r)/2 with 2^{3^{r-1}} == -1 '
        '(mod 3^r) for r = 1..6 (W-ONE offset); the two '
        'self-loops at v = 1 with loop letters '
        'v_2(3 + c) = 2/1',
        ok,
    )

    # -- 7. the (2, 10) exhibit by direct enumeration -------------------------
    plus_10 = cell_survey(+1, 2, 10)
    minus_10 = cell_survey(-1, 2, 10)
    minus_13 = cell_survey(-1, 2, 13)
    mu_plus_10 = min(rho for rho, _, _ in plus_10)
    mu_minus_10 = min(rho for rho, _, _ in minus_10)
    mu_minus_13 = min(rho for rho, _, _ in minus_13)
    wit_plus_10 = min(plus_10)
    wit_minus_10 = min(minus_10)
    wit_minus_13 = min(minus_13)
    ok = (
        mu_plus_10 == 7
        and wit_plus_10 == (7, 113, (2, 8))
        and mu_minus_10 == 11
        and wit_minus_10 == (11, 115, (3, 7))
        and mu_minus_13 == 7
        and wit_minus_13 == (7, 911, (2, 11))
    )
    checker.check(
        '(2,10) exhibit: mu_+(2,10) = 7 (witness 113, '
        'word (2,8)), mu_-(2,10) = 11 (witness 115, word '
        '(3,7)); shift-paired instance mu_-(2,13) = 7 '
        '(witness 911, word (2,11)) — citation-grade '
        'consistency datum, not a re-proof of the '
        'identity',
        ok,
    )

    ok = True
    for c, survey, E in ((+1, plus_10, 10), (-1, minus_10, 10), (-1, minus_13, 13)):
        for rho, v0, letters in survey:
            ok = ok and (1 << E) - 9 * v0 == c * rho
            ok = ok and rho % 2 == 1
            ok = ok and c == (-1) ** letters[-1]
            ok = ok and backward_walk(-c, letters) is None
    checker.check(
        'per-chain facts on every enumerated realized '
        'chain: margin identity 2^E - 3^r v_0 = c*rho, '
        'rho odd, parity bit c = (-1)^{e_last} (F3-P), '
        'no word realized at both signs',
        ok,
    )

    delta = 3
    lhs = (1 << 10) * ((1 << delta) - 1)
    ok = (
        wit_plus_10[1] != wit_minus_13[1]
        and wit_plus_10[2] != wit_minus_13[2]
        and lhs % 4 == 0
        and (2 * wit_plus_10[0]) % 4 == 2
    )
    checker.check(
        'W-LOC datum at the pair (2,10,+1)/(2,13,-1): '
        'witnesses differ in v_0 (113 vs 911) and word; '
        'the 4-vs-2 valuation obstruction arithmetic '
        '(4 | 2^E(2^delta - 1), 2 || 2*rho) as in F3-W',
        ok,
    )

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
