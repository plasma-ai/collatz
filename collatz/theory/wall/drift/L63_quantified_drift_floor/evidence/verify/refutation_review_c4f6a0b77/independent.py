#!/usr/bin/env python3
"""Reviewer's independent checks for L63 (fresh-context review).

Routes deliberately differ from the author's harness:
  * identity (i) via the classical ADDITIVE affine form
    n_p 2^{e_p} = 3^{k_p} n_0 + sum_r 3^{k_p-1-r} 2^{e(j_r)}  (integers only),
    then P_p is read off as that integer over 3^{k_p} n_0 and compared to the
    multiplicative product -- integer sums vs Fraction products;
  * exhaustive sweeps over ALL starts n_0 <= N (not four chosen rides), at
    every cut up to the first repeated odd value, for (ii), (iii), (iv);
  * the headline cap log C(k) <= 1/2 + (1/6) log k audited in its own units
    (exact C(k)^6 <= LB(e^3) k, and float margin to k = 10^6);
  * the S-chain margin and the classical H_m <= 1 + log m checked in their own
    units, including m = 1, 2;
  * (100)^m realizers as a residue class mod 2^{2m+1}, with exact departure;
  * 3n-1 mirror over all n_0 <= N with the equality set enumerated.
Exit 0 iff all reviewer checks pass.
"""

import math
import pathlib
import sys
from fractions import Fraction

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[8]))  # repository root
from tools import collatz_c, c_step  # noqa: E402

LN6 = math.log(6)
ALPHA = math.log(2) / LN6
fails = []


def check(name, ok, detail=""):
    print(f"  [{'ok' if ok else 'FAIL'}] {name}" + (f" -- {detail}" if detail else ""))
    if not ok:
        fails.append(name)
    return ok


def packing_cap(k):
    out = Fraction(1)
    for i in range(1, k + 1):
        out *= 1 + Fraction(1, 3 * (2 * i - 1))
    return out


# ---------------------------------------------------------------- (i) additive
def additive_identity(n0, steps, b=1):
    """Return True iff at every cut p <= steps the additive integer form
    equals n_p 2^{e_p} AND the product P_p equals that integer / (3^k n_0)."""
    n, k, e = n0, 0, 0
    odd_terms = []  # list of (index r, e at that odd step)
    P = Fraction(1)
    for p in range(steps + 1):
        # additive form: 3^k n0 + sum_{r} b * 3^{k-1-r} 2^{e_r}
        add = 3 ** k * n0 + sum(b * 3 ** (k - 1 - r) * 2 ** er for r, er in odd_terms)
        if add != n * 2 ** e:
            return False, ("additive", p)
        if P != Fraction(add, 3 ** k * n0):
            return False, ("product", p)
        if n % 2 == 0:
            n, e = c_step(n, b=b), e + 1
        else:
            odd_terms.append((k, e))
            P *= 1 + Fraction(b, 3 * n)
            n, k = c_step(n, b=b), k + 1
    return True, None


ok = True
for n0 in range(1, 3001):
    r, why = additive_identity(n0, 150)
    if not r:
        ok = False
        print("   additive/product mismatch at", n0, why)
        break
check("(i) additive integer form == n_p 2^e and == 3^k n_0 P_p, all n_0 <= 3000, 150 steps", ok)
r, why = additive_identity(63728127, 400)
check("(i) additive form on the 63728127 ride, 400 cuts", r, str(why))

# ------------------------------------------- (ii)/(iii)/(iv) exhaustive sweep
N_EXACT = 20000
N_FLOAT = 200000
STEPS = 400


def sweep(n0, steps, exact):
    """Walk the charter orbit of n0 to the first repeated odd value (the
    window hypothesis of (ii)); return worst-case margins."""
    n, k, e = n0, 0, 0
    P = Fraction(1) if exact else 1.0
    seen = set()
    worst_ratio = Fraction(0) if exact else 0.0  # max P/C(k) (must be <= 1)
    min_head = float("inf")  # min of 1/2 + (1/6) ln k - ln P (must be >= 0)
    min_edge = float("inf")  # min of k - (alpha p - (ln n0 + 1/2 + ln k /6)/ln6)
    min_floor0 = float("inf")  # k = 0: D_p + ln n0/ln6 >= 0
    equalities = []
    for p in range(steps + 1):
        if k >= 1:
            if exact:
                ratio = P / CAPS[k]
                if ratio > worst_ratio:
                    worst_ratio = ratio
                if ratio == 1:
                    equalities.append((p, k))
                lnP = math.log(P.numerator) - math.log(P.denominator)
            else:
                lnP = math.log(P)
            min_head = min(min_head, 0.5 + math.log(k) / 6 - lnP)
            edge = k - (ALPHA * p - (math.log(n0) + 0.5 + math.log(k) / 6) / LN6)
            min_edge = min(min_edge, edge)
        else:
            D = k - ALPHA * p
            min_floor0 = min(min_floor0, D + math.log(n0) / LN6)
        if n % 2 == 0:
            n, e = n // 2, e + 1
        else:
            if n in seen:
                break
            seen.add(n)
            if exact:
                P *= 1 + Fraction(1, 3 * n)
            else:
                P *= 1 + 1 / (3 * n)
            n, k = 3 * n + 1, k + 1
    return worst_ratio, min_head, min_edge, min_floor0, equalities


CAPS = [Fraction(1)]
for i in range(1, STEPS + 2):
    CAPS.append(CAPS[-1] * (1 + Fraction(1, 3 * (2 * i - 1))))

worst = Fraction(0)
head = edge = floor0 = float("inf")
eqs = []
for n0 in range(1, N_EXACT + 1):
    wr, mh, me, mf, eq = sweep(n0, STEPS, True)
    worst = max(worst, wr)
    head, edge, floor0 = min(head, mh), min(edge, me), min(floor0, mf)
    for p, k in eq:
        eqs.append((n0, p, k))
check(f"(ii) exact P_p <= C(k_p) at every distinct-window cut, all n_0 <= {N_EXACT}", worst <= 1, f"max P/C = {worst}")
check("(ii) headline ln P_p <= 1/2 + (1/6) ln k_p on the same sweep", head >= 0, f"min margin = {head:.4f}")
check("(iii) density-edge display k_p >= alpha p - (...)/ln 6 on the same sweep", edge >= 0, f"min slack = {edge:.4f}")
check("(iv) k_p = 0 floor D_p >= -ln n_0/ln 6 on the same sweep", floor0 >= -1e-12, f"min slack = {floor0:.4f}")
print("   equality P_p = C(k_p) instances (n0, p, k):", sorted(set(eqs))[:20], "... count", len(set(eqs)))
check("(ii) equality set: only k in {1, 3} appear for n_0 <= N_EXACT (odd values {1} or {1,3,5})",
      set(k for _, _, k in eqs) == {1, 3}, f"ks = {sorted(set(k for _, _, k in eqs))}")

head_f = edge_f = float("inf")
for n0 in range(N_EXACT + 1, N_FLOAT + 1):
    _, mh, me, _, _ = sweep(n0, STEPS, False)
    head_f, edge_f = min(head_f, mh), min(edge_f, me)
check(f"(ii)/(iii) float margins stay positive for {N_EXACT} < n_0 <= {N_FLOAT}", head_f > 0 and edge_f > 0,
      f"min head margin {head_f:.4f}, min edge slack {edge_f:.4f}")

# --------------------------------------------- headline cap in its own units
e_lb = sum(Fraction(1, math.factorial(i)) for i in range(20))
e_ub = e_lb + Fraction(2, math.factorial(20))  # tail < 2/20!
K_EXACT = 1500
C = Fraction(1)
ok = True
for k in range(1, K_EXACT + 1):
    C *= 1 + Fraction(1, 3 * (2 * k - 1))
    if C ** 6 > e_lb ** 3 * k:
        ok = False
        print("   exact headline fails at k =", k)
        break
check(f"(ii) exact C(k)^6 <= LB(e^3) k for 1 <= k <= {K_EXACT}", ok)

# float margins to 10^6: f(k) = 1/2 + ln k/6 - ln C(k), g(k) = 1/2 + ln k/6 - S_k/3
lnC = 0.0
S = 0.0
minf, ming, argf = float("inf"), float("inf"), None
for k in range(1, 10 ** 6 + 1):
    lnC += math.log1p(1 / (3 * (2 * k - 1)))
    S += 1 / (2 * k - 1)
    f = 0.5 + math.log(k) / 6 - lnC
    g = 0.5 + math.log(k) / 6 - S / 3
    if f < minf:
        minf, argf = f, k
    ming = min(ming, g)
check("(ii) ln C(k) <= 1/2 + ln k/6 for k <= 10^6 (float)", minf > 0, f"min margin {minf:.5f} at k={argf}")
check("(ii) S-chain (1/3) S_k <= 1/2 + ln k/6 for k <= 10^6 (float), min = 1/6 at k=1", ming > 0.1666, f"min {ming:.5f}")
print(f"   asymptotic constant ln C(k) - ln k/6 at k=10^6: {lnC - math.log(10**6)/6:.5f} (bound 0.5)")

# classical H_m <= 1 + ln m in its own units, incl. m = 1, 2
H = 0.0
ok = True
worst_m = float("inf")
for m in range(1, 10 ** 6 + 1):
    H += 1 / m
    worst_m = min(worst_m, 1 + math.log(m) - H)
    if H > 1 + math.log(m) + 1e-12:
        ok = False
        break
check("classical H_m <= 1 + ln m for m <= 10^6 (float; equality at m=1)", ok and abs(worst_m) < 1e-12, f"min slack {worst_m:.2e}")
check("H_1 = 1 <= 1 + ln 1 and H_2 = 3/2 <= 1 + ln 2", Fraction(1) <= 1 and 1.5 <= 1 + math.log(2))
# small-k headline by hand: k = 1, 2, 3 exact rationals against e^{1/2} k^{1/6}
for k, Ck in ((1, Fraction(4, 3)), (2, Fraction(40, 27)), (3, Fraction(128, 81))):
    check(f"(ii) k={k}: C({k}) = {Ck} and C^6 <= LB(e^3) k exactly",
          packing_cap(k) == Ck and Ck ** 6 <= e_lb ** 3 * k)

# ------------------------------------------------ (iv) certificates, realizers
check("(iv) 1 - 3 alpha < 0 iff 8 > 6", (1 - 3 * ALPHA < 0) and (2 ** 3 > 6))


def rides_100(n, m):
    """True iff the itinerary of n starts with (100)^m under C."""
    for _ in range(m):
        if n % 2 == 0:
            return False
        n = collatz_c(n)
        if n % 4 != 0:
            return False
        n //= 4
    return True


ok = True
for m in range(1, 41):
    n = 2 ** (2 * m + 1) + 1
    if not (rides_100(n, m) and not rides_100(n, m + 1)):
        ok = False
        print("   realizer fails at m =", m)
check("(iv) 2^{2m+1} + 1 rides (100)^m EXACTLY (m rounds, not m+1) for m = 1..40", ok)
check("(iv) n_0 = 2^25 + 1 rides (100)^12 exactly", rides_100(2 ** 25 + 1, 12) and not rides_100(2 ** 25 + 1, 13))
# residue-class characterization: n rides (100)^m iff n = 1 mod 2^{2m+1}, sampled
ok = True
for m in range(1, 7):
    mod = 2 ** (2 * m + 1)
    for n in range(1, 4 * mod, 2):
        if rides_100(n, m) != (n % mod == 1):
            ok = False
check("(iv) n rides (100)^m iff n = 1 (mod 2^{2m+1}), m <= 6 sampled", ok)
# D_{3m} on the word and the trivial realizer's offset
n, P = 1, Fraction(1)
ok = True
for m in range(1, 30):
    for _ in range(3):
        if n % 2:
            P *= 1 + Fraction(1, 3 * n)
        n = collatz_c(n)
    D = m - ALPHA * 3 * m
    ok &= n == 1 and P == Fraction(4, 3) ** m and abs(D - m * (1 - 3 * ALPHA)) < 1e-12 and D < 0
check("(iv) orbit of 1: P_{3m} = (4/3)^m, D_{3m} = m(1 - 3 alpha) < 0, m <= 29", ok)
# the linear-decay exclusion is (i)+(ii)+(k<=p): floor above -c p eventually
c = (3 * ALPHA - 1) / 3
p_cross = next(p for p in range(1, 10 ** 6) if -(math.log(2 ** 25 + 1) + 0.5 + math.log(p) / 6) / LN6 > -c * p)
check("(iv) for n_0 = 2^25 + 1 the log floor exceeds the (100)^inf line from some p on", p_cross < 10 ** 6, f"first p = {p_cross}")
# window-realizer distinctness and the cap on its window
n, k, e, P, odds = 2 ** 25 + 1, 0, 0, Fraction(1), []
for p in range(36):
    if n % 2:
        odds.append(n)
        P *= 1 + Fraction(1, 3 * n)
        k += 1
    else:
        e += 1
    n = collatz_c(n)
check("(iv) 2^25+1 window p=36: k=12, e=24, odds distinct, P <= C(12), n_36 = 3^12*2+1",
      (k, e) == (12, 24) and len(set(odds)) == 12 and P <= packing_cap(12) and n == 3 ** 12 * 2 + 1)

# ----------------------------------------------------------- (v) 3n-1 mirror
N_MIRROR = 10000
ok_le1 = ok_iff = ok_floor = ok_strict = True
equal_set = []
for n0 in range(1, N_MIRROR + 1):
    n, k, e, P = n0, 0, 0, Fraction(1)
    for p in range(301):
        M = Fraction(3 ** k, 2 ** e)
        ok_le1 &= P <= 1
        ok_iff &= (P < 1) == (k >= 1)
        ok_floor &= n == n0 * M * P and M >= Fraction(1, n0)
        if k >= 1:
            ok_strict &= M > Fraction(1, n0) and Fraction(1, n0 * P) > Fraction(1, n0)
        elif M == Fraction(1, n0):
            equal_set.append((n0, p))
        if n % 2:
            P *= 1 - Fraction(1, 3 * n)
            k += 1
        else:
            e += 1
        n = c_step(n, b=-1)
check(f"(v) P^- <= 1 at every cut, all 3n-1 orbits n_0 <= {N_MIRROR}, 300 steps", ok_le1)
check("(v) P^- < 1 iff k_p >= 1", ok_iff)
check("(v) mirror identity and M_p >= 1/n_0 at every cut", ok_floor)
check("(v) M_p > 1/n_0 and 1/(n_0 P^-) > 1/n_0 whenever k_p >= 1", ok_strict)
check("(v) equality M_p = 1/n_0 exactly at (2^a, a), a <= 13", set(equal_set) == {(2 ** a, a) for a in range(14)},
      f"{sorted(equal_set)[:6]}...")
check("(v) orbit of 8 under 3n-1: 8->4->2->1, M_3 = 1/8", [c_step(8, b=-1), c_step(4, b=-1), c_step(2, b=-1)] == [4, 2, 1])

# 3n+1 comparison sentence: the orbit of 1 dips below the (ii) budget floor (no distinctness there)
M6 = Fraction(9, 16)
check("(v)-gloss witness: orbit of 1 at p=6 has M_6 = 9/16 < 1/(n_0 C(2)) = 27/40 (cap needs distinctness)",
      M6 < 1 / packing_cap(2))

# identity M_p = 6^{D_p}: 6^{k - alpha p} = 3^k 2^k 2^{-p}
ok = True
for k in range(0, 50):
    for e in range(0, 50):
        p = k + e
        ok &= abs(6 ** (k - ALPHA * p) - 3 ** k / 2 ** e) <= 1e-9 * 3 ** k / 2 ** e
check("M_p = 6^{D_p} identity (float, k,e < 50)", ok)

print()
print("REVIEWER CHECKS:", "ALL PASS" if not fails else f"FAILURES: {fails}")
sys.exit(0 if not fails else 1)
