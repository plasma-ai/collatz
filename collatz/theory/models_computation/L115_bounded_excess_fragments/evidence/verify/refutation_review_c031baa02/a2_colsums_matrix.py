"""Attack A2: the sixteen certificate cells by EXPLICIT (E+1)x(E+1)
matrix products over the reviewer's own block family.

Primitive: W <- M_{w_i} W (left multiplication of the running dense
object matrix by the bidiagonal step matrix, realized as a row shift),
then column sums 1^T W.  This is neither the evidence's backward
covector pass nor a forward propagation of unit vectors, and the block
family comes from the two-sided mechanical word (A1), not from
interval_blocks.

For each cell: mincol/maxcol over all blocks and all E+1 columns; the
recorded lower/upper certificate as single integer inequalities; the
extreme passing member of the THRESHOLDS ladder (largest passing lower,
smallest passing upper) compared with the recorded pair; and the exact
column-sum extremes are written to a JSON file for the report.
"""

import json
import sys
import time
from multiprocessing import Pool
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from indep import blocks_two_sided, window_product, colsums

# the frozen ladder, copied from main.py lines 83-85 (descending)
THRESHOLDS = ((2, 1), (511, 256), (255, 128), (127, 64), (63, 32),
              (39, 20), (19, 10), (243, 128), (17, 9), (15, 8),
              (28, 15), (9, 5), (7, 4), (5, 3), (8, 5), (3, 2), (1, 1))
# the statement's recorded cells (statement.md, clause ii)
CELLS_M3 = {2: ((5, 3), (7, 4)), 4: ((9, 5), (28, 15)),
            5: ((28, 15), (17, 9)), 6: ((15, 8), (243, 128)),
            7: ((15, 8), (39, 20)), 8: ((17, 9), (39, 20)),
            12: ((19, 10), (39, 20)), 16: ((19, 10), (39, 20)),
            24: ((19, 10), (63, 32)), 32: ((19, 10), (63, 32)),
            48: ((19, 10), (255, 128))}
CELLS_M5 = {2: ((7, 4), (9, 5)), 4: ((15, 8), (39, 20)),
            8: ((19, 10), (63, 32)), 16: ((19, 10), (255, 128)),
            32: ((19, 10), (2, 1))}


def cell_job(args):
    m, L, E, blocks = args
    t0 = time.time()
    mn = mx = None
    argmin = argmax = None
    for bi, w in enumerate(blocks):
        cs = colsums(window_product(w, E))
        lo, hi = min(cs), max(cs)
        if mn is None or lo < mn:
            mn, argmin = lo, (bi, cs.index(lo))
        if mx is None or hi > mx:
            mx, argmax = hi, (bi, cs.index(hi))
    return (m, L, E, mn, mx, argmin, argmax, time.time() - t0)


def ladder_extremes(mn, mx, L):
    passing_lower = [(n, d) for n, d in THRESHOLDS if mn * d ** L > n ** L]
    passing_upper = [(n, d) for n, d in THRESHOLDS if mx * d ** L < n ** L]
    # ladder is descending: largest passing lower is the first; smallest
    # passing upper is the last
    lower = passing_lower[0] if passing_lower else None
    upper = passing_upper[-1] if passing_upper else None
    return lower, upper, passing_lower, passing_upper


if __name__ == '__main__':
    # ladder sanity: strictly descending
    from fractions import Fraction
    vals = [Fraction(n, d) for n, d in THRESHOLDS]
    print('THRESHOLDS strictly descending:', all(a > b for a, b in zip(vals, vals[1:])))
    jobs = []
    fam = {}
    for m, L, cells in ((3, 512, CELLS_M3), (5, 256, CELLS_M5)):
        blocks = blocks_two_sided(m, L)
        fam[m] = blocks
        for E in sorted(cells):
            jobs.append((m, L, E, blocks))
    # heaviest first
    jobs.sort(key=lambda j: -(j[2] + 1) ** 2 * j[1])
    results = {}
    with Pool(16) as pool:
        for m, L, E, mn, mx, amin, amax, dt in pool.imap_unordered(cell_job, jobs):
            results[(m, E)] = (mn, mx, amin, amax)
            print(f'm={m} L={L} E={E}: done in {dt:.1f}s; '
                  f'log2(mincol)={mn.bit_length()-1}, log2(maxcol)={mx.bit_length()-1}, '
                  f'argmin(block,col)={amin}, argmax(block,col)={amax}', flush=True)
    ok_all = True
    out = {}
    for m, L, cells in ((3, 512, CELLS_M3), (5, 256, CELLS_M5)):
        for E in sorted(cells):
            mn, mx, amin, amax = results[(m, E)]
            lo_rec, up_rec = cells[E]
            lower, upper, pl, pu = ladder_extremes(mn, mx, L)
            rec_lower_passes = mn * lo_rec[1] ** L > lo_rec[0] ** L
            rec_upper_passes = mx * up_rec[1] ** L < up_rec[0] ** L
            extreme = (lower == lo_rec) and (upper == up_rec)
            ok = rec_lower_passes and rec_upper_passes and extreme
            ok_all &= ok
            # bracket sanity: mincol <= maxcol <= 2^L, mincol >= 1
            ok_all &= 1 <= mn <= mx <= 2 ** L
            # exact-ratio extremes in the claim's own units: the L-th root
            # position of mincol/maxcol between ladder neighbours
            print(f'm={m} E={E}: recorded lower {lo_rec} passes={rec_lower_passes}, '
                  f'recorded upper {up_rec} passes={rec_upper_passes}; ladder-extreme '
                  f'lower={lower} upper={upper}; MATCH={extreme}')
            out[f'{m}:{E}'] = dict(L=L, mincol=str(mn), maxcol=str(mx),
                                    argmin=list(amin), argmax=list(amax),
                                    ladder_lower=lower, ladder_upper=upper,
                                    recorded=(lo_rec, up_rec), match=extreme)
    # (2,1) upper for m=5, E=32 is vacuous: is maxcol < 2^256 while
    # maxcol * 256^256 >= 511^256 (next tighter fails)?
    mn, mx, _, _ = results[(5, 32)]
    print('m=5 E=32: maxcol < 2^256:', mx < 2 ** 256,
          '; maxcol*256^256 >= 511^256 (511/256 fails):', mx * 256 ** 256 >= 511 ** 256)
    # nesting of certified rates: recorded uppers nondecreasing in E,
    # lowers nondecreasing in E (m = 3), and mincol/maxcol monotone?
    E3 = sorted(CELLS_M3)
    mins = [results[(3, E)][0] for E in E3]
    maxs = [results[(3, E)][1] for E in E3]
    print('m=3: maxcol nondecreasing in E:', all(a <= b for a, b in zip(maxs, maxs[1:])),
          '; mincol nondecreasing in E:', all(a <= b for a, b in zip(mins, mins[1:])))
    # the E = 12 lower certificate 19/10 and the certified set from scratch
    cert = sorted(E for E in E3 if ladder_extremes(*results[(3, E)][:2], 512)[1] is not None
                  and 10 * ladder_extremes(*results[(3, E)][:2], 512)[1][0]
                  < 19 * ladder_extremes(*results[(3, E)][:2], 512)[1][1])
    cross = min(E for E in E3 if ladder_extremes(*results[(3, E)][:2], 512)[0] is not None
                and 10 * ladder_extremes(*results[(3, E)][:2], 512)[0][0]
                >= 19 * ladder_extremes(*results[(3, E)][:2], 512)[0][1])
    print('certified set (upper < 19/10) from my column sums:', cert, '; crossing E0:', cross)
    # exact: does mincol_12 * 10^512 > 19^512 hold, and mincol_8 * 10^512 <= 19^512?
    print('mincol_12*10^512 > 19^512:', results[(3, 12)][0] * 10 ** 512 > 19 ** 512,
          '; mincol_8*10^512 > 19^512:', results[(3, 8)][0] * 10 ** 512 > 19 ** 512,
          '; maxcol_6*128^512 < 243^512:', results[(3, 6)][1] * 128 ** 512 < 243 ** 512,
          '; maxcol_7*10^512 < 19^512:', results[(3, 7)][1] * 10 ** 512 < 19 ** 512)
    json.dump(out, open(Path(__file__).resolve().parent / 'a2_colsums.json',
                        'w'), indent=1)
    print('ALL SIXTEEN CELLS MATCH AND ARE LADDER-EXTREME' if ok_all else 'MISMATCH FOUND')
