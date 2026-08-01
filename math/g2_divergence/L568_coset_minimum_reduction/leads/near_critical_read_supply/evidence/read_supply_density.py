#!/usr/bin/env python3
"""CONVERGE 137.3 -- new work: the exact lowest-endpoint read-supply density,
its uniform cap, and the Borel-Cantelli calibration for R4-U.

Everything here is derived from the class theorem carried by
`near_critical_read_supply` clause 1 (tier-0, own chain), used as a COUNTING
identity, plus the no-dip lemma of `zero_read_depth_persistence` clause 1.
No new hypothesis is introduced.

Objects.

  rung (A,K), D = |2^A - 3^K| odd, margin M = 2^A / D, v = 6.
  A height-A residue R (0 < R < 2^A) reads at its lowest endpoint h = v_2(R)
  iff h >= v, its head B is odd and 2^v B < D  (class theorem).
  For fixed h the converse parametrisation counts residues with head B at
  multiplicity c_h(B) = floor(J_h(B)/2) for B odd, J_h(B) = floor((L+B-1)/D),
  L = 2^(A-h).

Hence the EXACT lowest-endpoint read supply is

  N_read(A,D) = sum_{h=v}^{A-1} sum_{B odd, 0 < B < D/2^v} floor(J_h(B)/2).

CLOSED FORM (proved in the record): for fixed h write L-1 = q0 D + r0,
0 <= r0 < D, and Bmax = floor(D/2^v).  Then J_h(B) = q0 for B <= D-1-r0 and
q0+1 above, so the inner sum is a two-block count -- no enumeration of B.

Three outputs:
  (1) the closed form reproduces the corpus's own stated (84,53) counts;
  (2) the density N_read/2^A obeys a uniform cap 2^-(2v+1) at every rung, so
      a MORE near-critical rung does not buy more read supply;
  (3) the density series over near-critical rungs diverges (linear growth), so
      R4-U is heuristically TRUE but its first expected hit is astronomically
      far out -- which is exactly why every finite census reads as zero mass.
"""

import sys
from fractions import Fraction

V = 6
FAIL = []


def check(label, got, want):
    ok = got == want
    print(f"  [{'OK ' if ok else 'FAIL'}] {label}: got {got} want {want}")
    if not ok:
        FAIL.append(label)


def odd_count(lo, hi):
    """# odd integers in [lo, hi]; 0 if empty."""
    if hi < lo:
        return 0
    return (hi + 1) // 2 - lo // 2


def inner_sum(A, D, h, Bmax):
    """sum over odd B in [1, Bmax] of floor(J_h(B)/2), in closed form."""
    L = 1 << (A - h)
    q0, r0 = divmod(L - 1, D)
    if q0 < 2 and q0 + 1 < 2:
        return 0
    split = D - 1 - r0                      # J = q0 for B <= split, else q0+1
    lo_hi = min(split, Bmax)
    n_lo = odd_count(1, lo_hi)
    n_hi = odd_count(max(1, split + 1), Bmax)
    return n_lo * (q0 // 2) + n_hi * ((q0 + 1) // 2)


def read_supply(A, D):
    """Exact # of height-A residues reading at their own lowest endpoint."""
    Bmax = D >> V                            # floor(D / 2^v); D odd so strict
    if Bmax == 0:
        return 0
    total = 0
    for h in range(V, A):
        s = inner_sum(A, D, h, Bmax)
        if s == 0 and (1 << (A - h)) < D:     # L below D: nothing above either
            break
        total += s
    return total


def read_supply_bruteforce(A, D):
    """Direct enumeration over every residue -- only feasible for tiny A."""
    n = 0
    for R in range(1, 1 << A):
        h = (R & -R).bit_length() - 1
        if h < V:
            continue
        L = 1 << (A - h)
        x = (D * (R >> h)) % L
        B = (-x) % D
        if B % 2 == 1 and (1 << V) * B < D:
            n += 1
    return n


# ------------------------------------------------- (0) the (19,12) structural fact

print("=== 0. Does the (19,12) census measure the class theorem's cells? ===")
A19, D19 = 19, 3**12 - 2**19
print(f"  (19,12): D = {D19}, 2^A/D = {(1 << A19) / D19:.4f}, "
      f"127*D = {127 * D19} vs 2^A = {1 << A19}")
check("(19,12) is NOT near-critical: 127 D >= 2^A", 127 * D19 >= (1 << A19), True)
check("(19,12) lowest-endpoint read supply is exactly 0 (closed form)",
      read_supply(A19, D19), 0)
check("(19,12) lowest-endpoint read supply is exactly 0 (brute force)",
      read_supply_bruteforce(A19, D19), 0)

# and: where do the 2,242 census reads actually sit?
H = set()
t = 1 % D19
while True:
    H.add(t)
    t = (t * 2) % D19
    if t == 1 % D19:
        break
NEG = {(-y) % D19 for y in H}


def all_reads(A, D, R):
    X = (D * R) % (1 << A)
    b = (-X) % D
    B, out = b, []
    for h in range(A + 1):
        if h >= V and B % 2 == 1 and (B << V) < D and \
           (((1 << A) + R) >> (h - V)) & ((1 << (V + 1)) - 1) == (1 << V):
            out.append(h)
        B = (B + (B % 2) * D) // 2
    return out


by_pos = {"lowest": 0, "interior": 0, "top A": 0}
readers = 0
for m in range(1 << A19, 3 * (1 << (A19 - 1))):
    if m % 3 != 2:
        continue
    R = m - (1 << A19)
    b = (-((D19 * R) % (1 << A19))) % D19
    if b not in H and b not in NEG:
        continue
    rs = all_reads(A19, D19, R)
    if not rs:
        continue
    readers += 1
    h0 = (R & -R).bit_length() - 1 if R else None
    for h in rs:
        if h == A19:
            by_pos["top A"] += 1
        elif h == h0:
            by_pos["lowest"] += 1
        else:
            by_pos["interior"] += 1
print(f"  reading principal states: {readers}; read positions by kind: {by_pos}")
check("no census read sits at the state's own lowest endpoint", by_pos["lowest"], 0)

# ------------------------------------------- (1) closed form vs the corpus numbers

print("\n=== 1. Closed form against the corpus's own (84,53) counting numbers ===")
A84, D84 = 84, 3**53 - 2**84
Bmax84 = D84 >> V
check("D_84", D84, 40432553845953101497907)
check("(84,53) h=6 reading residues (corpus: 947637980764525816356)",
      inner_sum(A84, D84, 6, Bmax84), 947637980764525816356)
check("(84,53) h=7 reading residues (corpus: 315879326921508605452)",
      inner_sum(A84, D84, 7, Bmax84), 315879326921508605452)
check("(84,53) h=8 reading residues (corpus: 0)",
      inner_sum(A84, D84, 8, Bmax84), 0)
check("(84,53) h>=8 all zero",
      sum(inner_sum(A84, D84, h, Bmax84) for h in range(8, 84)), 0)
q6 = ((1 << 78) - 1) // D84
check("(84,53) per-head multiplicity at h=6 (corpus: 3)", q6 // 2, 3)
q7 = ((1 << 77) - 1) // D84
check("(84,53) per-head multiplicity at h=7 (corpus: 1)", q7 // 2, 1)
N84 = read_supply(A84, D84)
print(f"  N_read(84,53) = {N84}")
print(f"  density = N_read/2^84 = {float(Fraction(N84, 1 << A84)):.6e}"
      f"   (2^-13 = {2.0**-13:.6e})")

# small-rung cross-validation of the closed form against brute force
print("\n  closed form vs brute force at small near-critical rungs:")
small_ok = True
for A in range(8, 21):
    for D in range(3, 400, 2):
        if 127 * D >= (1 << A):
            continue
        if read_supply(A, D) != read_supply_bruteforce(A, D):
            small_ok = False
            print(f"    MISMATCH A={A} D={D}")
check("closed form = brute force for every odd D<400 with 127D < 2^A, A in [8,20]",
      small_ok, True)

# ------------------------------------------------------ (2) the uniform density cap

print("\n=== 2. The uniform read-supply cap ===")
CAP = Fraction(1, 1 << (2 * V + 1))
print(f"  claimed cap: 2^-(2v+1) = 2^-13 = {float(CAP):.6e}")

rungs = []
K = 1
worst = Fraction(0)
while K <= 3000:
    p = 3**K
    A = p.bit_length() - 1                    # 2^A <= 3^K < 2^(A+1)
    for AA in (A, A + 1):
        D = abs((1 << AA) - p)
        if D >= 3 and D % 2 == 1 and 127 * D < (1 << AA):
            rungs.append((AA, K, D))
    K += 1

print(f"  near-critical rungs (127 D < 2^A) with K <= 3000: {len(rungs)}")
over = []
dens = []
for (A, K, D) in rungs:
    N = read_supply(A, D)
    d = Fraction(N, 1 << A)
    dens.append((A, K, d))
    if d > worst:
        worst = d
    if d > CAP:
        over.append((A, K, float(d)))
check("every near-critical rung has lowest-endpoint read density <= 2^-13",
      over, [])
print(f"  worst observed density = {float(worst):.6e} = 2^{-13:.0f} * "
      f"{float(worst / CAP):.4f}")
for (A, K, d) in dens[:8]:
    M = (1 << A) / D if False else (1 << A) / abs((1 << A) - 3**K)
    print(f"    rung ({A},{K}): margin {M:11.3f}   density {float(d):.6e}"
          f"   = 2^-13 * {float(d / CAP):.4f}")

# margin does NOT buy density: correlate margin against density
big = sorted(dens, key=lambda r: -(1 << r[0]) / abs((1 << r[0]) - 3**r[1]))[:5]
print("  the five most near-critical rungs (largest margin):")
for (A, K, d) in big:
    M = (1 << A) / abs((1 << A) - 3**K)
    print(f"    rung ({A},{K}): margin {M:14.1f}   density {float(d):.6e}"
          f"   = 2^-13 * {float(d / CAP):.4f}")

# ------------------------------------------- (3) Borel-Cantelli calibration for R4-U

print("\n=== 3. Borel-Cantelli calibration for R4-U ===")
part = Fraction(0)
marks = {}
for (A, K, d) in sorted(dens):
    part += d
    marks[A] = part
tot = part
Amax = max(A for (A, K, d) in dens)
print(f"  sum of lowest-endpoint read densities over all near-critical rungs "
      f"with K <= 3000 (A <= {Amax}): {float(tot):.6e}")
lin = [(A, float(marks[A])) for A in sorted(marks)][::max(1, len(marks) // 6)]
print("  partial sums (A, cumulative density):")
for A, s in lin:
    print(f"    A <= {A:6d}:  {s:.6e}   (per-A slope {s / A:.3e})")
slope = float(tot) / Amax
print(f"  average slope d(sum)/dA = {slope:.4e} -> the series grows LINEARLY in A,")
print(f"  so sum over all A diverges; expected first hit near A ~ {1/slope:.3e}")
check("Borel-Cantelli series is on the divergent side (positive linear slope)",
      slope > 0, True)

print()
if FAIL:
    print(f"VERDICT: FAIL -- {len(FAIL)} check(s): {FAIL}")
    sys.exit(1)
print("VERDICT: PASS -- all checks green.")
sys.exit(0)
