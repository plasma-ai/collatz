#!/usr/bin/env python3
"""Evidence for L369 (corner-cell bottom slice, no cycle minimum).

What this checks
----------------
1. Certified constants from scratch (integer atanh series, directed
   rounding, explicit tails; no floats, no remembered digits):
   Lambda = A ln 2 - K ln 3 > 0 (so Delta = 2^A - 3^K > 0),
   floor(T') = 11235001691093021257301, and the working constant
   T_lo_num = floor(T' 2^220) reproduced bit-for-bit (89 digits).
2. Band edges E_r = floor(T (1 + (2/3)^r)), r = 1..200, each
   certified farther than 2^-84 from the nearest integer (no ties);
   spot values at r = 2, 21, 31, 41 against their integer prints.
3. The first-order census on TWO independent paths -- per-band from
   the certified edges, and per-zero-run from the safe pinch
   inequality -- agreeing with each other and with the ladder
   332 / 581,384 / 26,183,104 / 168,539,064 / 1,042,488,102 /
   7,234,909,258 / 47,934,314,122 at 2^50..2^60 (and 2^64), with the
   whole-slice accounting identity (odd integers per slice = 2^(h-1))
   exact at every rung.
4. The bottom gap: the least candidate of the 2^58 slice sits at
   height 87,456,263,410,090 above the floor, zero-run length 47.
5. The kill engine (DIP/BUDGET exact-integer certificates): the full
   2^50 slice re-killed -- 332/332, zero survivors, max depth 67 --
   and the full 2^54 slice: 581,384/581,384, max depth 138 (omitted
   under --quick).
6. Controls: the genuine cycle at cell (K, A) = (2, 4) with minimum
   x = 1 is NOT killed at any legal depth (and the certificate
   false-fires one step past the legal range -- the depth bound is
   load-bearing); a depth-cap mutation at 2^50 surfaces survivors.
7. The supporting lemmas on exact small data: the crossing-time
   expansion as an exact identity (random words, exact Fractions)
   and the ones-run lemma exhaustively below 2^17.
8. The first integer above the floor lies in band r = 126, forcing
   x == -1 mod 2^127 there (settling the printed 126-vs-127 pair:
   one is the band index, the other the forced modulus exponent).

The 2^58 theorem's full kill run (1,042,488,102 candidates) is a
compiled-engine workload (order 10^11 big-integer steps; hours on
several cores); this evidence re-certifies every constant it
consumes, re-derives its certificate inequalities, and re-kills full
smaller slices with the identical discipline instead of re-running
it.  Exit 0 iff all checks pass.

Runtime: roughly 1-3 min single-core by default, depending on machine
load, for the 2^54 slice kill; ~0.2 s with --quick, which omits it,
reduced coverage. --full is accepted and runs the default.
"""

import json
import random
import sys
from fractions import Fraction
from pathlib import Path

from tools import Checker, evidence_parser

sys.path.insert(0, f'{__file__.rsplit("/", 1)[0]}/util')

from corner_kernel import (  # noqa: E402
    A, CAP, K, SB, band_census, certified_edges, kill, kill_small_cell,
    slice_candidates, t_sandwich, zrun_census,
)

FLOOR_T = 11235001691093021257301
T_LO_NUM = int(
    '18930940399825943773785868528385173381412855408591382486875'
    '209016615974114677694156619185')
EDGE_PRINTS = {
    2: 16228335776023252927213,
    21: 11237254149094126013277,
    31: 11235040752160831571957,
    41: 11235002368471697234239,
}
CENSUS = {
    50: 332,
    54: 581_384,
    56: 26_183_104,
    57: 168_539_064,
    58: 1_042_488_102,
    59: 7_234_909_258,
    60: 47_934_314_122,
    64: 85_728_330_448_803,
}
BOTTOM_GAP = 87_456_263_410_090

parser = evidence_parser(
    'L369: certified constants, censuses, and kill certificates for '
    'the corner-cell bottom slice (T, T + 2^58].')
parser.add_argument(
    '--full', action='store_true',
    help='the default full run (accepted for recorded commands)')
arguments = parser.parse_args()
checker = Checker()

# -- 1. certified constants ------------------------------------------
t_lo, t_hi, lam_lo, lam_hi = t_sandwich()
lam_e32_lo = (lam_lo * 10 ** 32) >> 520
lam_e32_hi = (lam_hi * 10 ** 32) >> 520
checker.check(
    'Lambda = A ln2 - K ln3 certified positive (Delta > 0), with '
    'floor(Lambda * 10^32) = 8900755224 on both sandwich sides (the '
    'display form 8.900755225e-23 is its rounding)',
    lam_lo > 0 and lam_e32_lo == lam_e32_hi == 8900755224)
checker.check(
    f'floor(T\') = {FLOOR_T} (sandwich endpoints agree)',
    t_lo >> SB == t_hi >> SB == FLOOR_T)
checker.check(
    'T_lo_num = floor(T\' 2^220) reproduced bit-for-bit (89 digits)',
    t_lo >> (SB - 220) == t_hi >> (SB - 220) == T_LO_NUM
    and len(str(T_LO_NUM)) == 89)

# -- 2. certified band edges -----------------------------------------
edges = certified_edges(t_lo, t_hi, 200, 84)
checker.check(
    'edges E_r, r = 1..200: floors separated, every edge farther '
    'than 2^-84 from the nearest integer', len(edges) == 200)
checker.check(
    'edge spot prints at r = 2, 21, 31, 41',
    all(edges[r] == v for r, v in EDGE_PRINTS.items()))
checker.check(
    'edges non-increasing, strictly above the floor through r = 126 '
    'and pinned to it from r = 127 on',
    all(edges[r] >= edges[r + 1] for r in range(1, 200))
    and edges[126] > edges[127] == edges[200] == FLOOR_T)

# -- 3. the census, two independent paths ----------------------------
for lg_h, expected in CENSUS.items():
    top = FLOOR_T + (1 << lg_h)
    by_band, odd_total = band_census(edges, FLOOR_T, top, 200)
    by_zrun, x_min = zrun_census(t_lo, FLOOR_T, top)
    checker.check(
        f'2^{lg_h}: census {expected:,} on both paths '
        f'(band-edge and zero-run enumerations agree)',
        by_band == by_zrun == expected)
    checker.check(
        f'2^{lg_h}: whole-slice accounting exact '
        f'({1 << (lg_h - 1):,} odd integers partitioned)',
        odd_total == 1 << (lg_h - 1))
    if lg_h == 58:
        gap = x_min - FLOOR_T
        checker.check(
            f'2^58 bottom gap: least candidate at height {BOTTOM_GAP:,}, '
            'zero-run length 47',
            gap == BOTTOM_GAP and (x_min + 1) & -(x_min + 1) == 1 << 47)

# -- 4. the kill run -------------------------------------------------


def kill_slice(lg_h, cap=CAP):
    """Kill every candidate of the slice; return (stats, survivors)."""
    top = FLOOR_T + (1 << lg_h)
    survivors, kinds, depth_max, count = [], {'DIP': 0, 'BUDGET': 0}, 0, 0
    for x in slice_candidates(t_lo, FLOOR_T, top):
        count += 1
        verdict = kill(x, T_LO_NUM, cap)
        if verdict is None:
            survivors.append(x)
        else:
            kinds[verdict[0]] += 1
            depth_max = max(depth_max, verdict[1])
    return count, kinds, depth_max, survivors


count, kinds, depth_max, survivors = kill_slice(50)
checker.check(
    f'2^50 slice killed outright: {count}/332 candidates, '
    f'0 survivors, max certificate depth 67 '
    f'(split {kinds["DIP"]} DIP + {kinds["BUDGET"]} BUDGET; the split '
    'is engine-order dependent, the totals are the invariant)',
    count == 332 and not survivors and depth_max == 67
    and kinds['DIP'] + kinds['BUDGET'] == 332)

if not arguments.quick:
    count, kinds, depth_max, survivors = kill_slice(54)
    checker.check(
        f'2^54 slice killed outright: {count:,}/581,384 candidates, '
        f'0 survivors, max certificate depth 138',
        count == 581_384 and not survivors and depth_max == 138)

# -- 5. controls ------------------------------------------------------
# positive control: cell (2, 4), Delta = 7, genuine cycle minimum 1
checker.check(
    'positive control: at cell (2, 4) the genuine cycle minimum '
    'x = 1 is NOT killed at any legal depth n <= K - 1 = 1',
    kill_small_cell(1, 2, 5, 7, cap=1) is None)
checker.check(
    'depth bound load-bearing: past the legal range the same scan '
    'false-fires at n = 2 (the certificate must never run there)',
    kill_small_cell(1, 2, 5, 7, cap=2) == ('BUDGET', 2))
mut_count, _, _, mut_survivors = kill_slice(50, cap=2)
checker.check(
    f'mutation control: depth cap 2 at 2^50 surfaces '
    f'{len(mut_survivors)} survivors (a harness that cannot fail '
    'proves nothing)',
    mut_count == 332 and len(mut_survivors) > 0)

# -- 6. supporting lemmas on exact small data -------------------------
ok_ones = True
for x in range(1, 1 << 17, 2):
    r = ((x + 1) & -(x + 1)).bit_length() - 1
    xi, letters = x, []
    for _ in range(r):
        v = (3 * xi + 1) & -(3 * xi + 1)
        letters.append(v.bit_length() - 1)
        xi = (3 * xi + 1) // v
    ok_ones &= all(a == 1 for a in letters[:-1]) and letters[-1] >= 2
checker.check(
    'ones-run lemma exhaustive below 2^17: letters open with exactly '
    'v2(x+1) - 1 ones, then a letter >= 2', ok_ones)

rng = random.Random(20260723)
ok_identity = True
for k_c in (5, 6, 7, 8):
    for _ in range(150):
        word = [rng.randint(1, 4) for _ in range(k_c)]
        c = [0]
        for a in word[:-1]:
            c.append(c[-1] + a)
        s_val = sum(3 ** (k_c - 1 - j) * 2 ** c[j] for j in range(k_c))
        floor_s = 3 ** k_c - 2 ** k_c
        eta = Fraction(s_val - floor_s, floor_s)
        d = [c[j] - j for j in range(k_c)]
        two_thirds = Fraction(2, 3)
        rhs = Fraction(0)
        for t in range(1, max(d) + 1 if max(d) else 1):
            s_t = min((j for j in range(1, k_c) if d[j] >= t),
                      default=None)
            if s_t is not None:
                rhs += 2 ** (t - 1) * (two_thirds ** s_t
                                       - two_thirds ** k_c)
        ok_identity &= eta * (1 - two_thirds ** k_c) == rhs
checker.check(
    'crossing-time expansion: exact identity on 600 random words '
    'across four small cells (exact Fractions)', ok_identity)

# -- 7. the forced depth at the first integer -------------------------
r_first = max(r for r in range(1, 201) if edges[r] >= FLOOR_T + 1)
checker.check(
    'first integer above the floor lies in band r = 126: forced '
    'congruence x == -1 mod 2^127 (the printed pair 126/127 is band '
    'index vs modulus exponent)',
    r_first == 126 and edges[127] == FLOOR_T)

# -- reader-convenience summary (zero evidentiary weight) -------------
out = Path(__file__).parent / 'output'
out.mkdir(exist_ok=True)
(out / 'summary.json').write_text(json.dumps({
    'cell': {'K': str(K), 'A': str(A)},
    'floor_T': str(FLOOR_T),
    'T_lo_num_2e220': str(T_LO_NUM),
    'census': {f'2^{k}': v for k, v in CENSUS.items()},
    'kill_2e50': {'candidates': 332, 'survivors': 0, 'max_depth': 67},
    'bottom_gap': BOTTOM_GAP,
    'first_band': 126,
}, indent=2) + '\n')

sys.exit(checker.finish())
