"""Grader's independent spot-check for L115 as of 2026-09-18.

Written from the statement and proof text only (no import of the
evidence builders). Exact integer arithmetic throughout.
"""
import sys, time
from fractions import Fraction

def nu(m, j):
    a, p = 0, 1
    while p <= (1 << j):
        a += 1; p *= m
    return a

def driving(m, H):
    """s[j] for j = 2..H (s[0], s[1] unused); s_j = nu(j) - nu(j-1)."""
    s = [None, None]
    prev = 1  # nu(1) = 1 for m >= 3
    a, p = prev, m ** prev
    for j in range(2, H + 1):
        while p <= (1 << j):
            a += 1; p *= m
        s.append(a - prev); prev = a
    return s

t0 = time.time()
# ---- 1. crossing predicate and constants (iii) -----------------------
def P(J):
    return 19**J * 10**512 * 500**(2*J) >= 2 * 20**J * 19**512 * 483**(2*J)
assert P(18409) and P(18410) and not P(18408) and not P(18000)
assert 19 * 500**2 > 20 * 483**2
Rn, Rd = 65**65, 24**24 * 41**41
assert Rn * 1000**65 < 1932**65 * Rd          # R < (1932/1000)^65
assert Rn * 10000**65 > 19319**65 * Rd        # R > (19319/10000)^65
assert Rn < 2**65 * Rd                        # L498 (c)
# c u^J = (19/10)^(J-512) / 2^J as exact rationals at a sample J
c, u = Fraction(10, 19)**512, Fraction(19, 20)
for J in (1, 600, 18409):
    assert c * u**J == Fraction(19, 10)**(J - 512) / 2**J
# P(J) rational form equals integer form at samples
vhat = Fraction(483, 500)
for J in (18408, 18409, 18410):
    assert (c * u**J >= 2 * vhat**(2*J)) == P(J)
# share algebra: exact identity at j-1 = J for the four certified cells
for num, den in ((7, 4), (28, 15), (17, 9), (243, 128)):
    assert 10 * num < 19 * den          # base < 1
    assert num < 2 * den                # num/den < 2, needed for the step
    J = 18409; j = J + 1
    lhs = Fraction(2*den, num)**512 * Fraction(num, den)**(j-1) / (2**j * (c/2) * u**J / J)
    rhs = Fraction(2*den, num)**512 * Fraction(19, 10)**512 * J * Fraction(10*num, 19*den)**J
    assert lhs == rhs
    # strict for j-1 > J
    j = J + 5
    lhs = Fraction(2*den, num)**512 * Fraction(num, den)**(j-1) / (2**j * (c/2) * u**J / J)
    assert lhs < rhs
print('1. crossing J1 = 18409 (P(18408) false), constants, share algebra: OK', round(time.time()-t0, 1), 's')

# ---- 2. chaining algebra of (ii) as an exact inequality check ---------
# upper: target/bound = 2 (2den/num)^(L-1-r) >= 2 iff num/den <= 2
for L in (512, 256):
    for num, den in ((2, 1), (39, 20), (7, 4), (243, 128)):
        for r in (0, 1, L//2, L-1):
            ratio = Fraction(num, den)**(1 + r - L) * 2**(L - r)
            assert ratio == 2 * Fraction(2*den, num)**(L-1-r) and ratio >= 2
# and the failure for num/den = 3 at k = 1 (r = 0, t = 0): bound 3 (2/3)^L < 1 = S
assert Fraction(3, 1) * Fraction(2, 3)**512 < 1
print('2. chaining algebra: OK')

# ---- 3. block family by factor scan; column sums two ways -------------
def colsums_covector(block, E):
    r = [1] * (E + 1)
    for ch in reversed(block):
        if ch == '0':   # non-jump M_0: g'(e) = g(e) + g(e-1); (r M_0)[j] = r[j] + r[j+1]
            r = [r[j] + (r[j+1] if j + 1 <= E else 0) for j in range(E + 1)]
        else:           # jump M_1: g'(e) = g(e) + g(e+1); (r M_1)[j] = r[j] + r[j-1]
            r = [r[j] + (r[j-1] if j >= 1 else 0) for j in range(E + 1)]
    return r

def colsums_forward(block, E):
    """Column i of W = M_{w_L} ... M_{w_1} by pushing basis vector e_i forward."""
    out = []
    for i in range(E + 1):
        g = [0] * (E + 1); g[i] = 1
        for ch in block:
            if ch == '0':
                g = [g[e] + (g[e-1] if e >= 1 else 0) for e in range(E + 1)]
            else:
                g = [g[e] + (g[e+1] if e + 1 <= E else 0) for e in range(E + 1)]
        out.append(sum(g))
    return out

LADDER = ((2,1),(511,256),(255,128),(127,64),(63,32),(39,20),(19,10),(243,128),
          (17,9),(15,8),(28,15),(9,5),(7,4),(5,3),(8,5),(3,2),(1,1))
for a, b in zip(LADDER, LADDER[1:]):
    assert a[0]*b[1] > b[0]*a[1]   # strictly descending
CELLS = {
 3: (512, {2:((5,3),(7,4)), 4:((9,5),(28,15)), 5:((28,15),(17,9)), 6:((15,8),(243,128)),
           7:((15,8),(39,20)), 8:((17,9),(39,20)), 12:((19,10),(39,20)), 16:((19,10),(39,20)),
           24:((19,10),(63,32)), 32:((19,10),(63,32)), 48:((19,10),(255,128))}),
 5: (256, {2:((7,4),(9,5)), 4:((15,8),(39,20)), 8:((19,10),(63,32)), 16:((19,10),(255,128)),
           32:((19,10),(2,1))}),
}
H = 200000
summary = {}
for m, (L, cells) in CELLS.items():
    s = driving(m, H + L + 2)
    W = ''.join(str(x) for x in s[2:])          # W[j-2] = s_j
    fam = set(W[j-1:j-1+L] for j in range(1, H + 1))   # window after level j: s_{j+1}..s_{j+L}
    assert len(fam) == L + 1, (m, len(fam))
    ones = sorted(set(w.count('1') for w in fam))
    fam = sorted(fam)
    for E, (lo_rec, up_rec) in sorted(cells.items()):
        cs = [colsums_covector(w, E) for w in fam]
        if E <= 8:
            for w, c1 in zip(fam, cs):
                assert colsums_forward(w, E) == c1
        mincol = min(min(c) for c in cs); maxcol = max(max(c) for c in cs)
        # certificates as single integer inequalities
        assert mincol * lo_rec[1]**L > lo_rec[0]**L, (m, E, 'lower')
        assert maxcol * up_rec[1]**L < up_rec[0]**L, (m, E, 'upper')
        # ladder extremality
        i_lo = LADDER.index(lo_rec); i_up = LADDER.index(up_rec)
        if i_lo > 0:
            n_, d_ = LADDER[i_lo-1]; assert not (mincol * d_**L > n_**L), (m, E, 'lower not extreme')
        if i_up < len(LADDER) - 1:
            n_, d_ = LADDER[i_up+1]; assert not (maxcol * d_**L < n_**L), (m, E, 'upper not extreme')
        summary[(m, E)] = (mincol, maxcol)
    print(f'3. m = {m}, L = {L}: factor scan to j <= {H} gives exactly {L+1} distinct windows '
          f'(ones-counts {ones}); all {len(cells)} recorded cells pass as single integer '
          f'inequalities and are ladder-extreme; forward/covector column sums agree for E <= 8',
          round(time.time()-t0, 1), 's')
cert = sorted(E for (m, E), (lo, up) in summary.items() if m == 3 and 10*CELLS[3][1][E][1][0] < 19*CELLS[3][1][E][1][1])
E0 = min(E for (m, E) in summary if m == 3 and 10*CELLS[3][1][E][0][0] >= 19*CELLS[3][1][E][0][1])
assert cert == [2, 4, 5, 6] and E0 == 12
# m = 5, E = 32 vacuity: maxcol < 2^256 but 511/256 fails
mc, Mc = summary[(5, 32)]
assert Mc < 2**256 and not (Mc * 256**256 < 511**256)
print('   certified set', cert, 'crossing E0 =', E0, '; m = 5, E = 32 upper vacuous as stated')

# ---- 4. brute force S_E(k), ledger, gate iff, balanced ray, realization -------
def brute(m, kmax, emax):
    S = {}; shed = {}; esc = {}
    nus = [nu(m, j) for j in range(kmax + 1)]
    for k in range(1, kmax + 1):
        for E in range(emax + 1):
            S[(E,k)] = shed[(E,k)] = esc[(E,k)] = 0
        for bits in range(1 << k):
            a = 0; path = []
            for j in range(1, k + 1):
                a += (bits >> (j-1)) & 1
                path.append(a - nus[j])
            pre_ok = k == 1 or min(path[:-1]) >= 0
            pre_hi = 0 if k == 1 else max(path[:-1])
            for E in range(emax + 1):
                if min(path) >= 0 and max(path) <= E: S[(E,k)] += 1
                if pre_ok and pre_hi <= E:
                    if path[-1] == -1: shed[(E,k)] += 1
                    elif path[-1] == E + 1: esc[(E,k)] += 1
    return S, shed, esc, nus
for m in (3, 5):
    kmax, emax = 13, 6
    S, shed, esc, nus = brute(m, kmax, emax)
    s = driving(m, kmax)
    N = {k: sum(1 for bits in range(1 << k) if all(bin(bits & ((1 << j) - 1)).count('1') >= nus[j] for j in range(1, k+1))) for k in range(1, kmax+1)}
    for E in range(emax + 1):
        for k in range(2, kmax + 1):
            assert S[(E,k)] == 2*S[(E,k-1)] - shed[(E,k)] - esc[(E,k)]
            assert (shed[(E,k)] == 0) if s[k] == 0 else (esc[(E,k)] == 0)
            assert S[(E,k)] >= S[(E,k-1)]
        for k in range(1, kmax + 1):
            assert S[(E,k)] <= N[k]
            assert (S[(E,k)] == N[k]) == (E >= k - nus[k])
            if E < emax: assert S[(E,k)] <= S[(E+1,k)]
    # balanced ray: excess 0 at every level, S_0(k) = 1
    a = 1
    for j in range(2, kmax + 1):
        a += s[j]; assert a == nus[j]
    assert all(S[(0,k)] == 1 for k in range(1, kmax + 1))
    # realization: exactly one residue class mod 2^k with the balanced-ray parity word, all rigs
    word = [1] + [s[j] for j in range(2, kmax + 1)]
    for b in (1, -1):
        for k in (6, 10, kmax):
            hits = 0
            for r in range(1 << k):
                n = r; ok = True
                for j in range(k):
                    if (n & 1) != word[j]: ok = False; break
                    n = (m*n + b)//2 if n & 1 else n//2
                hits += ok
            assert hits == 1, (m, b, k, hits)
    print(f'4. m = {m}: brute-force S/Shed/Esc at k <= {kmax}, E <= {emax}: ledger identity, off-type zero, '
          f'monotone in k and E, gate iff; balanced ray excess 0 with S_0 = 1; unique realizing class in both rigs',
          round(time.time()-t0, 1), 's')
# all-ones excess -> infinity certificates
assert 3**12 > 2**19 and 5**7 > 2**16
print('GRADER SPOT-CHECK: ALL OK', round(time.time()-t0, 1), 's')
