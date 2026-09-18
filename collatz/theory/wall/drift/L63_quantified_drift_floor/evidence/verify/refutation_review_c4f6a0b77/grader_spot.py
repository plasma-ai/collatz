"""Grader spot checks for L63 (independent of both author and reviewer code)."""
import math
from fractions import Fraction as F

def C(k):
    out = F(1)
    for i in range(1, k + 1):
        out *= 1 + F(1, 3 * (2 * i - 1))
    return out

# LB(e^3): exact rational lower bound (partial sum, 20 terms)
e_lb = sum(F(1, math.factorial(i)) for i in range(20))
LB_E3 = e_lb ** 3
# strict upper bound of e for checking the plant direction: partial sum + tail bound 2/21!
e_ub = e_lb + F(2, math.factorial(20))

# 1. Headline constant in own units: C(k)^6 <= e^3 k for k <= 3000 exactly.
bad = [k for k in range(1, 3001) if C(k) ** 6 > LB_E3 * k]
print("C(k)^6 <= LB(e^3) k for 1<=k<=3000:", "OK" if not bad else bad[:5])
# minimum margin 1/2 + (1/6)log k - log C(k) over k<=3000
mins = min((0.5 + math.log(k) / 6 - (math.log(C(k).numerator) - math.log(C(k).denominator)), k) for k in range(1, 3001))
print("min headline margin (k<=3000):", mins)
# plant 1/4 would fail at k=1: (4/3)^6 vs e^{3/2} (upper bound e_ub^1.5 < 4.49)
print("(4/3)^6 =", float(F(4, 3) ** 6), "> e^1.5 ~", float(e_ub) ** 1.5, "->", F(4, 3) ** 6 > F(449, 100))

# 2. Orbit of 3: cap attained at k=3 with P=128/81; at k=4 repeated value, P > C(4).
def ride(n0, steps, b=1):
    n, k, e, P, odds = n0, 0, 0, F(1), []
    out = [(0, 0, F(1), n0, ())]
    for _ in range(steps):
        if n % 2:
            odds.append(n); P *= 1 + F(b, 3 * n); n, k = 3 * n + b, k + 1
        else:
            n, e = n // 2, e + 1
        out.append((k, e, P, n, tuple(odds)))
    return out
r3 = ride(3, 12)
for k, e, P, n, odds in r3:
    if k in (3, 4) and (k, e) not in {(c[0], c[1]) for c in r3[:r3.index((k, e, P, n, odds))]}:
        pass
by_k = {}
for c in r3:
    by_k.setdefault(c[0], c)
print("orbit 3, first cut with k=3:", by_k[3][2], "== 128/81:", by_k[3][2] == F(128, 81), "== C(3):", C(3) == F(128, 81), "odds", by_k[3][4])
print("orbit 3, first cut with k=4: P =", by_k[4][2], "C(4) =", C(4), "P > C(4):", by_k[4][2] > C(4), "odds", by_k[4][4])

# 3. Identity (i) and cap (ii) exhaustive to n0 <= 6000, cuts until first repeated odd value (my own walk).
worst = F(0); ident_ok = True; eq = set()
for n0 in range(1, 6001):
    n, k, e, P, seen = n0, 0, 0, F(1), set()
    for p in range(300):
        if F(n) != n0 * F(3 ** k, 2 ** e) * P:
            ident_ok = False
        if k >= 1:
            ratio = P / C(k)
            worst = max(worst, ratio)
            if ratio == 1:
                eq.add(k)
        if n % 2:
            if n in seen:
                break
            seen.add(n); P *= 1 + F(1, 3 * n); n, k = 3 * n + 1, k + 1
        else:
            n, e = n // 2, e + 1
print("identity (i) at every cut, n0<=6000:", ident_ok, "| max P/C(k) on distinct windows:", worst, "| equality k set:", sorted(eq))

# 4. (v)-gloss witness: orbit of 1 at p = 6 -> M_6 = 9/16 < 27/40 = 1/(1*C(2)).
r1 = ride(1, 6)
k6, e6, P6, n6, o6 = r1[6]
M6 = F(3 ** k6, 2 ** e6)
print("orbit of 1 at p=6: k,e =", (k6, e6), "M_6 =", M6, "1/C(2) =", 1 / C(2), "M_6 < 1/C(2):", M6 < 1 / C(2), "identity:", n6 == 1 * M6 * P6)

# 5. H_m <= 1 + log m (m<=200000) and S-chain margin 1/2 + (1/6) log k - S_k/3 >= 1/6
H = 0.0; okH = True
for m in range(1, 200001):
    H += 1 / m
    if H > 1 + math.log(m) + 1e-12:
        okH = False; break
print("H_m <= 1 + log m for m<=200000:", okH)
S = 0.0; minm = 9
for k in range(1, 200001):
    S += 1 / (2 * k - 1)
    minm = min(minm, 0.5 + math.log(k) / 6 - S / 3)
print("min S-chain margin over k<=200000:", minm, ">= 1/6 - eps:", minm >= 1 / 6 - 1e-9)

# 6. (iii) exact certificate on rides 27, 703, 871 at every cut with k>=1, and its slack in the display.
for n0, steps in ((27, 111), (703, 170), (871, 178)):
    data = ride(n0, steps)
    cert = all(3 ** (6 * k) * n0 ** 6 * k * LB_E3 >= 2 ** (6 * e) for k, e, P, n, o in data if k >= 1)
    distinct = len(set(data[-1][4])) == len(data[-1][4])
    print(f"(iii) certificate n0={n0}: {cert}; window distinct: {distinct}")

# 7. Mirror (v): orbit of 8 under 3n-1, and P^- <= 1 strictness on n0<=3000.
r8 = ride(8, 3, b=-1)
print("3n-1 orbit of 8:", [c[3] for c in r8], "M_3 =", F(3 ** r8[3][0], 2 ** r8[3][1]))
okm = True
for n0 in range(1, 3001):
    for k, e, P, n, o in ride(n0, 200, b=-1):
        M = F(3 ** k, 2 ** e)
        okm &= P <= 1 and ((P < 1) == (k >= 1)) and n == n0 * M * P and M >= F(1, n0) and (k == 0 or M > F(1, n0))
print("(v) mirror facts on all 3n-1 orbits n0<=3000, 200 cuts:", okm)

# 8. (100)^12 realizer 2^25+1 and departure; 1 - 3 alpha < 0 iff 8 > 6.
n = 2 ** 25 + 1; ok = True
for _ in range(12):
    if n % 2 == 0: ok = False; break
    n = 3 * n + 1
    if n % 4: ok = False; break
    n //= 4
print("2^25+1 rides (100)^12:", ok, "| n_36 =", n, "== 2*3^12+1:", n == 2 * 3 ** 12 + 1, "| next symbols odd?", n % 2 == 1, "then (3n+1)%4 =", (3 * n + 1) % 4)
alpha = math.log(2) / math.log(6)
print("1 - 3 alpha =", 1 - 3 * alpha, "< 0 iff 8 > 6:", (1 - 3 * alpha < 0) == (8 > 6))
