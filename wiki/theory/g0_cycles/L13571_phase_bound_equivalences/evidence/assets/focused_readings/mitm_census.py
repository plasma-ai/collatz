"""Exact closing counts H(A,K) = #{w : |Delta| divides S(w)} by a meet-in-the-middle split
w = u v, |u| = a = floor(A/2), using S(uv) = 3^wt(v) S(u) + 2^a S(v) (concatenation rule).
Covers every strip cell (4/7 < K/A < log_3 2) and every twin-strip cell
(log2 3 + log2(14/15) < A/K < log2 3) with Amin <= A <= Amax; optional extra modulus divisor g:
counts c(|Delta|/g) = #{w : (|Delta|/g) divides S(w)} when g divides Delta.
Usage: mitm_census.py Amin Amax [selftest]
"""
import sys, os, time
from fractions import Fraction
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from jlib import words_by_weight_numpy

def strip(A, K):
    return 7 * K > 4 * A and 3 ** K < (1 << A)
def twin(A, K):
    return 3 ** K > (1 << A) and (5 ** K) * (1 << A) > 14 ** K

_cache = {}
def groups(L):
    if L not in _cache:
        _cache[L] = words_by_weight_numpy(L)
    return _cache[L]

def count_mod(A, K, mod):
    """#{w in W(A,K) : mod | S(w)}, exact."""
    a = A // 2
    b = A - a
    Ga, Gb = groups(a), groups(b)
    total = 0
    c2 = pow(2, a, mod)
    for j in range(max(0, K - b), min(a, K) + 1):
        U = Ga[j]
        V = Gb[K - j]
        c3 = pow(3, K - j, mod)
        rv = np.array([(c2 * s) % mod for s in V.tolist()], dtype=np.int64) if mod >= 2**31 else (V % mod) * c2 % mod
        rv.sort()
        tu = np.array([(-c3 * s) % mod for s in U.tolist()], dtype=np.int64) if mod >= 2**31 else (-(U % mod) * c3) % mod
        left = np.searchsorted(rv, tu, side="left")
        right = np.searchsorted(rv, tu, side="right")
        total += int((right - left).sum())
    return total

if __name__ == "__main__":
    Amin, Amax = int(sys.argv[1]), int(sys.argv[2])
    if len(sys.argv) > 3 and sys.argv[3] == "selftest":
        # compare with brute force over all words for A <= 16, every K
        for A in range(2, 17):
            G = words_by_weight_numpy(A)
            for K in range(1, A):
                D = abs((1 << A) - 3 ** K)
                bf = int(np.count_nonzero(G[K] % D == 0))
                mm = count_mod(A, K, D)
                assert bf == mm, (A, K, bf, mm)
        print("selftest: MITM count equals brute force on every cell 2 <= A <= 16")
    t0 = time.time()
    for A in range(Amin, Amax + 1):
        for K in range(1, A):
            if not (strip(A, K) or twin(A, K)):
                continue
            Dl = (1 << A) - 3 ** K
            D = abs(Dl)
            N = 1
            from math import comb
            N = comb(A, K)
            H = count_mod(A, K, D)
            deep = D >= (1 << (A - 1))
            kind = "strip" if Dl > 0 else "twin"
            print(f"{kind} ({A},{K}) Delta={Dl} N={N} deep={deep} H={H} |Delta|H/N={float(Fraction(D*H, N)):.6g} "
                  f"N/|Delta|={N/D:.4f} atom |Delta|/N={D/N:.4f}", flush=True)
    print(f"done in {time.time()-t0:.1f}s")
