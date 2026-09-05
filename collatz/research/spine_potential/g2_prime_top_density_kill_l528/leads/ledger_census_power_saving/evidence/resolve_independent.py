#!/usr/bin/env python3
"""RESOLVE 135.1 independent verifier — fresh code, no reuse of attack or
converge drivers. Exact integer/Fraction arithmetic throughout; every verdict
printed. Re-run: venv python resolve_independent.py  (stdlib only).
"""

from fractions import Fraction
import random

OK = True


def check(name: str, cond: bool) -> None:
    global OK
    OK = OK and cond
    print(f"  [{'PASS' if cond else 'FAIL'}] {name}")


# ---------------------------------------------------------------- section 1
print("SECTION 1 — NW-1: the sharp exponent 138/139 (exact integers)")

# tilt identity: A = 10^20/(9^9*11^11) equals ((1+y)/2)^20 / y^11 at y=11/9
A = Fraction(10**20, 9**9 * 11**11)
y = Fraction(11, 9)
check("tilt identity A == ((1+y)/2)^20 / y^11 at y=11/9",
      A == ((1 + y) / 2) ** 20 / y**11)

# r = A^(1/20) <= 2^(-1/q)  <=>  2^20 * 10^(20q) <= (9^9*11^11)^q
def q_holds(q: int) -> bool:
    return 2**20 * 10 ** (20 * q) <= (9**9 * 11**11) ** q

check("q=139 holds: 2^20*10^(20*139) <= (9^9*11^11)^139", q_holds(139))
check("q=138 FAILS: 2^20*10^(20*138) > (9^9*11^11)^138", not q_holds(138))

# dossier-internal conservative route: ln 2 < 7/10 gives delta2 <= 139/140.
# ln 2 < 7/10  <=>  2 < e^(7/10)  <=>  2^10 < e^7; rational lower bracket on e
e_lo = Fraction(27182, 10000)
# e_lo < e certified by the alternating truncation 1+1+1/2+...+1/8! > 27182/10000
e_series = sum(Fraction(1, __import__("math").factorial(k)) for k in range(9))
check("e lower bracket certified: sum_{k<=8} 1/k! > 27182/10000 and is < e",
      e_series > e_lo)
check("ln2 < 7/10 via 2^10 < (27182/10000)^7", 2**10 < e_lo**7)

# survival checks at the new exponent
check("collapse coefficient survives: 19/20 <= 138/139",
      Fraction(19, 20) <= Fraction(138, 139))
check("dyadic bracket certificate: 2*277^139 >= 278^139",
      2 * 277**139 >= 278**139)
check("b1's own bracket certificates: 2*39^20>=40^20 and 2*399^200>=400^200",
      2 * 39**20 >= 40**20 and 2 * 399**200 >= 400**200)

# ---------------------------------------------------------------- section 2
print("SECTION 2 — NW-6: KS-LEDGER absolute bound, my own closed form")

# head: sum_{j=2..28} j * 2^(j-1) * 2^-j = sum j/2 = 405/2  (capacity pays it)
head = sum(Fraction(j, 2) for j in range(2, 29))
check("head sum_{j=2..28} j/2 == 405/2", head == Fraction(405, 2))

# closed form Sum_{j>=0} j(j+1)r^j = 2r/(1-r)^3, verified at two rationals by
# exact partial sums + explicit geometric tail bracket:
#   tail_{j>N} j(j+1)r^j <= (N+1)(N+2) r^(N+1) / (1-r)^3  (crude but valid
#   since j(j+1) <= (N+1)(N+2) * r^{-(j-N-1)} * ((j(j+1)/(N+1)(N+2)) r^{j-N-1}
#   ... instead use ratio bound: for j>N, j(j+1)r^j <= (N+1)(N+2) r^(N+1) *
#   (r')^(j-N-1) with r' = r * max_{j>N} ((j+1)(j+2))/(j(j+1)) <= r*(N+3)/(N+1)
for r_test in (Fraction(1, 2), Fraction(2, 3)):
    N = 200
    partial = sum(j * (j + 1) * r_test**j for j in range(N + 1))
    rp = r_test * Fraction(N + 3, N + 1)
    assert rp < 1
    tail_hi = Fraction((N + 1) * (N + 2)) * r_test ** (N + 1) / (1 - rp)
    closed = 2 * r_test / (1 - r_test) ** 3
    check(f"closed form brackets at r={r_test}: partial <= 2r/(1-r)^3 <= partial+tail",
          partial <= closed <= partial + tail_hi)

# my own absolute bound (exact rational, using the full-sum majorant):
# sum_{j>=2} j R_j 2^-j <= 405/2 + 8 * sum_{j>=29} j(j+1) r^j
#                       <= 405/2 + 8 * 2r/(1-r)^3      with r = 277/278
r = Fraction(277, 278)
bound_139 = head + 8 * 2 * r / (1 - r) ** 3
print(f"  absolute bound (beta=138/139): {float(bound_139):.6e} "
      f"(exact {bound_139.numerator}/{bound_139.denominator})")
check("beta=138/139 absolute bound <= 3.43e8", bound_139 <= Fraction(343, 1000) * 10**9)
r2 = Fraction(399, 400)
bound_200 = head + 8 * 2 * r2 / (1 - r2) ** 3
print(f"  absolute bound (beta=199/200 as filed): {float(bound_200):.6e}")
check("beta=199/200 absolute bound <= 1.022e9", bound_200 <= Fraction(1022, 1000) * 10**9)

# polynomial moments: for every m, sum j^m (j+1) r^j < inf since r<1 — ratio
# certificate for m=5 at j >= 2000: t_{j+1}/t_j = r ((j+1)/j)^5 (j+2)/(j+1)
# is decreasing in j, so r*(2001/2000)^5*(2002/2001) < 1 bounds the whole tail
ratio_cert = r * Fraction(2001, 2000) ** 5 * Fraction(2002, 2001)
check("m=5 moment ratio certificate r*(2001/2000)^5*(2002/2001) < 1 at j>=2000",
      ratio_cert < 1)

# negative control boundary: first J >= 29 with 8(J+1)2^(138J/139) < 2^J/J^2,
# i.e. (8(J+1)J^2)^139 < 2^J  exactly (real exponent, no floor)
def census_beats_control(J: int) -> bool:
    return (8 * (J + 1) * J * J) ** 139 < 2**J

first = None
J = 29
while first is None and J < 10**5:
    if census_beats_control(J):
        first = J
    J += 1
print(f"  first J with (8(J+1)J^2)^139 < 2^J: {first}")
check("exact real-exponent crossover is J=5611 (converge's 5561 is the "
      "floored-exponent variant its driver coded)", first == 5611)
check("boundary sharp: J=5610 fails the exact form", not census_beats_control(5610))
# reproduce the converge driver's floored-exponent variant to show both are
# internally consistent readings:
first_floored = next(j for j in range(29, 20001)
                     if 8 * (j + 1) * (1 << (138 * j // 139)) < (1 << j) // (j * j))
print(f"  floored-exponent variant crossover: {first_floored}")
check("floored variant reproduces converge's 5561", first_floored == 5561)

# ---------------------------------------------------------------- section 3
print("SECTION 3 — certificate table: two independent points, proxy AND true ints")

BETA = Fraction(199, 200)

def proxy(c: Fraction, J: int):
    e = ((J - 2) * c.denominator) // c.numerator - 3
    occ_bits = e + 1
    shift = (BETA.numerator * J) // BETA.denominator + 1
    cap_bits = (8 * (J + 1)).bit_length() + shift
    return e, occ_bits, shift, cap_bits, occ_bits - cap_bits

for (cn, cd, J, expect) in ((221, 220, 1_000_000, None), (206, 205, 10_000_000, None)):
    c = Fraction(cn, cd)
    e, occ_bits, shift, cap_bits, viol = proxy(c, J)
    occupancy = 1 << e                      # 2^e
    cap = 8 * (J + 1) * (1 << shift)        # 8(J+1) 2^(floor(199J/200)+1)
    true_exceeds = occupancy > cap
    print(f"  c={cn}/{cd}, J={J}: occ_bits={occ_bits}, cap_bits={cap_bits}, "
          f"violation={viol}, true 2^e > cap: {true_exceeds}")
    check(f"c={cn}/{cd},J={J}: proxy sign agrees with true integer comparison",
          (viol >= 1) == true_exceeds or (viol <= 0 and not true_exceeds))

# faithfulness direction: violation_bits >= 1 certifies 2^e > cap
# (cap < 2^cap_bits <= 2^e when e+1-cap_bits >= 1); spot-proved above by
# construction on both points.

# ---------------------------------------------------------------- section 4
print("SECTION 4 — NW-2 increment identity on random words (my own code)")

random.seed(135)
ok_all = True
for trial in range(200):
    blocks = [(random.randint(1, 6), random.randint(1, 6)) for _ in range(12)]
    c_j = 0
    N_j = 0
    D_j = 0
    gam_prev = Fraction(0)
    for (d, g) in blocks:
        # deposit recursion c_{j+1} = 3^d c_j + 2^{N_j} (3^d - 2^d)
        c_next = 3**d * c_j + 2**N_j * (3**d - 2**d)
        rho_j = None
        if D_j or N_j or True:
            # rho_j defined by 2^rho_j = 3^{D_j}/2^{N_j} (rational exponent ok:
            # compare via the exact rational 3^{D_j}/2^{N_j} itself)
            pow2_rho = Fraction(3**D_j, 2**N_j)
        gam_next = Fraction(c_next, 3 ** (D_j + d))
        # claimed: gam_next - gam_prev == 2^{-rho_j} (1 - (2/3)^d)
        #        == (2^{N_j}/3^{D_j}) * (1 - 2^d/3^d)
        rhs = Fraction(2**N_j, 3**D_j) * (1 - Fraction(2**d, 3**d))
        if gam_next - gam_prev != rhs:
            ok_all = False
            break
        # bracket: increment in (0, 2^{-rho_j}]
        if not (0 < gam_next - gam_prev <= Fraction(2**N_j, 3**D_j)):
            ok_all = False
            break
        c_j, gam_prev = c_next, gam_next
        D_j += d
        N_j += d + g
check("increment identity + bracket hold on 200 random 12-block words", ok_all)

# MASTER consistency on a real orbit (seed 27), my own implementation:
def odd_T_blocks(n: int, nblocks: int):
    """Follow the shortcut orbit of odd n, returning (d_i, g_i) blocks and
    anchor values x_{r_j} (the odd value after each block's halvings end)."""
    x = n
    blocks = []
    anchors = []
    for _ in range(nblocks):
        d = 0
        while x % 2 == 1:
            x = (3 * x + 1) // 2
            d += 1
        # x now even: the down steps
        g = 0
        while x % 2 == 0:
            x //= 2
            g += 1
        blocks.append((d, g))
        anchors.append(x)
    return blocks, anchors

n0 = 27
blocks, anchors = odd_T_blocks(n0, 30)
c_j, N_j, D_j = 0, 0, 0
master_ok = True
for (d, g), anchor in zip(blocks, anchors):
    c_j = 3**d * c_j + 2**N_j * (3**d - 2**d)
    D_j += d
    N_j += d + g
    if 2**N_j * anchor != 3**D_j * n0 + c_j:
        master_ok = False
        break
check("MASTER 2^{N_j} x_{r_j} = 3^{D_j} n + c_j on seed 27, 30 blocks (my code)",
      master_ok)

print()
print("ALL PASS" if OK else "AT LEAST ONE FAILURE")
raise SystemExit(0 if OK else 1)
