"""Grader's own spot-check of L134's two load-bearing steps.

Written from the frozen statement and proof only, not from the author's
main.py or the reviewer's indep.py. Exact arithmetic except the final
log-shape scan, which uses math.log with the slack printed.
"""
import math
import random
from fractions import Fraction

random.seed(7)
fails = []
def chk(name, ok, detail=""):
    print(("  ok   " if ok else "  FAIL ") + name + (("  " + detail) if detail else ""))
    if not ok:
        fails.append(name)

def C_orbit(n0, steps, mult=3):
    v = [n0]
    for _ in range(steps):
        n = v[-1]
        v.append(n // 2 if n % 2 == 0 else mult * n + 1)
    return v

def v2(x):
    x = abs(x); d = 0
    while x % 2 == 0:
        x //= 2; d += 1
    return d

def span(vals, t1, t2, mult=3):
    odds = [vals[j] for j in range(t1, t2) if vals[j] % 2 == 1]
    a = len(odds); e = (t2 - t1) - a
    P = Fraction(1)
    for m in odds:
        P *= 1 + Fraction(1, mult * m)
    return a, e, P, odds

# ---- Step A: (i) telescoping, then (ii) the ledger chain -------------------
# (i) per step: odd n -> 3n+1 = 3n(1 + 1/(3n)); even n -> n/2. Product over
# the span gives n_{t2} = n_{t1} 3^a 2^{-e} P. Check exactly on random spans
# of random orbits; then (ii): 2^{d2} | (q n_{t2} - r) != 0 so 2^{d2} <= |.|
# <= q n_{t2} + |r|; times 2^e and (i).
ok_i = ok_ii = True
count_ii = 0
for _ in range(300):
    n0 = random.randint(1, 10**7)
    vals = C_orbit(n0, 400)
    for _ in range(25):
        t1 = random.randint(0, 398); t2 = random.randint(t1 + 1, 400)
        a, e, P, _ = span(vals, t1, t2)
        ok_i = ok_i and (2**e * vals[t2] == 3**a * P * vals[t1])
        for _ in range(3):
            q = random.choice([1, 3, 5, 7, 9, 11, 101, 12345])
            r = random.choice([0, 1, -1, 3, -3, random.randint(-10**12, 10**12),
                               -q * vals[t2] + random.choice([1, -1, 2, -4])])
            if q * vals[t2] == r:
                continue
            d2 = v2(q * vals[t2] - r)
            ok_ii = ok_ii and (2**(d2 + e) <= q * 3**a * P * vals[t1] + 2**e * abs(r))
            count_ii += 1
chk("(i) span transport identity exact on 7500 random spans", ok_i)
chk(f"(ii) ledger on {count_ii} random span x germ instances (r=0, r<0, |r| large, r near -q n)", ok_ii)
# the two elementary facts behind (ii), directly
ok_el = all(2**v2(x) <= abs(x) and abs(x) % 2**v2(x) == 0 for x in range(-5000, 5001) if x)
ok_tri = all(abs(q*n - r) <= q*n + abs(r) for q in range(1, 40, 2) for n in range(1, 60) for r in range(-80, 81))
chk("(ii) elementary: 2^{v2(x)} | x and 2^{v2(x)} <= |x| for nonzero x", ok_el)
chk("(ii) elementary: |qn - r| <= qn + |r| for r of either sign", ok_tri)

# ---- Step B: (iii) majorization and log chain --------------------------------
def capC(k):
    out = Fraction(1)
    for i in range(1, k + 1):
        out *= 1 + Fraction(1, 3 * (2*i - 1))
    return out

# majorization: sorted distinct odd positives m_i >= 2i-1; f decreasing
ok_maj = True
for _ in range(2000):
    k = random.randint(1, 40)
    S = sorted(random.sample(range(1, 2001, 2), k))
    ok_maj = ok_maj and all(S[i] >= 2*(i+1) - 1 for i in range(k))
    P = Fraction(1)
    for m in S:
        P *= 1 + Fraction(1, 3*m)
    ok_maj = ok_maj and P <= capC(k) and P <= (1 + Fraction(1, 3*min(S)))**k
chk("(iii) m_i >= 2i-1 for sorted distinct odd sets and both caps hold (2000 random sets)", ok_maj)
# floor cap needs no distinctness: random odd multisets
ok_floor = True
for _ in range(1000):
    k = random.randint(1, 30)
    S = [random.choice(range(1, 201, 2)) for _ in range(k)]
    P = Fraction(1)
    for m in S:
        P *= 1 + Fraction(1, 3*m)
    ok_floor = ok_floor and P <= (1 + Fraction(1, 3*min(S)))**k
    if min(S) >= 3:
        ok_floor = ok_floor and P <= Fraction(10, 9)**k
chk("(iii)/(iv)(c) floor cap and (10/9)^a cap hold on odd multisets with repeats", ok_floor)

# log chain, exact where possible: S_a = sum_{i<=a} 1/(2i-1) <= 1 + H_{a-1}/2
ok_S = True
Sa = Fraction(0); H = Fraction(0)
for a in range(1, 501):
    Sa += Fraction(1, 2*a - 1)
    if a >= 2:
        H += Fraction(1, a - 1)  # H_{a-1}
        ok_S = ok_S and Sa <= 1 + H/2
chk("(iii) odd-harmonic reduction S_a <= 1 + H_{a-1}/2 exact for a <= 500", ok_S)
# H_m <= 1 + ln m
ok_H = True; H = 0.0
for m in range(1, 100001):
    H += 1.0/m
    ok_H = ok_H and H <= 1 + math.log(m) + 1e-12
chk("(iii) H_m <= 1 + ln m for m <= 100000", ok_H)
# final display, natural log, and the log2 reading as a side check
lnC = 0.0; lgC = 0.0; minslack_ln = 9; minslack_lg = 9
for k in range(1, 300001):
    x = 1.0/(3*(2*k - 1))
    lnC += math.log1p(x)
    s_ln = 0.5 + math.log(k)/6 - lnC
    s_lg = 0.5 + math.log2(k)/6 - lnC/math.log(2)
    minslack_ln = min(minslack_ln, s_ln); minslack_lg = min(minslack_lg, s_lg)
chk(f"(iii) ln C(k) <= 1/2 + (1/6) ln k for k <= 300000 (min slack {minslack_ln:.4f})", minslack_ln > 0)
print(f"      side: log2 reading min slack {minslack_lg:.4f} over the same range")
# sharper analytic remark: ln C(k) < S_k/3 and S_k/3 - (ln k)/6 is maximal at k=1 (=1/3)
Sa = 0.0; mx = 0
for k in range(1, 300001):
    Sa += 1.0/(2*k - 1)
    mx = max(mx, Sa/3 - math.log(k)/6)
chk(f"(iii) S_k/3 - (ln k)/6 <= 1/3 for k <= 300000 (max {mx:.6f}); so ln C(k) < 1/3 + (1/6) ln k", mx <= 1/3 + 1e-12)
chk("(iii) k = 1: ln(4/3) <= 1/2", math.log(4/3) <= 0.5)

# ---- Step C: witnesses named by the reviewer -----------------------------------
v27 = C_orbit(27, 250)
seen = {}; first_rep = None
for j, x in enumerate(v27):
    if x in seen:
        first_rep = (j, seen[x], x); break
    seen[x] = j
chk("27-orbit: first repeated value at index 112 = n_109 = 4", first_rep == (112, 109, 4), str(first_rep))
a, e, P, odds = span(v27, 109, 113)
chk("finding 1 witness: span [109,113) of 27 is 4,2,1,4 with odd values [1], cap holds with equality",
    v27[109:113] == [4, 2, 1, 4] and odds == [1] and P == capC(1) == Fraction(4, 3))
a, e, P, odds = span(v27, 100, 250)
chk("negative control [100,250) of 27: repeated odd values and P_S > C(a_S)", len(set(odds)) < len(odds) and P > capC(a))
v3 = C_orbit(3, 8)
a, e, P, odds = span(v3, 0, 8)
chk("equality case: ride of 3, span [0,8), odd values {3,5,1}, P_S = C(3) = 128/81", sorted(odds) == [1, 3, 5] and P == capC(3) == Fraction(128, 81))
v1 = C_orbit(1, 3)
a, e, P, _ = span(v1, 0, 3)
chk("(iv)(b) base balance: 3^a P / 2^e = 1 on [0,3) of the orbit of 1", (a, e, P) == (1, 2, Fraction(4, 3)) and 3**a * P / 2**e == 1)
chk("(iv) certificates: 3^8 < 2^13, 6^4 > 2*5^4, 5^16 > 2^35, 3*(10/9)/4 = 5/6",
    3**8 == 6561 < 8192 == 2**13 and 6**4 == 1296 > 1250 == 2*5**4 and 5**16 == 152587890625 > 34359738368 == 2**35 and Fraction(3)*Fraction(10, 9)/4 == Fraction(5, 6))
# rate arithmetic as inequalities of reals, recomputed
chk("(iv) rates: (2-log2 3)/3 > 1/8; log2(6/5)/3 > 1/12; (log2 5 - 2)/3 > 1/16",
    (2 - math.log2(3))/3 > 1/8 and math.log2(6/5)/3 > 1/12 and (math.log2(5) - 2)/3 > 1/16)
# (iv)(d) mirror identity
ok5 = True
for _ in range(200):
    v = C_orbit(random.randint(1, 10**5), 120, mult=5)
    for _ in range(10):
        t1 = random.randint(0, 118); t2 = random.randint(t1+1, 120)
        a, e, P, _ = span(v, t1, t2, mult=5)
        ok5 = ok5 and 2**e * v[t2] == 5**a * P * v[t1] and (P > 1) == (a >= 1)
chk("(iv)(d) 5x+1 mirror identity on 2000 random spans; P5_S > 1 iff a_S >= 1", ok5)

print("GRADER CHECK:", "ALL PASS" if not fails else f"FAILURES {fails}")
