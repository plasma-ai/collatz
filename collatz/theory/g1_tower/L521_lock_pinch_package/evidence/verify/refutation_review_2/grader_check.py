#!/usr/bin/env python3
"""Grader spot-checks for the L521 review (exact integer/rational arithmetic
in every verdict path).  Routes chosen to differ from both the author's
evidence and the reviewer's attacks.py:
  G1  the C-to-T transfer Route 1 rests on, checked by running the charter
      map C itself and comparing with the T-window;
  G2  Route 1's display eps L3 N <= log2 x_s + eta~_N as an exact integer
      inequality on every actual dip prefix of several orbits;
  G3  clause (d): the chain funding -> LOCK at endpoint -> drop bound
      checked link by link on random large pairs, and the R_M floor;
  G4  reviewer Finding 2: LHS-swap and both-sides-swap inequalities hold on
      every funded pair (random pairs up to 2^40), RHS-swap fails at
      s = k = 2^t - 1;
  G5  necessity witness via the C-orbit;
  G6  Route 2's display on a real >= B prefix (float sanity, margin)."""
import random
from fractions import Fraction
from math import log2

random.seed(7)
fails = []
def chk(name, ok):
    print(f"  [{'ok' if ok else 'FAIL'}] {name}")
    if not ok:
        fails.append(name)

def v2(n):
    c = 0
    while n % 2 == 0:
        n //= 2; c += 1
    return c
def v(x): return v2(x + 1)
def T(x): return (3 * x + 1) // 2 if x % 2 else x // 2
def C(n): return 3 * n + 1 if n % 2 else n // 2

# G1 --------------------------------------------------------------------
print("G1: C-to-T transfer")
ok = True
for _ in range(300):
    x = random.randrange(1, 1 << 50)
    N = random.randrange(0, 400)
    xs = [x]
    for _ in range(N):
        xs.append(T(xs[-1]))
    todd = [y for y in xs[:-1] if y % 2]
    O = len(todd)
    # run C for N + O steps, collect odd-step values
    n, codd, e = x, [], 0
    for _ in range(N + O):
        if n % 2:
            codd.append(n)
        else:
            e += 1
        n = C(n)
    ok = ok and n == xs[-1] and codd == todd and e == N
    # L63(i) identity n_p = n_0 3^k 2^-e P_p equals the IDENTITY
    P = Fraction(1)
    for y in codd:
        P *= Fraction(3 * y + 1, 3 * y)
    ok = ok and Fraction(n) == Fraction(x) * Fraction(3 ** O, 2 ** e) * P
chk("C^(N+O)(x_s) = x_{s+N}; odd C-steps = odd T-points in order; e_p = N; L63(i) = IDENTITY", ok)

# G2 --------------------------------------------------------------------
print("G2: Route 1 display exact on every dip prefix")
def is_dip(O, N, p, q): return 3 ** (N * p + O * q) <= 1 << (N * q)
ok, ndips = True, 0
for x0, H in (((1 << 20) - 1, 600), (3, 60), (7, 200), ((1 << 60) - 1, 800), (27, 120)):
    xs = [x0]
    for _ in range(H):
        xs.append(T(xs[-1]))
    for p, q in ((1, 10), (1, 16), (1, 100)):
        O, p3, p31 = 0, 1, 1
        for N_, x in enumerate(xs[:-1]):
            if x % 2:
                O += 1; p3 *= 3 * x; p31 *= 3 * x + 1
            N = N_ + 1
            if is_dip(O, N, p, q):
                ndips += 1
                # eps L3 N <= log2 x_s + eta~_N  <=>  3^{pN} prod(3x_j)^q <= x_s^q prod(3x_j+1)^q
                ok = ok and 3 ** (p * N) * p3 ** q <= x0 ** q * p31 ** q
chk(f"eps L3 N <= log2 x_s + eta~_N holds exactly on {ndips} dip prefixes", ok)

# G3 --------------------------------------------------------------------
print("G3: clause (d) chain link by link")
def funded(b, a):
    lhs, rhs = b ** 24, a ** 24
    vb, va = v(b), v(a)
    if vb >= va: lhs <<= 15 * (vb - va)
    else: rhs <<= 15 * (va - vb)
    return lhs >= rhs
ok_lock = ok_pinch = ok_rm = ok_drop = ok_dv = True
nf = 0
pairs = [(random.randrange(1, 1 << 60), random.randrange(1, 1 << 60)) for _ in range(20000)]
pairs += [((1 << t) - 1, (1 << t) - 1) for t in range(1, 40)]
pairs += [((1 << t) - 1, (1 << t)) for t in range(1, 40)]
pairs += [(1, 1), (1, 2), (2, 1), (2, 2), (3, 1), (1, 3)]
for a, b in pairs:
    if not funded(b, a):
        continue
    nf += 1
    va, vb = v(a), v(b)
    ok_lock = ok_lock and (1 << vb) <= b + 1
    ok_pinch = ok_pinch and b ** 24 * (b + 1) ** 15 >= a ** 24 * (1 << (15 * va))
    # R_M floor: 39 log2(b+1) >= 24 log2 a + 15 v_a  <=>  (b+1)^39 >= a^24 2^{15 v_a}
    ok_rm = ok_rm and (b + 1) ** 39 >= a ** 24 * (1 << (15 * va))
    # Delta v <= Delta + C_s  <=>  2^{v_b} <= 2 b  (LOCK, since b+1 <= 2b)
    ok_dv = ok_dv and (1 << vb) <= 2 * b
    # drop: 39 Delta >= -15 C_s  <=>  b^39 2^15 >= a^24 2^{15 v_a}
    ok_drop = ok_drop and b ** 39 * (1 << 15) >= a ** 24 * (1 << (15 * va))
chk(f"LOCK at endpoint on {nf} funded pairs", ok_lock)
chk("39-pinch b^24 (b+1)^15 >= a^24 2^(15 v_a)", ok_pinch)
chk("R_M floor (b+1)^39 >= a^24 2^(15 v_a)", ok_rm)
chk("Delta v <= Delta + C_s  (2^v_b <= 2b)", ok_dv)
chk("drop bound b^39 2^15 >= a^24 2^(15 v_a)  (Delta >= -(5/13) C_s)", ok_drop)
# tightness: a = b gives equality in the drop bound iff a = 2^t - 1?  b^39 2^15 = a^24 2^{15 v_a} with a=b: a^15 2^15 = 2^{15 v_a} <=> 2a = 2^{v_a} <=> a = 1
chk("drop bound equality at a = b = 1 only (C_1 = 0)", 1 ** 39 * 2 ** 15 == 1 * (1 << 15) and not (3 ** 39 * 2 ** 15 == 3 ** 24 * (1 << 30)))

# G4 --------------------------------------------------------------------
print("G4: Finding 2 -- which exponent swaps are failing inputs")
ok_lhs = ok_both = True
rhs_fail_at_pow = True
nf = 0
for a, b in pairs:
    if not funded(b, a):
        continue
    nf += 1
    va = v(a)
    ok_lhs = ok_lhs and b ** 15 * (b + 1) ** 24 >= a ** 24 * (1 << (15 * va))
    ok_both = ok_both and b ** 15 * (b + 1) ** 24 >= a ** 15 * (1 << (24 * va))
for t in range(1, 40):
    a = (1 << t) - 1
    rhs_fail_at_pow = rhs_fail_at_pow and not (a ** 24 * (a + 1) ** 15 >= a ** 15 * (1 << (24 * v(a))))
chk(f"LHS-swap inequality holds on all {nf} funded pairs (not a failing input)", ok_lhs)
chk("both-sides-swap inequality holds on all funded pairs (not a failing input)", ok_both)
chk("RHS-swap fails at s = k = 2^t - 1, t = 1..39", rhs_fail_at_pow)

# G5 --------------------------------------------------------------------
print("G5: necessity witness through the C-orbit")
n, x0 = (1 << 20) - 1, (1 << 20) - 1
tsteps, O, minodd = 0, 0, None
while tsteps < 250:
    if n % 2:
        O += 1
        minodd = n if minodd is None else min(minodd, n)
        n = C(C(n))
    else:
        n = C(n)
    tsteps += 1
chk("2^20-1: O = 128 odd steps in 250 T-steps, min odd point 1, eps=1/10 dip certificate", O == 128 and minodd == 1 and is_dip(O, 250, 1, 10))

# G6 --------------------------------------------------------------------
print("G6: Route 2 display on the orbit of 27, >= 3 prefix, eps = 1/10, B = 3")
L3 = log2(3)
eps, B = Fraction(1, 10), 3
dstar = 1 / log2((3 * B + 1) / B)
assert 1 / L3 - dstar < float(eps)          # eps > eps_B
xs = [27]
while True:
    y = T(xs[-1])
    if y % 2 and y < B:
        break
    xs.append(y)
    if len(xs) > 5000:
        break
bound = log2(27) / (1 - (1 / L3 - float(eps)) * log2((3 * B + 1) / B))
O, worst = 0, 0
for N_, x in enumerate(xs[:-1]):
    if x % 2:
        O += 1
    N = N_ + 1
    if is_dip(O, N, 1, 10):
        worst = max(worst, N)
print(f"    prefix length {len(xs) - 1}, longest eps=1/10 dip N = {worst}, Route 2 bound = {bound:.2f}")
chk("every dip in the >= 3 prefix obeys Route 2's bound", worst <= bound)

print()
print("GRADER CHECKS FAILED:" if fails else "no grader check failed", fails)
raise SystemExit(1 if fails else 0)
