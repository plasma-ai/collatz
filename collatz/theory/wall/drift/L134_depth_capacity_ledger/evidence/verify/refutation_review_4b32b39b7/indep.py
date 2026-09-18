#!/usr/bin/env python3
"""Reviewer's independent legs for L134 (fresh-context review).

Route differs from the author's evidence: (i) is checked in the
integer-cleared form 2^{e} n_{t2} * prod(3 m) == 3^{a} n_{t1} * prod(3 m + 1)
with no Fraction object, on random starts and random spans; (ii) is
checked on random germs including r = 0, negative r, |r| >> q n, and
large q; (iii) is checked on spans drawn from orbits with the first
repeat index computed directly, with the majorization m_i >= 2i - 1
checked as a sorted list, the harmonic chain checked as exact
Fractions, and a search for a distinct-odd span violating the cap;
(iv) recomputes every certificate from the rates, not from the
statement's printed integers; (d) uses random 5x+1 starts.
Exit 0 iff all legs pass.
"""

import math
import random
import sys
from fractions import Fraction

random.seed(20260918)
FAILS = []


def leg(name, ok, detail=""):
    print(f"  [{'ok' if ok else 'FAIL'}] {name}" + (f" -- {detail}" if detail and not ok else ""))
    if not ok:
        FAILS.append(name)


def orbit(n0, steps, mult=3):
    vals = [n0]
    for _ in range(steps):
        n = vals[-1]
        vals.append(n // 2 if n % 2 == 0 else mult * n + 1)
    return vals


def v2(x):
    x = abs(x)
    d = 0
    while x % 2 == 0:
        x //= 2
        d += 1
    return d


def first_repeat_index(vals):
    seen = {}
    for j, v in enumerate(vals):
        if v in seen:
            return j, seen[v]
        seen[v] = j
    return None, None


# ---------------------------------------------------------------- (i)
def check_identity_integer(vals, t1, t2, mult=3):
    odds = [vals[j] for j in range(t1, t2) if vals[j] % 2 == 1]
    a = len(odds)
    e = (t2 - t1) - a
    lhs = 2 ** e * vals[t2]
    rhs = mult ** a * vals[t1]
    for m in odds:
        lhs *= mult * m
        rhs *= mult * m + 1
    return lhs == rhs


ok = True
count = 0
for _ in range(400):
    n0 = random.randint(1, 10 ** 6)
    steps = random.randint(1, 300)
    vals = orbit(n0, steps)
    for _ in range(20):
        t1 = random.randint(0, steps - 1)
        t2 = random.randint(t1 + 1, steps)
        ok = ok and check_identity_integer(vals, t1, t2)
        count += 1
leg(f"(i) integer-cleared span identity on {count} random spans of 400 random orbits", ok)

# ---------------------------------------------------------------- (ii)
def span_quantities(vals, t1, t2, mult=3):
    odds = [vals[j] for j in range(t1, t2) if vals[j] % 2 == 1]
    a = len(odds)
    e = (t2 - t1) - a
    P = Fraction(1)
    for m in odds:
        P *= 1 + Fraction(1, mult * m)
    return a, e, P, odds


ok = True
count = 0
skipped = 0
for _ in range(300):
    n0 = random.randint(1, 10 ** 5)
    steps = random.randint(1, 200)
    vals = orbit(n0, steps)
    for _ in range(10):
        t1 = random.randint(0, steps - 1)
        t2 = random.randint(t1 + 1, steps)
        a, e, P, _ = span_quantities(vals, t1, t2)
        q = 2 * random.randint(0, 5000) + 1
        r = random.choice([0, 1, -1, random.randint(-10 ** 9, 10 ** 9),
                           q * vals[t2],            # the excluded case
                           q * vals[t2] - 2 ** random.randint(0, 40),
                           -(q * vals[t2])])
        if q * vals[t2] == r:
            skipped += 1
            continue
        d2 = v2(q * vals[t2] - r)
        ok = ok and (2 ** (d2 + e) <= q * 3 ** a * P * vals[t1] + 2 ** e * abs(r))
        count += 1
leg(f"(ii) ledger on {count} random span x germ instances (r = 0, r < 0, |r| large, q large; {skipped} excluded q n = r cases skipped)", ok)

# elementary facts under (ii): 2^{v2(x)} <= |x| for x != 0, |qn - r| <= qn + |r|
ok = all(2 ** v2(x) <= abs(x) for x in range(-5000, 5001) if x != 0)
ok = ok and all(abs(q * n - r) <= q * n + abs(r)
                for q in (1, 3, 5, 7) for n in range(1, 60) for r in range(-200, 201))
leg("(ii) valuation bound and triangle inequality on a dense small grid", ok)

# ---------------------------------------------------------------- (iii)
def cap_C(k):
    out = Fraction(1)
    for i in range(1, k + 1):
        out *= 1 + Fraction(1, 3 * (2 * i - 1))
    return out


# majorization: sorted distinct odd positives satisfy m_i >= 2i - 1
ok = True
for _ in range(2000):
    k = random.randint(1, 40)
    ms = sorted(random.sample(range(1, 2000, 2), k))
    ok = ok and all(ms[i] >= 2 * (i + 1) - 1 for i in range(k))
    P = Fraction(1)
    for m in ms:
        P *= 1 + Fraction(1, 3 * m)
    ok = ok and P <= cap_C(k)
    ok = ok and P <= (1 + Fraction(1, 3 * ms[0])) ** k
leg("(iii) majorization m_i >= 2i-1 and both caps on 2000 random distinct odd sets", ok)

# spans of real orbits: pre-periodic (before first repeat index) => distinct odd values and caps hold
ok = True
count = 0
violations_distinct = 0
for n0 in list(range(1, 400)) + [random.randint(1, 10 ** 6) for _ in range(200)]:
    vals = orbit(n0, 400)
    j2, j1 = first_repeat_index(vals)
    if j2 is None:
        j2 = len(vals) - 1
    # every span with t2 <= j2 lies in the pre-periodic part (indices < j2)
    for _ in range(30):
        t1 = random.randint(0, j2 - 1)
        t2 = random.randint(t1 + 1, j2)
        a, e, P, odds = span_quantities(vals, t1, t2)
        ok = ok and len(set(odds)) == len(odds)
        if a >= 1:
            ok = ok and P <= cap_C(a) and P <= (1 + Fraction(1, 3 * min(odds))) ** a
            count += 1
    # any span at all with distinct odd values must satisfy the cap (the hypothesis, not pre-periodicity)
    for _ in range(30):
        t1 = random.randint(0, 399)
        t2 = random.randint(t1 + 1, 400)
        a, e, P, odds = span_quantities(vals, t1, t2)
        if a >= 1 and len(set(odds)) == len(odds):
            if not (P <= cap_C(a)):
                violations_distinct += 1
leg(f"(iii) caps on {count} pre-periodic spans of 599 orbits (odd values distinct by construction)", ok)
leg("(iii) no span with distinct odd values violates P_S <= C(k_S) (search over ~18k random spans)", violations_distinct == 0, f"{violations_distinct} violations")

# spans ending exactly at the first repeat index, and the index itself for 27
vals27 = orbit(27, 250)
j2, j1 = first_repeat_index(vals27)
leg("(iii) orbit of 27: first repeated value at index 112 (= n_109 = 4); pre-periodic indices 0..111",
    (j2, j1, vals27[112], vals27[109], vals27[111]) == (112, 109, 4, 4, 1))
ok = all(len(set(o)) == len(o) for t1 in range(0, 112)
         for o in [[vals27[j] for j in range(t1, 112) if vals27[j] % 2 == 1]])
leg("(iii) every span [t1, 112) of the 27 orbit (ending at the first repeat index) has distinct odd values", ok)
# spans past the first repeat index may still have distinct odd values (hypothesis is distinctness, not pre-periodicity)
a, e, P, odds = span_quantities(vals27, 109, 113)
leg("(iii) span [109,113) closes a loop (4 -> 2 -> 1 -> 4) yet its odd values are distinct; cap holds",
    vals27[109] == vals27[112] and odds == [1] and P <= cap_C(a))

# negative controls
vals1 = orbit(1, 6)
a, e, P, odds = span_quantities(vals1, 0, 6)
leg("(iii) negative control: two trivial-cycle passes give P_S = 16/9 > C(2) = 40/27",
    odds == [1, 1] and P == Fraction(16, 9) and cap_C(2) == Fraction(40, 27) and P > cap_C(2))
a, e, P, odds = span_quantities(vals27, 100, 250)
leg("(iii) author's control span [100,250) of 27: 1 repeated, cap violated",
    odds.count(1) == 47 and len(set(odds)) < len(odds) and P > cap_C(a))

# equality case: ride of 3
vals3 = orbit(3, 8)
a, e, P, odds = span_quantities(vals3, 0, 8)
leg("(iii) equality: ride of 3 span [0,8) has odd values 3,5,1 and P_S = C(3) = 128/81 (non-strict cap admits it)",
    sorted(odds) == [1, 3, 5] and P == cap_C(3) == Fraction(128, 81))

# harmonic chain, exact where possible
def H(m):
    return sum(Fraction(1, i) for i in range(1, m + 1))


def S(a):
    return sum(Fraction(1, 2 * i - 1) for i in range(1, a + 1))


ok = all(S(a) <= 1 + H(a - 1) / 2 for a in range(2, 400))
leg("(iii) odd-harmonic reduction S_a <= 1 + H_{a-1}/2 exact for a = 2..399", ok)
ok = all(1 + Fraction(1, 3 * (2 * i - 1)) <= 1 + Fraction(1, 3 * (2 * i - 1)) for i in range(1, 5))
# H_m <= 1 + ln m (float, margin) and the final shape
worst = min(1 + math.log(m) - float(H(m)) for m in range(1, 400))
leg("(iii) classical H_m <= 1 + ln m for m = 1..399 (float; min slack printed in report)", worst >= 0)
min_margin_ln = None
min_margin_log2 = None
logC = 0.0
for k in range(1, 200001):
    logC += math.log(1 + 1 / (3 * (2 * k - 1)))
    mg = 0.5 + math.log(k) / 6 - logC
    mg2 = 0.5 + math.log2(k) / 6 - logC / math.log(2)
    min_margin_ln = mg if min_margin_ln is None else min(min_margin_ln, mg)
    min_margin_log2 = mg2 if min_margin_log2 is None else min(min_margin_log2, mg2)
leg(f"(iii) ln C(k) <= 1/2 + (1/6) ln k for k <= 200000 (min slack {min_margin_ln:.4f})", min_margin_ln > 0)
print(f"      note: with log read as log2 the display also holds numerically to k <= 200000 (min slack {min_margin_log2:.4f}); the proof's chain establishes the natural-log reading only")
leg("(iii) k = 1: ln(4/3) <= 1/3 <= 1/2", math.log(4 / 3) <= 1 / 3 <= 0.5)

# ---------------------------------------------------------------- (iv)
# (a) (2 - log2 3)/3 > 1/8  <=>  16 - 8 log2 3 > 3  <=>  log2 3 < 13/8  <=>  3^8 < 2^13
leg("(iv)(a) rate threshold reduces to 3^8 < 2^13 and it holds", 3 ** 8 < 2 ** 13 and (2 - math.log2(3)) / 3 > 1 / 8)
# (c) log2(6/5)/3 > 1/12 <=> log2(6/5) > 1/4 <=> (6/5)^4 > 2 <=> 6^4 > 2*5^4; 1 + 1/9 = 10/9; 3*(10/9)/4 = 5/6
leg("(iv)(c) 1 + 1/(3*3) = 10/9, 3*(10/9)/4 = 5/6, 5/6 < 1, and 6^4 > 2*5^4",
    1 + Fraction(1, 9) == Fraction(10, 9) and Fraction(3) * Fraction(10, 9) / 4 == Fraction(5, 6)
    and Fraction(5, 6) < 1 and 6 ** 4 > 2 * 5 ** 4 and math.log2(6 / 5) / 3 > 1 / 12)
# depletion: with every odd value >= 3 (distinct or not), P_S <= (10/9)^a
ok = True
for _ in range(3000):
    a = random.randint(1, 30)
    ms = [2 * random.randint(1, 500) + 1 for _ in range(a)]  # odd >= 3, repeats allowed
    P = Fraction(1)
    for m in ms:
        P *= 1 + Fraction(1, 3 * m)
    ok = ok and P <= Fraction(10, 9) ** a and 3 ** a * P / 4 ** a <= Fraction(5, 6) ** a
leg("(iv)(c) P_S <= (10/9)^a and 3^a P_S/4^a <= (5/6)^a for random odd multisets >= 3 (no distinctness needed)", ok)
# (d) (log2 5 - 2)/3 > 1/16 <=> 16 log2 5 - 32 > 3 <=> log2 5 > 35/16 <=> 5^16 > 2^35
leg("(iv)(d) rate threshold reduces to 5^16 > 2^35 and it holds",
    5 ** 16 > 2 ** 35 and 5 ** 16 == 152587890625 and 2 ** 35 == 34359738368 and (math.log2(5) - 2) / 3 > 1 / 16)
# (b) base balance from the orbit of 1
vals1 = orbit(1, 3)
a, e, P, odds = span_quantities(vals1, 0, 3)
leg("(iv)(b) orbit of 1 is 1,4,2,1; span [0,3): a=1, e=2, P=4/3, 3 P / 4 = 1",
    vals1 == [1, 4, 2, 1] and (a, e, P) == (1, 2, Fraction(4, 3)) and 3 ** a * P / 2 ** e == 1)
# (d) mirror identity on random 5x+1 starts, integer-cleared form, plus P5 >= 1 with strict when a >= 1
ok = True
count = 0
for _ in range(200):
    n0 = random.randint(1, 10 ** 4)
    steps = random.randint(1, 80)
    vals = orbit(n0, steps, mult=5)
    for _ in range(10):
        t1 = random.randint(0, steps - 1)
        t2 = random.randint(t1 + 1, steps)
        ok = ok and check_identity_integer(vals, t1, t2, mult=5)
        a, e, P5, _ = span_quantities(vals, t1, t2, mult=5)
        ok = ok and (P5 > 1 if a >= 1 else P5 == 1)
        count += 1
leg(f"(iv)(d) 5x+1 mirror identity (integer-cleared) on {count} random spans; P5_S > 1 iff a_S >= 1", ok)

# ---------------------------------------------------------------- summary
if FAILS:
    print(f"FAILURES ({len(FAILS)}): " + "; ".join(FAILS))
    sys.exit(1)
print("ALL REVIEWER LEGS PASS")
