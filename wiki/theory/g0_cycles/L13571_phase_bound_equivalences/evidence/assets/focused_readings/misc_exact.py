"""Small exact checks: (i) onset of the failure of the +1-side pinning bound 1+R <= AK 2^A/(3N) on the twin rays
(H = 3 on (3r,2r), H = 11 on (11r,7r), PROVED in judge_proofs Part 2); (ii) exact sibling values quoted by the
arithmetic attack's Theorem 4 at (486,306) (e = 5, H0 = 54) and (62,36) (e = 17, H0 = 31), using the repetition
lower bound c(M_r) >= H0; (iii) largest ratio 3|Delta|M/(K max(2^A,3^K)) over cells with K <= A-1, A <= 300."""
import sys, os
from math import comb
from fractions import Fraction
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from jlib import pin_M

def onset(a0, k0, H0, rmax):
    first = None
    for r in range(1, rmax + 1):
        A, K = a0 * r, k0 * r
        D = abs((1 << A) - 3 ** K)
        fails = 3 * D * H0 > A * K * (1 << A)      # |Delta| H/N > AK 2^A/(3N)
        if fails and first is None:
            first = r
        if first is not None and not fails:
            return first, f"but holds again at r={r}"
    return first, f"fails for every r in [{first},{rmax}]"
print("(i) +1-side bound fails on (3r,2r) from r =", onset(3, 2, 3, 400))
print("    +1-side bound fails on (11r,7r) from r =", onset(11, 7, 11, 500))
for (A0, K0, e, H0, r) in ((27, 17, 5, 54, 18), (31, 18, 17, 31, 2)):
    A, K = A0 * r, K0 * r
    D = (1 << A) - 3 ** K
    assert D % e == 0
    val = Fraction((D // e) * H0, comb(A, K))
    print(f"(ii) ({A},{K}) e={e}: M_r H0/N = {float(val):.6g}; deep={D >= (1 << (A-1))}")
best = (0, None)
for A in range(2, 301):
    for K in range(1, A):
        P, B = 1 << A, 3 ** K
        if P == B:
            continue
        M = pin_M(A, K)
        if M:
            rt = Fraction(3 * abs(P - B) * M, K * max(P, B))
            if rt > best[0]:
                best = (rt, (A, K, M))
print(f"(iii) largest 3|Delta|M/(K max(2^A,3^K)) over 1 <= K <= A-1 <= 299: {float(best[0]):.6f} at {best[1]}")
bp = bn = (0, None)
for A in range(1, 301):
    for K in range(1, A + 1):
        P, B = 1 << A, 3 ** K
        if P == B:
            continue
        M = pin_M(A, K)
        if not M:
            continue
        rt = Fraction(3 * abs(P - B) * M, K * max(P, B))
        if P > B and rt > bp[0]:
            bp = (rt, (A, K, M))
        if P < B and rt > bn[0]:
            bn = (rt, (A, K, M))
print(f"(iv) A <= 300: largest ratio on Delta>0 cells {float(bp[0]):.6f} at {bp[1]}; on Delta<0 cells {float(bn[0]):.6f} at {bn[1]} (K = A allowed)")
