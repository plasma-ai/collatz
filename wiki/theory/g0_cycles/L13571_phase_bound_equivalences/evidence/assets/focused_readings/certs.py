"""Exact integer certificates and decimal displays used in judge_proofs.txt.
Certificates (exact integer comparisons, asserted):
 K1  7^700 < 2^1493 3^300                      => h2(4/7) < 0.99, i.e. 1 - h2(4/7) > 1/100
 K2  7^476 < 2^1013 3^204                      => h2(4/7) < 67/68 (refute's 1/68)
 K3  2^100000 < 3^63093                        => log_3 2 < 0.63093
 K4  100000^100000 > 2^94990 63093^63093 36907^36907   => h2(0.63093) > 0.9499
 K5  600004^6309 < 2^10000 200001^6309         => (3 + 1/200001)^6309 < 2^10000
 K6  10000^10000 < 2^9500 6309^6309 3691^3691   => h2(0.6309) < 0.95
 K7  F2 remark counterexample: w = (01011)^13 (01)^12 at (89,51): Phi(13,12,51) > |Delta|, w does not close, 3G <= |D|
Displays (60-digit decimal, not certificates): 1-h2(4/7), 1-h2(log_3 2), kappa_1, alpha*, e(2/3), e(7/11), 1-h2(3/5).
"""
import sys, os
from decimal import Decimal, getcontext
from math import gcd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from jlib import carry, Dw

assert 7 ** 700 < 2 ** 1493 * 3 ** 300
assert 7 ** 476 < 2 ** 1013 * 3 ** 204
assert 2 ** 100000 < 3 ** 63093
assert 100000 ** 100000 > 2 ** 94990 * 63093 ** 63093 * 36907 ** 36907
assert 600004 ** 6309 < 2 ** 10000 * 200001 ** 6309
assert 10000 ** 10000 < 2 ** 9500 * 6309 ** 6309 * 3691 ** 3691
print("K1-K6 hold (exact)")

u = [0, 1, 0, 1, 1]
v = [0, 1]
w = u * 13 + v * 12
A, K = len(w), sum(w)
D = abs(Dw(w))
def g(a, b):
    return gcd(a, b)
Phi_num = (2 ** (156 // g(156, K)) - 1) ** g(156, K)
Phi_den = (2 ** (13 // g(13, K)) - 1) ** g(13, K) * (2 ** (12 // g(12, K)) - 1) ** g(12, K)
assert Phi_num % Phi_den == 0
Phi = Phi_num // Phi_den
G = gcd(carry(w), D)
assert (A, K) == (89, 51) and Phi > D and carry(w) % D != 0 and 3 * G <= D
print(f"K7: (89,51) log2 Phi = {Phi.bit_length()-1}.., log2 |Delta| = {D.bit_length()-1}..; Phi > |Delta|; G = {G}; does not close")
assert (Phi % G) == 0
print("    and G divides Phi (Theorem C(C2) with Proposition F2)")

getcontext().prec = 60
L2 = Decimal(2).ln()
L3 = Decimal(3).ln()
def H2(p):
    p = Decimal(p)
    return -(p * p.ln() + (1 - p) * (1 - p).ln()) / L2
log3_2 = L2 / L3
log2_3 = L3 / L2
print(f"1 - h2(4/7)      = {1 - H2(Decimal(4) / 7):.10f}")
print(f"1 - h2(3/5)      = {1 - H2(Decimal(3) / 5):.10f}")
print(f"1 - h2(5/8)      = {1 - H2(Decimal(5) / 8):.10f}")
print(f"1 - h2(log_3 2)  = {1 - H2(log3_2):.10f}")
for X0 in (200000, 10 ** 7):
    k1 = 1 / (log2_3 + 1 / (3 * X0 * L2))
    alpha = 1 - H2(k1) / (k1 * log2_3)
    print(f"X0={X0}: kappa_1 = {k1:.12f} (log_3 2 - kappa_1 = {log3_2 - k1:.4e}), alpha* = {alpha:.10f}")
X0 = 100
k1 = 1 / (log2_3 + 1 / (3 * X0 * L2))
print(f"X0=100: kappa_1 = {k1:.8f}, alpha* = {1 - H2(k1) / (k1 * log2_3):.6f}")
for (a0, k0) in ((3, 2), (11, 7)):
    r = Decimal(k0) / a0
    print(f"e({k0}/{a0}) = rho log2 3 - h2(rho) = {r * log2_3 - H2(r):.6f}")
kap = log3_2
for (a0, k0, name) in ((1, 1, "3x-1 fixed point 1"), (3, 2, "5-cycle"), (11, 7, "17-cycle")):
    e = 1 + (k0 * kap.ln() + (a0 - k0) * (1 - kap).ln()) / (k0 * L3)
    print(f"mirror-shadow exponent at slope log_3 2 for the {name}: {e:.5f}")
