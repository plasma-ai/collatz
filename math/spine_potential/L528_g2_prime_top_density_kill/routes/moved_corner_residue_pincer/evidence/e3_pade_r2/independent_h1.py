#!/usr/bin/env python3
"""Independent check of the r=2 Pade determinant ratio, coded from the
source's printed Lemma 4.1/4.2 formulas (pdftotext lines 355-399),
independently of determinant_probe.py beside it.  Exit 0 iff the raw and
cleared ratios, the v3 wall, and the polynomial-identity grid test all pass.
"""
import sys
from fractions import Fraction as F
from itertools import permutations
from math import comb, lcm

M, K = 2, 1
MK = M * K


def sigma(a1, a2):
    # sigma_i = (-1)^i sum_{i1+i2=i} C(k,i1) C(k,i2) a1^{k-i1} a2^{k-i2}
    out = []
    for i in range(MK + 1):
        v = F(0)
        for i1 in range(K + 1):
            i2 = i - i1
            if 0 <= i2 <= K:
                v += comb(K, i1) * comb(K, i2) * a1 ** (K - i1) * a2 ** (K - i2)
        out.append((-1) ** i * v)
    return out


def A0_at_minus1(mu, s):
    # A_{k,mu,0}(z) = (-1)^{mk} sum_i C(i+k+mu, k) sigma_i z^{mk-i}, at z=-1
    return sum(F((-1) ** MK) * comb(i + K + mu, K) * s[i] * F((-1) ** (MK - i))
               for i in range(MK + 1))


def Aj_at_minus1(mu, s, aj):
    # A_{k,mu,j}(z) = sum_{N=0}^{mk+mu-1} sum_{i=mk-min(N,mk)}^{mk}
    #                 (-1)^{mk} C(i+k+mu,k) sigma_i aj^{N-mk+i}/(N-mk+i+1) z^N
    tot = F(0)
    for N in range(MK + mu):
        coef = F(0)
        for i in range(MK - min(N, MK), MK + 1):
            coef += (F((-1) ** MK) * comb(i + K + mu, K) * s[i]
                     * aj ** (N - MK + i) / F(N - MK + i + 1))
        tot += coef * F((-1) ** N)
    return tot


def det3(m):
    t = F(0)
    for p in permutations(range(3)):
        inv = sum(p[i] > p[j] for i in range(3) for j in range(i + 1, 3))
        term = F((-1) ** inv)
        for i in range(3):
            term *= m[i][p[i]]
        t += term
    return t


def matrix(a1, a2, cleared=False):
    s = sigma(a1, a2)
    rows = []
    for mu in range(3):
        row = [A0_at_minus1(mu, s)] + [a * Aj_at_minus1(mu, s, a) for a in (a1, a2)]
        if cleared:
            d = F(lcm(*range(1, MK + mu + 1))) if MK + mu > 1 else F(1)
            row = [d * e for e in row]
        rows.append(row)
    return rows


tests = [(F(3, 4) - 1, F(9, 16) - 1), (F(7, 3), F(-5, 11)), (F(1), F(2)),
         (F(123, 7), F(-4, 9)), (F(3 ** 5, 2 ** 8) - 1, F(3 ** 2, 2 ** 4) - 1)]
print("alpha1, alpha2 -> det / (a1 a2 (a1-a2))^3 :")
ok = True
for a1, a2 in tests:
    d = det3(matrix(a1, a2))
    alt = (a1 * a2 * (a1 - a2)) ** 3
    r = d / alt
    print(f"  ({a1}, {a2}) -> {r}   nonzero det: {d != 0}")
    ok &= (r == F(-1, 24)) and d != 0
print(f"raw ratio == -1/24 on every test: {ok}")
# denominator-cleared rows: d_{mk+mu} = lcm(1..mk+mu) = 2, 6, 12
dc = [lcm(*range(1, MK + mu + 1)) for mu in range(3)]
print(f"row clearing factors d_(mk+mu) for mu=0,1,2: {dc}  product={dc[0]*dc[1]*dc[2]}")
a1, a2 = F(3, 4) - 1, F(9, 16) - 1
rc = det3(matrix(a1, a2, cleared=True)) / (a1 * a2 * (a1 - a2)) ** 3
print(f"cleared ratio: {rc}  == 144 * (-1/24) = {144 * F(-1,24)}? {rc == 144 * F(-1,24)}")
# v3 wall, re-derived
def v3(x):
    n, d, c = abs(x.numerator), x.denominator, 0
    while n % 3 == 0:
        n //= 3; c += 1
    while d % 3 == 0:
        d //= 3; c -= 1
    return c
bad = [(d, g) for d in range(1, 65) for g in range(1, 65)
       if v3(F(3 ** d, 2 ** (d + g)) - 1) != 0]
print(f"v3(alpha)=0 on all (d,g) in [1,64]^2: {not bad}  exceptions={bad[:3]}")
print(f"3^d - 2^(d+g) mod 3 for d>=1 is always {set((0 - pow(2, dg, 3)) % 3 for dg in range(2, 20))} (never 0)")

# --- Is the ratio a polynomial identity?  Grid test with a degree bound. ---
from itertools import product as iproduct
D = 20                     # comfortably above the true total degree (<= 14)
pts = [F(i) for i in range(1, D + 2)]
resid_zero = True
for a1, a2 in iproduct(pts, pts):
    if a1 == a2 or a1 == 0 or a2 == 0:
        continue
    if det3(matrix(a1, a2)) + F(1, 24) * (a1 * a2 * (a1 - a2)) ** 3 != 0:
        resid_zero = False
        print(f"  residual nonzero at ({a1},{a2})")
        break
print(f"det + (1/24)(a1 a2 (a1-a2))^3 vanishes on the {D+1}x{D+1} integer grid: "
      f"{resid_zero}")
print("  => det == -(1/24)(a1 a2 (a1-a2))^3 identically (per-variable degree")
print("     of the residual <= 7: sigma entries <= 1, A_j(-1) <= 4, columns")
print("     <= 5, 3x3 determinant <= 7 per variable, alternant cube 6; the")
print("     grid gives 20 points per line after diagonal removal, >= 8 needed),")
print("     so r=2 nonvanishing holds for ALL distinct nonzero alpha_1, alpha_2.")

OK = ok and rc == 144 * F(-1, 24) and not bad and resid_zero
print("PASS r=2 determinant identity" if OK else "FAIL r=2 determinant identity")
sys.exit(0 if OK else 1)
