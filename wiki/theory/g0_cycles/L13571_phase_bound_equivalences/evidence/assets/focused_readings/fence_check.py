"""Sibling-modulus fence counts, exact (MITM): c(q) = #{w : q | S(w)} for q = |Delta|/g, and fibers at given residues.
Usage: fence_check.py
"""
import sys, os
from math import comb
from fractions import Fraction
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from jlib import words_by_weight_numpy
from mitm_census import groups

def count_res(A, K, mod, t):
    """#{w in W(A,K) : S(w) = t mod 'mod'} by the split S(uv) = 3^wt(v) S(u) + 2^a S(v)."""
    a = A // 2
    b = A - a
    Ga, Gb = groups(a), groups(b)
    total = 0
    c2 = pow(2, a, mod)
    for j in range(max(0, K - b), min(a, K) + 1):
        U = Ga[j]
        V = Gb[K - j]
        c3 = pow(3, K - j, mod)
        rv = np.array([(c2 * s) % mod for s in V.tolist()], dtype=object)
        rv = np.array(sorted(int(x) for x in rv), dtype=np.int64)
        tu = np.array([(t - c3 * s) % mod for s in U.tolist()], dtype=np.int64)
        total += int((np.searchsorted(rv, tu, side="right") - np.searchsorted(rv, tu, side="left")).sum())
    return total

def line(A, K, g):
    Dl = (1 << A) - 3 ** K
    assert Dl % g == 0
    q = abs(Dl) // g
    c = count_res(A, K, q, 0)
    N = comb(A, K)
    deep = abs(Dl) >= (1 << (A - 1))
    return c, float(Fraction(q * c, N)), deep

print("(5r,3r), g = 5 (3x+5 cycles through 19 and 23):")
for r in range(1, 11):
    A, K = 5 * r, 3 * r
    c, Z, deep = line(A, K, 5)
    H = count_res(A, K, (1 << A) - 3 ** K, 0)
    print(f"   r={r} ({A},{K}) c(Delta/5)={c} Z={Z:.4f} deep={deep} H={H}", flush=True)
for (A, K, g) in [(27, 17, 5), (24, 15, 13), (31, 18, 17), (38, 22, 49), (43, 26, 23)]:
    c, Z, deep = line(A, K, g)
    print(f"({A},{K}) g={g}: c(Delta/{g})={c} Z={Z:.4f} deep={deep}", flush=True)
# the 19-word fiber at (27,17), residue 2 Delta/5, and its neighbours
A, K = 27, 17
D = (1 << A) - 3 ** K
for k in range(5):
    t = k * D // 5
    print(f"(27,17) fiber at residue {k}*Delta/5 = {t}: {count_res(A, K, D, t)} words")
# arithmetic referee F4: words with 23 | S at (24,14)
A, K = 24, 14
print(f"(24,14): #{{w : 23 | S(w)}} = {count_res(A, K, 23, 0)}  (A ln A = {A*np.log(A):.1f}, N/23 = {comb(A,K)/23:.1f})")
