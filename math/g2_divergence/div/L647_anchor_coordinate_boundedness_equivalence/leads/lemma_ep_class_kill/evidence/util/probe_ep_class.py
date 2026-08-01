#!/usr/bin/env python3
"""Scratch probe (survey 04, provable-now class): exact int/Fraction only.

Checks, all exact:
  P1  (2,1)^inf block word: corner certificates at V=1 (integer power
      comparisons; ledger term 2^{-rho_j} = (8/9)^j exactly, sum = 8).
  P2  n_min(j) computed independently from the cylinder residue
      (-c_j 3^{-D_j} mod 2^{N_j}) equals 2^{N_j} - 5; A1 identity holds;
      Phi_j strictly increasing; Phi_j/2^{N_j} -> 1 from below;
      L260 T3 floor 2^{N_j} <= 1*n_min + 5 attained with equality.
  P3  n_min(j) realizes the j-prefix: forward T-iteration parity match.
  P4  eventually periodic with pre-period block (1,2), tail (2,1)^inf:
      corner at V=1 (H2 cofinal on tail), n_min(j)/2^{N_j} -> const > 0.
  P5  twin break: 5 -> 7 -> 10 -> 5 under the 3x-1 shortcut realizes the
      SAME letter word (1,1,0)^inf, i.e. block word (2,1)^inf; the plus
      lane 2-adic seed of that word is -5 (negative rational: no positive
      integer realizer).
  P6  aperiodic boundary exhibit (finite evidence ONLY): Thue-Morse code
      eps in (2+eps_j, 1); table of log2 n_min(j) vs N_j.
Exit 0 = all checks pass.
"""
from fractions import Fraction

def blocks_to_word(blocks):
    w = []
    for d, g in blocks:
        w += [1]*d + [0]*g
    return w

def carries(blocks):
    """Return per-prefix (D_j, N_j, c_j) for j = 1..len(blocks)."""
    D = N = c = 0
    out = []
    for d, g in blocks:
        c = 3**d * c + 2**N * (3**d - 2**d)   # deposit recursion
        D += d
        N += d + g
        out.append((D, N, c))
    return out

def n_min_of(D, N, c):
    """Least positive member of the j-prefix cylinder: n = -c*3^{-D} mod 2^N."""
    inv = pow(3**D, -1, 2**N)
    r = (-c * inv) % 2**N
    return r if r != 0 else 2**N

def phi_of(D, N, c):
    """Phi_j = rep_{3^D}(c*2^{-N})/2^{rho}, rho = D log2 3 - N; exact Fraction.
    rep computed at conductor 3^D; 2^{rho} = 3^D/2^N exact."""
    rep = (c * pow(2**N, -1, 3**D)) % 3**D
    if rep == 0:
        rep = 3**D
    return Fraction(rep * 2**N, 3**D)

def T_word(n, steps):
    w = []
    x = n
    for _ in range(steps):
        if x % 2 == 1:
            w.append(1); x = (3*x + 1)//2
        else:
            w.append(0); x = x//2
    return w

def twin_word(n, steps):
    w = []
    x = n
    for _ in range(steps):
        if x % 2 == 1:
            w.append(1); x = (3*x - 1)//2
        else:
            w.append(0); x = x//2
    return w

fails = 0
def check(name, cond):
    global fails
    print(("PASS " if cond else "FAIL ") + name)
    if not cond:
        fails += 1

# ---- P1: corner certificates for (2,1)^inf at V = 1 ----
J = 40
blocks = [(2, 1)] * J
pre = carries(blocks)
# NT: rho_j = j*(2 log2 3 - 3) > 0 increments, certified 3^2 = 9 > 8 = 2^3
check("P1 NT integer certificate 3^2 > 2^3", 3**2 > 2**3)
# ledger term exact: 2^{-rho_j} = 2^{N_j}/3^{D_j} = (8/9)^j
check("P1 ledger term (8/9)^j exact",
      all(Fraction(2**N, 3**D) == Fraction(8, 9)**(j+1)
          for j, (D, N, c) in enumerate(pre)))
# H2_1 at every index: 3*d_{j+1} = 6 <= 2*g_j + 5 = 7
check("P1 H2_1 everywhere", 3*2 <= 2*1 + 5*1)

# ---- P2: n_min, A1, Phi ----
ok_nmin = ok_a1 = ok_t3 = True
phis = []
for j, (D, N, c) in enumerate(pre):
    nm = n_min_of(D, N, c)
    if 2**N > 5 and nm != 2**N - 5:
        ok_nmin = False
    rep = (c * pow(2**N, -1, 3**D)) % 3**D
    if rep * 2**N != 3**D * nm + c:            # A1 storage identity
        ok_a1 = False
    if 2**N != 1*nm + 5 and 2**N > 5:          # T3 floor attained (d=1,a=5)
        ok_t3 = False
    phis.append(phi_of(D, N, c))
check("P2 n_min(j) = 2^{N_j} - 5 (independent cylinder computation)", ok_nmin)
check("P2 A1 identity rep*2^N = 3^D n_min + c at all 40 prefixes", ok_a1)
check("P2 T3 floor 2^{N_j} = n_min + 5 attained with equality", ok_t3)
check("P2 Phi strictly increasing", all(a < b for a, b in zip(phis, phis[1:])))
check("P2 Phi_j < 2^{N_j} ceiling", all(p < 2**pre[j][1] for j, p in enumerate(phis)))
r_first = Fraction(phis[0], 2**pre[0][1])
r_last = Fraction(phis[-1], 2**pre[-1][1])
check("P2 Phi_j/2^{N_j} -> 1 from below (monotone exhibit)",
      r_first < r_last < 1 and 1 - r_last < Fraction(1, 2**100))
# Gamma bounded by exact ledger sum: Gamma_j = c_j/3^{D_j} < 8
check("P2 Gamma_j < sum(8/9)^i = 8",
      all(Fraction(c, 3**D) < 8 for D, N, c in pre))

# ---- P3: n_min realizes the prefix ----
D, N, c = pre[19]                              # j = 20, N = 60
nm = n_min_of(D, N, c)
check("P3 n_min(20) realizes 20-block prefix under T",
      T_word(nm, N) == blocks_to_word(blocks[:20]))

# ---- P4: eventually periodic, pre-period (1,2) then (2,1)^inf ----
blocks4 = [(1, 2)] + [(2, 1)] * (J - 1)
pre4 = carries(blocks4)
# corner at V=1: tail H2_1 cofinal (6 <= 7); NT: rho_j = -log2(3/8)... exact:
# rho after pre-period block = log2 3 - 3 < 0, then +log2(9/8) per tail block.
# seed of 100(110)^inf is -41/3 (x3 = -5 pulled back through 1,0,0);
# n_min(j) = (-41 * inv(3)) mod 2^{N_j}, so n_min/2^{N_j} -> 2/3 exactly.
ratios = [Fraction(n_min_of(D, N, c), 2**N) for D, N, c in pre4[5:]]
check("P4 n_min/2^{N_j} -> {1/3, 2/3} by parity of N_j (Theta(2^{N_j}) rate)",
      all(min(abs(r - Fraction(1, 3)), abs(r - Fraction(2, 3)))
          < Fraction(1, 2**10) for r in ratios[-10:])
      and all(r > Fraction(1, 4) for r in ratios[-10:]))
check("P4 seed -41/3 in every cylinder: 3*n_min(j) == -41 mod 2^{N_j}",
      all((3 * n_min_of(D, N, c) + 41) % 2**N == 0 for D, N, c in pre4[5:]))
# ---- P5: twin break ----
check("P5 twin cycle 5,7,10 realizes (1,1,0)^inf under (3x-1)/2 map",
      twin_word(5, 12) == [1, 1, 0]*4)
# plus-lane 2-adic seed of (1,1,0)^inf: x = c_1/(2^3 - 3^2) with c_1 = 5 -> -5
c1 = carries([(2, 1)])[0][2]
check("P5 plus-lane periodic seed = c_P/(2^{N_P}-3^{D_P}) = -5",
      Fraction(c1, 2**3 - 3**2) == -5)

# ---- P6: aperiodic Thue-Morse boundary exhibit (finite evidence only) ----
def thue_morse(n):
    return bin(n).count("1") % 2
blocks6 = [(2 + thue_morse(j), 1) for j in range(48)]
pre6 = carries(blocks6)
print("     P6 (finite evidence only) Thue-Morse code in (2+eps,1):")
for j in (7, 15, 23, 31, 39, 47):
    D, N, c = pre6[j]
    nm = n_min_of(D, N, c)
    print(f"       j={j+1:2d} N_j={N:3d} log2(n_min)={nm.bit_length()-1:3d} "
          f"n_min/2^N ~ {float(Fraction(nm, 2**N)):.6f}")

print()
print("ALL PASS" if fails == 0 else f"{fails} FAILURES")
raise SystemExit(0 if fails == 0 else 1)
