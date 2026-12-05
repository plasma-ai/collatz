"""Pinning-law census (uses the PROVED pinning law, judge_proofs.txt Part 2, and the CHECKED convergence
runs conv_T_1e7.out / conv_Tp_1e7.out, X0 = 10^7).
 (1) exact check of 3|Delta| M(A,K) <= K max(2^A,3^K) on every cell 1 <= K <= A <= Amax_ineq;
 (2) exact closing counts H on every cell with A <= Amax_list from the known cycles, after checking M <= X0;
 (3) scan A <= Amax_scan for the first cells of the sectors Sigma(X) = {3^K < 2^A, M(A,K) >= X+1} and
     Sigma'(X) = {3^K > 2^A, M'(A,K) >= X+1}, for X = 2*10^5 and 10^7 (exact integer inequalities);
     below the first sector cell every Delta>0 (resp. Delta<0) cell has M <= X;
 (4) exact family values |Delta| H/N on (2r,r), (3r,2r), (11r,7r).
Usage: pin_census.py Amax_ineq Amax_list Amax_scan
"""
import sys, os, math
from fractions import Fraction
from math import comb
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from jlib import pin_M

Amax_ineq, Amax_list, Amax_scan = map(int, sys.argv[1:4])
X0 = 10 ** 7
T_cycles = [(2, 1, 1)]                      # (least period p, odd count k, minimum) of known T cycles
Tp_cycles = [(1, 1, 1), (3, 2, 5), (11, 7, 17)]  # known T' cycles

def H_known(A, K, M, cycles):
    H = 0
    for (p, k, mn) in cycles:
        if A % p == 0 and K == (A // p) * k:
            assert mn <= M, ("known cycle above the pinning bound", A, K, p, k, mn, M)
            H += p
    return H

# (1) inequality
worst = (0.0, None)
cnt = 0
for A in range(1, Amax_ineq + 1):
    P = 1 << A
    for K in range(1, A + 1):
        B = 3 ** K
        if P == B:
            continue
        M = pin_M(A, K)
        lhs = 3 * abs(P - B) * M
        rhs = K * max(P, B)
        assert lhs <= rhs, (A, K)
        cnt += 1
        if M > 0:
            ratio = lhs / rhs
            if ratio > worst[0]:
                worst = (ratio, (A, K, M))
print(f"(1) 3|Delta|M <= K max(2^A,3^K) holds exactly on all {cnt} cells 1 <= K <= A <= {Amax_ineq}; "
      f"largest ratio {worst[0]:.6f} at {worst[1]}")

# (2) census
strip_cells = twin_cells = 0
nonzero = []
undetermined = []
maxM_pos = (0, None)
for A in range(1, Amax_list + 1):
    P = 1 << A
    for K in range(1, A + 1):
        B = 3 ** K
        if P == B:
            continue
        M = pin_M(A, K)
        if M > X0:
            undetermined.append((A, K, M))
            continue
        if P > B:
            H = H_known(A, K, M, T_cycles)
            if M > maxM_pos[0]:
                maxM_pos = (M, (A, K))
        else:
            H = H_known(A, K, M, Tp_cycles)
        if 7 * K > 4 * A and B < P:
            strip_cells += 1
            assert H == 0
        if B > P and (5 ** K) * P > 14 ** K:
            twin_cells += 1
        if H:
            nonzero.append((A, K, H))
print(f"(2) all cells 1 <= K <= A <= {Amax_list}: undetermined (M > 10^7): {undetermined}")
print(f"    strip cells: {strip_cells}, every one H = 0; twin-strip cells: {twin_cells}")
print(f"    largest M on Delta>0 cells: {maxM_pos}")
fam = {}
for (A, K, H) in nonzero:
    g = math.gcd(A, K)
    fam.setdefault((A // g, K // g, H), []).append(A)
for key in sorted(fam):
    print(f"    H={key[2]} exactly on the ray ({key[0]}r,{key[1]}r) for r = {[a // key[0] for a in fam[key]][:5]}... "
          f"({len(fam[key])} cells, all multiples up to A={Amax_list})")
# every multiple present?
for (a0, k0, H) in fam:
    rs = [a // a0 for a in fam[(a0, k0, H)]]
    assert rs == list(range(1, Amax_list // a0 + 1)), (a0, k0, rs[:10])
print("    each nonzero ray contains every multiple r with r*A0 <= Amax_list; no other cell has H > 0")

# (3) sector scan
def first_sector(X, Amax):
    first_pos = first_neg = None
    B = 1  # 3^K for the current K
    K = 0
    for A in range(1, Amax + 1):
        P = 1 << A
        while B * 3 < P:
            B *= 3
            K += 1
        # now 3^K < 2^A < 3^(K+1)  (K = K+ the largest K with Delta>0)
        if first_pos is None and K >= 1:
            # M(A,K) >= X+1  iff  2^A (X+1)^K <= (3X+4)^K
            lhs = A * math.log(2) + K * math.log(X + 1)
            rhs = K * math.log(3 * X + 4)
            if rhs - lhs > -1e-6:
                if P * (X + 1) ** K <= (3 * X + 4) ** K:
                    first_pos = (A, K)
        if first_neg is None:
            K2 = K + 1
            lhs = K2 * math.log(3 * X + 2)
            rhs = A * math.log(2) + K2 * math.log(X + 1)
            if rhs - lhs > -1e-6:
                if (3 * X + 2) ** K2 <= P * (X + 1) ** K2:
                    first_neg = (A, K2)
        if first_pos and first_neg:
            break
    return first_pos, first_neg

for X in (200000, 10 ** 7):
    fp, fn = first_sector(X, Amax_scan)
    print(f"(3) X={X}: first cell of Sigma(X) (Delta>0, M >= X+1): {fp}; first cell of Sigma'(X) (Delta<0, M' >= X+1): {fn}")

# (4) families
print("(4) exact family values (H from (2) and from the proved pinning bound on the ray):")
for (a0, k0, H0, name) in [(2, 1, 2, "trivial (2r,r)"), (3, 2, 3, "5-cycle (3r,2r)"), (11, 7, 11, "17-cycle (11r,7r)")]:
    out = []
    for r in [1, 2, 4, 8, 16, 32, 64, 128, 256, 512]:
        A, K = a0 * r, k0 * r
        D = abs((1 << A) - 3 ** K)
        v = Fraction(D * H0, comb(A, K))
        deep = D >= (1 << (A - 1))
        out.append(f"r={r}:{float(v):.4g}(log2/A={math.log2(v)/A:.4f}{',deep' if deep else ''})")
    print(f"    {name}: " + "; ".join(out))
for r in (64, 256, 512):
    v = 2 * (4 ** r - 3 ** r) / comb(2 * r, r)
    print(f"    trivial r={r}: 1+R = {v:.4f}, 2 sqrt(pi r) = {2*math.sqrt(math.pi*r):.4f}")
# limiting exponents
k = 2 / 3
print(f"    limits: (3r,2r) {(2*math.log2(3)) / 3 - (-k*math.log2(k)-(1-k)*math.log2(1-k)):.5f}; "
      f"(11r,7r) {7*math.log2(3)/11 - (-(7/11)*math.log2(7/11)-(4/11)*math.log2(4/11)):.5f}")
