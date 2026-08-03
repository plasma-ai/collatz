#!/usr/bin/env python3
"""Verify: the five-state witness's nu(w) decomposes into four values of
explicit inhomogeneous 2-Mahler (Fredholm-type) series at rational points,
all 2-adically convergent. Everything exact-integer mod 2^PREC."""
from fractions import Fraction

PREC = 1 << 14          # working 2-adic precision (bits)
MOD = 1 << PREC

def d_m(m):             # depth schedule
    return (2 ** (m + 1) + 2) // 3   # == ceil(2^(m+1)/3)

def w_bit(n):           # the witness word, closed block form
    if n < 1:
        return 0
    m = n.bit_length() - 1
    r = 1 << m
    return int(r <= n < r + d_m(m))

# --- direct telescope: nu = -sum_{k: w_k=1} 2^k 3^{-O_{k+1}}  (mod 2^PREC)
inv3 = pow(3, -1, MOD)
nu_direct = 0
O = 0
p3 = 1                   # 3^{-O} mod MOD
for k in range(PREC):
    if w_bit(k):
        O += 1
        p3 = (p3 * inv3) % MOD
        nu_direct = (nu_direct - pow(2, k, MOD) * p3) % MOD

# --- also from the cylinder recurrence R_N = -C_N 3^{-O_N} (independent leg)
C = 0
O2 = 0
for N in range(PREC):
    if w_bit(N):
        C = (3 * C + (1 << N)) % (MOD << 2)
        O2 += 1
    # C stays exact enough mod MOD since only multiplied by 3
R_N = (-C * pow(3, -O2, MOD)) % MOD
assert R_N == nu_direct % MOD, "telescope vs cylinder residue mismatch"

# --- closed form pieces
def D_m(m):              # ones before position 2^m
    return (2 ** (m + 1) - 2 + (3 * m) // 2) // 3

# sanity of closed form for D_m
acc = 0
for m in range(20):
    assert acc == D_m(m), (m, acc, D_m(m))
    acc += d_m(m)

def E(j):  return (2 * 4 ** j - 2) // 3          # E_{j+1} = 4E_j + 2
def Ep(j): return (4 ** (j + 1) - 1) // 3        # E'_{j+1} = 4E'_j + 1
def F(j):  return (5 * 4 ** j + 1) // 3          # F_{j+1} = 4F_j - 1

for j in range(10):
    assert E(j + 1) == 4 * E(j) + 2
    assert Ep(j + 1) == 4 * Ep(j) + 1
    assert F(j + 1) == 4 * F(j) - 1
    assert D_m(2 * j) == E(j) + j
    assert D_m(2 * j + 1) == Ep(j) + j
    assert 2 ** (2 * j) == 4 ** j
    assert 2 ** (2 * j) + d_m(2 * j) == F(j)
    assert 2 ** (2 * j + 1) + d_m(2 * j + 1) == 2 * F(j)

# --- the four Mahler series evaluated 2-adically at (X,Y,v)=(2,1/3,1/3)
def series(terms):
    s = 0
    for (a, b, c) in terms:      # term = 2^a * 3^{-b} * 3^{-c}  (c = j index power)
        if a >= PREC:
            break
        s = (s + pow(2, a, MOD) * pow(inv3, b + c, MOD)) % MOD
    return s

J = 9  # 4^9 > 2^17 > PREC
g1 = series([(4 ** j, E(j), j) for j in range(J)])            # A_even
g2 = series([(2 * 4 ** j, Ep(j), j) for j in range(J)])       # A_odd
g3 = series([(F(j), Ep(j), j) for j in range(J)])             # B_even
g4 = series([(2 * F(j), E(j + 1), j + 1) for j in range(J)])  # B_odd

nu_closed = (g3 + g4 - g1 - g2) % MOD
assert nu_closed == nu_direct, "Mahler decomposition mismatch"

# --- functional equations, checked as exact identities on truncated series
# g1(X,Y,v) = X + v Y^2 g1(X^4,Y^4,v) ; g2 = X^2 Y + v Y g2(X^4,Y^4,v)
# g3 = X^2 Y + (vY/X) g3(X^4,Y^4,v) ; g4 = v X^4 Y^2 + (v Y^2/X^2) g4(X^4,Y^4,v)
# verified termwise on exponent vectors:
for j in range(J - 1):
    assert (4 ** (j + 1), E(j + 1), j + 1) == (4 * 4 ** j, 4 * E(j) + 2, j + 1)
    assert (2 * 4 ** (j + 1), Ep(j + 1), j + 1) == (4 * (2 * 4 ** j) // 4 * 4, 4 * Ep(j) + 1, j + 1)
    assert F(j + 1) == 4 * F(j) - 1 and Ep(j + 1) == 4 * Ep(j) + 1
    assert 2 * F(j + 1) == 4 * (2 * F(j)) - 2 and E(j + 2) == 4 * E(j + 1) + 2

# numeric check of the g1 equation 2-adically at the point (contract: both sides mod 2^PREC)
g1_shift = series([(4 ** (j + 1), 4 * E(j), j) for j in range(J - 1)])  # g1(X^4,Y^4,v): exps (4*4^j, 4E_j)
lhs = g1
rhs = (2 + pow(inv3, 2, MOD) * pow(inv3, 1, MOD) * 0) % MOD  # placeholder replaced below
# v Y^2 g1(X^4,Y^4,v) with v=1/3, Y^2=1/9: multiply series by 3^{-3}
rhs = (2 + pow(inv3, 3, MOD) * g1_shift) % MOD
assert lhs == rhs, "g1 functional equation fails 2-adically"

g2_shift = series([(2 * 4 ** (j + 1), 4 * Ep(j), j) for j in range(J - 1)])
assert g2 == (pow(2, 2, MOD) * inv3 + pow(inv3, 2, MOD) * g2_shift) % MOD, "g2 eq fails"

g3_shift = series([(4 * F(j), 4 * Ep(j), j) for j in range(J - 1)])
# (vY/X) = (1/3)(1/3)/2 : division by 2 exact only if series even; 4F(j) all even exps -> shift
inv2 = pow(2, -1, 3)  # cannot invert 2 mod 2^k; instead check X * g3 = X^3 Y + vY g3(X^4..)
assert (2 * g3) % MOD == (pow(2, 3, MOD) * inv3 + pow(inv3, 2, MOD) * g3_shift) % MOD, "g3 eq fails"

g4_shift = series([(2 * F(j + 1) + 2, 4 * E(j + 1) - 2, j + 1) for j in range(J - 1)])
# check X^2 g4 = v X^6 Y^2 + v Y^2 g4(X^4,Y^4,v):  X^2*term_{j+1} = v Y^2 * (X^4)^{2F_j}(Y^4)^{E_{j+1}} v^{j+1}
lhs4 = (pow(2, 2, MOD) * g4) % MOD
rhs4 = (pow(2, 6, MOD) * pow(inv3, 3, MOD) + pow(inv3, 3, MOD) *
        series([(4 * (2 * F(j)), 4 * E(j + 1), j + 1) for j in range(J - 1)])) % MOD
assert lhs4 == rhs4, "g4 eq fails"

# --- digit diagnostics of nu(w)
bits = bin(nu_direct)[2:].zfill(PREC)[::-1]   # bits[i] = digit at height i
ones = bits.count('1')
print("PREC bits:", PREC, " ones density:", ones / PREC)
# window densities across dyadic windows
for m in range(6, 14):
    wdw = bits[2 ** m:2 ** (m + 1)]
    print(f"  window [2^{m},2^{m+1}): ones density {wdw.count('1') / len(wdw):.4f}")
# eventual periodicity smoke test: check no period p<=4096 matches on the top half
top = bits[PREC // 2: PREC - 64]
periodic = any(all(top[i] == top[i + p] for i in range(len(top) - p)) for p in range(1, 4097))
print("top-half periodic with period <= 4096:", periodic)
print("RESULT OK nu_mahler_decomposition PREC=%d" % PREC)
