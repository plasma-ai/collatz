"""Reviewer leg B: window certificates of L115 (ii) by a different route.
Blocks = distinct length-L factors of the actual driving word collected
from a long prefix (not the circle partition); column sums by packed
forward propagation (all starting excesses in one big integer, slot
width 600 bits), not the backward row pass. Cross-route: the factor set
is compared with the evidence's interval_blocks as a set."""
import math, sys, os
from fractions import Fraction
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[7] /
                'collatz/theory/models_computation/'
                'L115_bounded_excess_fragments/evidence'))
from util.fragments import interval_blocks, colsums_over_block  # cross-route only

SLOT = 600

def driving_prefix(m, n):
    """arr[i] = s_{i+2} for i = 0..n-2 (s_j = 1 iff nu(j) = nu(j-1)+1),
    via nu(j-1) power bit_length: m^nu < 2^j iff bit_length(m^nu) <= j."""
    out = []
    nu, p = 1, m           # nu(1) = 1, p = m^nu
    assert m > 2
    for j in range(2, n + 1):
        if p.bit_length() <= j:   # m^nu(j-1) < 2^j  =>  jump at j
            out.append('1'); nu += 1; p *= m
            assert p.bit_length() > j
        else:
            out.append('0')
    return ''.join(out)

def colsums_forward(block, E):
    """colsum(start e) for e = 0..E over block, forward, packed."""
    V = [1 << (SLOT * e) for e in range(E + 1)]   # V[cur] packs counts by start
    for ch in block:
        if ch == '0':      # non-jump: cur -> cur (even), cur -> cur+1 (odd); E->E+1 escapes
            V = [V[e] + (V[e - 1] if e > 0 else 0) for e in range(E + 1)]
        else:              # jump: cur -> cur (odd), cur -> cur-1 (even); 0->-1 dips
            V = [V[e] + (V[e + 1] if e < E else 0) for e in range(E + 1)]
    tot = sum(V)
    mask = (1 << SLOT) - 1
    return [(tot >> (SLOT * e)) & mask for e in range(E + 1)]

THRESH = [(2,1),(511,256),(255,128),(127,64),(63,32),(39,20),(19,10),(243,128),(17,9),(15,8),(28,15),(9,5),(7,4),(5,3),(8,5),(3,2),(1,1)]
CERTS = {
 (3, 512): {2:((5,3),(7,4)), 4:((9,5),(28,15)), 5:((28,15),(17,9)), 6:((15,8),(243,128)),
            7:((15,8),(39,20)), 8:((17,9),(39,20)), 12:((19,10),(39,20)), 16:((19,10),(39,20)),
            24:((19,10),(63,32)), 32:((19,10),(63,32)), 48:((19,10),(255,128))},
 (5, 256): {2:((7,4),(9,5)), 4:((15,8),(39,20)), 8:((19,10),(63,32)), 16:((19,10),(255,128)), 32:((19,10),(2,1))},
}
fails = []
def check(name, ok):
    print(('  [ok] ' if ok else '  [FAIL] ') + name)
    if not ok: fails.append(name)

results = {}
for (m, L), certs in CERTS.items():
    n = 120000 if m == 3 else 50000
    arr = driving_prefix(m, n)
    factors = {arr[i:i + L] for i in range(0, len(arr) - L + 1)}
    check(f'm={m}, L={L}: distinct length-L factors of the driving word in a prefix of {n} levels = L+1 = {L+1}', len(factors) == L + 1)
    ev_blocks = {''.join(map(str, w)) for w in interval_blocks(m, L)}
    check(f'm={m}, L={L}: factor set == evidence interval-block set (cross-route)', factors == ev_blocks)
    # E = 0 sanity: only the balanced path is confined => every column sum 1
    check(f'm={m}, L={L}: E=0 column sums all equal 1 on every block', all(colsums_forward(w, 0) == [1] for w in factors))
    for E, (lo_rec, up_rec) in sorted(certs.items()):
        mincol = maxcol = None
        for w in factors:
            cs = colsums_forward(w, E)
            lo, hi = min(cs), max(cs)
            mincol = lo if mincol is None else min(mincol, lo)
            maxcol = hi if maxcol is None else max(maxcol, hi)
        # cross-route on a few blocks
        sample = sorted(factors)[:5]
        xr = all(colsums_forward(w, E) == colsums_over_block(tuple(map(int, w)), E) for w in sample)
        lo_pass = mincol * lo_rec[1] ** L > lo_rec[0] ** L
        up_pass = maxcol * up_rec[1] ** L < up_rec[0] ** L
        i_lo, i_up = THRESH.index(lo_rec), THRESH.index(up_rec)
        lo_ext = i_lo == 0 or not (mincol * THRESH[i_lo-1][1] ** L > THRESH[i_lo-1][0] ** L)
        up_ext = i_up == len(THRESH)-1 or not (maxcol * THRESH[i_up+1][1] ** L < THRESH[i_up+1][0] ** L)
        r_lo = math.exp(math.log(mincol) / L); r_hi = math.exp(math.log(maxcol) / L)
        # a tighter NON-ladder rational that also passes (denominator <= 200)
        tight_lo = tight_up = None
        for q in range(1, 201):
            p = math.floor(r_lo * q)
            if Fraction(p, q) > Fraction(*lo_rec) and mincol * q ** L > p ** L:
                if tight_lo is None or Fraction(p, q) > tight_lo: tight_lo = Fraction(p, q)
            p = math.ceil(r_hi * q)
            if Fraction(p, q) < Fraction(*up_rec) and Fraction(p, q) > 1 and maxcol * q ** L < p ** L:
                if tight_up is None or Fraction(p, q) < tight_up: tight_up = Fraction(p, q)
        results[(m, L, E)] = (mincol, maxcol, r_lo, r_hi, tight_lo, tight_up)
        check(f'm={m}, L={L}, E={E}: recorded lower {lo_rec[0]}/{lo_rec[1]} passes (mincol den^L > num^L), upper {up_rec[0]}/{up_rec[1]} passes (maxcol den^L < num^L), both ladder-extreme; cross-route colsums agree  [mincol^(1/L)={r_lo:.6f}, maxcol^(1/L)={r_hi:.6f}; tighter non-ladder passing: lower {tight_lo}, upper {tight_up}]', lo_pass and up_pass and lo_ext and up_ext and xr)
    if m == 3:
        cert_set = sorted(E for E in certs if 10 * certs[E][1][0] < 19 * certs[E][1][1])
        check(f'm=3: certified set (recorded upper < 19/10) = {cert_set}', cert_set == [2, 4, 5, 6])
        # crossing: E0 = 12 is the least recorded E whose mincol reaches 19/10; E = 8 does not
        m12, m8 = results[(3,512,12)][0], results[(3,512,8)][0]
        check('m=3: crossing — mincol_12 10^512 > 19^512 holds and mincol_8 10^512 > 19^512 fails', m12 * 10**512 > 19**512 and not (m8 * 10**512 > 19**512))
        # vacuity remark for the m=5 E=32 cell is checked below
    else:
        mx32 = results[(5,256,32)][1]
        check('m=5, E=32: maxcol_32 < 2^256 (hypothesis of 2/1 holds) and maxcol_32 256^256 >= 511^256 (511/256 fails): the 2/1 upper is vacuous as the statement says', mx32 < 2**256 and mx32 * 256**256 >= 511**256)
print('LEG B:', 'ALL PASS' if not fails else f'{len(fails)} FAIL')
raise SystemExit(0 if not fails else 1)
