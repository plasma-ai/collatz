#!/usr/bin/env python3
"""Grader spot-check for the L259 review (separately spawned grader).

Re-derives the two most load-bearing steps by routes different from
both the author's evidence and the reviewer's independent.py:
 (A) ledger (i) via the classical closed form
     2^{S_p} x_p = 3^p x_0 + sum_{j<p} 3^{p-1-j} 2^{S_j},
     from which sum_{j<p} 1/R_j = 3 (y_p - x_0) follows by dividing by
     3^p; checked exactly on rides generated with a plain 3x+1 / v_2 loop
     (no tools import), and the dwell-count ledger at V=0,1 on data.
 (B) band exclusion (iii) at M* = 2: q_0 via Decimal fifth root then
     exact integer fix-up; u_0, u_1, u_2 by direct integer scan from 30;
     stretch sums written out by hand (two stretches), firing inequality
     derived from the ledger, not copied from the author's routine.
 (C) kill (ii) A = 9/10, j_0 = 1 at p* = 73 with EXACT Fractions
     (no fixed point): the certified lower sum sum_{1<=j<p} 1/m_j with
     m_j = min{n : n^6 >= j^5}, first p with (S/A) > 3(1649/1000 p^{1/6} - 1).
 (D) reviewer's Finding 4 (two-ahead scan stops at M=59) and Finding 7
     (aggregate 226) re-checked from the committed main.py text.
Exit 0 iff all pass.
"""
import sys
from fractions import Fraction
from decimal import Decimal, getcontext

FAILS = []
def chk(name, ok, detail=""):
    print(f"  [{'ok' if ok else 'FAIL'}] {name}" + (f" -- {detail}" if detail else ""))
    if not ok: FAILS.append(name)

c = Fraction(4947, 1000)
EH_UP = Fraction(1649, 1000)

# ---------------- (A) ledger via closed form
def ride(x0, pmax):
    xs, es = [x0], []
    while len(xs) - 1 < pmax and xs[-1] != 1:
        y = 3 * xs[-1] + 1
        e = 0
        while y % 2 == 0:
            y //= 2; e += 1
        xs.append(y); es.append(e)
    return xs, es

for x0, pmax in [(27, 200), (703, 250), (31, 200), ((1 << 180) * 5 - 1, 140)]:
    xs, es = ride(x0, pmax)
    p = len(xs) - 1
    S = [0]
    for e in es: S.append(S[-1] + e)
    ok_closed = True; ok_ledger = True; ok_dwell = True
    for m in range(1, p + 1):
        # classical closed form
        rhs = 3 ** m * x0 + sum(3 ** (m - 1 - j) * (1 << S[j]) for j in range(m))
        ok_closed &= ((1 << S[m]) * xs[m] == rhs)
        # divide by 3^m: y_m = x_0 + (1/3) sum_{j<m} 2^{S_j}/3^j = x_0 + (1/3) sum 1/R_j
        y_m = Fraction(xs[m] * (1 << S[m]), 3 ** m)
        inv_R_sum = sum(Fraction(1 << S[j], 3 ** j) for j in range(m))
        ok_ledger &= (inv_R_sum == 3 * (y_m - x0))
        # dwell count ledger with cap in upper enclosure: #{j<m: R_j <= 6^V} <= 3 x0 6^V (1.649 m^{1/6} - 1)
        # i.e. (cnt/(3 x0 6^V) + 1)^6 <= 1.649^6 m
        for V in (0, 1):
            cnt = sum(1 for j in range(m) if Fraction(3 ** j, 1 << S[j]) <= 6 ** V)
            ok_dwell &= ((Fraction(cnt, 3 * x0 * 6 ** V) + 1) ** 6 <= EH_UP ** 6 * m)
    chk(f"(A) ride {str(x0)[:10]} p={p}: closed form, ledger sum 1/R_j == 3(y_p - x_0), dwell-count ledger V=0,1",
        ok_closed and ok_ledger and ok_dwell, f"distinct={len(set(xs))==len(xs)}")

# ---------------- (B) schedule and M* = 2
getcontext().prec = 60
# q_0 = max{q : (2^30 c)^6 >= (6q)^5}  <=> 6q <= ((2^30 c)^6)^{1/5}
T = (Fraction(1 << 30) * c) ** 6
approx = (Decimal(T.numerator) / Decimal(T.denominator)) ** (Decimal(1) / 5)
p0 = int(approx)
while Fraction((p0 + 1) ** 5) <= T: p0 += 1
while Fraction(p0 ** 5) > T: p0 -= 1
q0 = p0 // 6
chk("(B) q_0 = 78007953752 via Decimal fifth root + exact fix-up", q0 == 78007953752, f"q0={q0}, 6q0={6*q0}, p0={p0}")
chk("(B) q_0 maximal exactly", Fraction((6 * q0) ** 5) <= T < Fraction((6 * (q0 + 1)) ** 5))
q = [q0 * 6 ** m for m in range(4)]
def u_of(m):
    u = 30
    while (Fraction(1 << u) * c) ** 6 < q[m + 1] ** 5: u += 1
    return u
u0, u1, u2 = u_of(0), u_of(1), u_of(2)
chk("(B) depths u_0, u_1, u_2 = 30, 33, 35", (u0, u1, u2) == (30, 33, 35), f"{(u0,u1,u2)}")
# Reading: R_j <= 2^{u_m}/x_0 on (q_m, q_{m+1}] for m = 0, 1. Each step contributes 1/R_j >= x_0/2^{u_m}.
# Through p = q_2 the steps j in (q_0, q_1] and (q_1, q_2] number 5 q_0 and 5 q_1; the certified form drops
# the endpoint j = q_2 (since the sum is over j < p = q_2, the last stretch contributes 5 q_1 - 1 steps j in (q_1, q_2)).
# Note the author's routine drops only ONE endpoint term (the last stretch's), treating stretch 0 as 5 q_0 full terms
# j in (q_0, q_1]; j = q_1 belongs to the sum over j < q_2, so that is legitimate. Lower mass (divided by x_0):
lb = Fraction(5 * q[0], 1 << u0) + Fraction(5 * q[1] - 1, 1 << u1)
# Budget from ledger: sum_{j<p} 1/R_j <= 3 x_0 (e^{1/2} p^{1/6} - 1) < 3 x_0 (1.649 p^{1/6} - 1).
# Contradiction iff lb > 3 (1.649 q_2^{1/6} - 1) <=> (lb/3 + 1)^6 > 1.649^6 q_2.
fires2 = (lb / 3 + 1) ** 6 > EH_UP ** 6 * q[2]
lb1 = Fraction(5 * q[0] - 1, 1 << u0)
fires1 = (lb1 / 3 + 1) ** 6 > EH_UP ** 6 * q[1]
chk("(B) one-ahead band: does NOT fire at M = 1, FIRES at M = 2 (hand-written two-stretch sum)", (not fires1) and fires2,
    f"M=1 ratio^6={float((lb1/3+1)**6/(EH_UP**6*q[1])):.4f}; M=2 ratio^6={float((lb/3+1)**6/(EH_UP**6*q[2])):.4f}")
# sanity: also with ALL endpoint terms kept (upper reading) and with a stricter drop of BOTH endpoints: still fires at M=2
lb_strict = Fraction(5 * q[0] - 1, 1 << u0) + Fraction(5 * q[1] - 1, 1 << u1)
chk("(B) M = 2 still fires when both stretch endpoints are dropped (robust to endpoint convention)",
    (lb_strict / 3 + 1) ** 6 > EH_UP ** 6 * q[2])
# the exact-e budget is smaller than the 1.649 budget, so firing against 1.649 implies firing against e^{1/2}:
chk("(B) direction: 1.649^2 > e (2719201/10^6 > e), so exceeding the 1649/1000 budget exceeds the true budget",
    Fraction(2719201, 10**6) > sum(Fraction(1, __import__('math').factorial(i)) for i in range(30)) + Fraction(1, 10**30))
# two-ahead at M = 2 does not fire
lb2a = Fraction(5 * q[0], 1 << u1) + Fraction(5 * q[1] - 1, 1 << u2)
chk("(B) two-ahead at M = 2 does not fire", not ((lb2a / 3 + 1) ** 6 > EH_UP ** 6 * q[2]))

# ---------------- (C) kill A = 9/10 at p* = 73, exact Fractions
A = Fraction(9, 10)
def m_of(j):
    n = 1
    while n ** 6 < j ** 5: n += 1
    return n
S = Fraction(0); first = None
for j in range(1, 200):
    S += Fraction(1, m_of(j))
    p = j + 1
    if (S / A) > 0 and ((S / A + 3) ** 6 > (3 * EH_UP) ** 6 * p):
        first = p; break
chk("(C) A = 9/10, j_0 = 1: first p with certified lower sum exceeding the 1649/1000 budget is 73 (exact Fractions)", first == 73, f"p*={first}")
# also A = 1000/4947 at j0 = 1 -> 2 and j0 = 100 -> 225
for An, Ad, j0, exp in [(1000, 4947, 1, 2), (1000, 4947, 100, 225)]:
    A_ = Fraction(An, Ad); S = Fraction(0); first = None
    for j in range(j0, 400):
        S += Fraction(1, m_of(j)); p = j + 1
        if (S / A_ + 3) ** 6 > (3 * EH_UP) ** 6 * p: first = p; break
    chk(f"(C) A = {An}/{Ad}, j_0 = {j0}: p* = {exp}", first == exp, f"p*={first}")
chk("(C) 6x identity and threshold: 2000*4947 == 6*1000*1649 and 2000/1649 < 2 e^{-1/2} (via e > 2718281/10^6)",
    2000 * 4947 == 6 * 1000 * 1649 and Fraction(2000, 1649) ** 2 * Fraction(2718281, 10**6) < 4)

# ---------------- (D) reviewer's findings 4 and 7 against committed main.py text
import re
src = open(sys.argv[1]).read()
chk("(D) Finding 4: band_fire_marks loops range(1, len(depths) - ahead) (ahead=1 with 61 depths -> M <= 59)",
    "for M in range(1, len(depths) - ahead):" in src and "corrected_schedule(60)" in src)
chk("(D) Finding 7: aggregate check is '75 + 56 + 41 + 31 + 23 < 245' and the sum is 226",
    "75 + 56 + 41 + 31 + 23 < 245" in src and 75 + 56 + 41 + 31 + 23 == 226)
# per-term upper brackets strict, so g(6) < 1 + 2.26 = 3.26 does hold
chk("(D) per-term 6^{-i/6} < (75,56,41,31,23)/100 strict (so 326/100 > g(6) is TRUE despite the weak aggregate)",
    all(Fraction(b, 100) ** 6 * 6 ** (i + 1) > 1 for i, b in enumerate([75, 56, 41, 31, 23])))
chk("(D) 6^{5/6} > 445/100 and 445/100 > 326/100", 6 ** 5 * 100 ** 6 > 445 ** 6 and 445 > 326)
chk("(D) g(6) > 3 via (74,55,40,30,22): per-term strict lower brackets, sum 221 > 200",
    all(Fraction(b, 100) ** 6 * 6 ** (i + 1) < 1 for i, b in enumerate([74, 55, 40, 30, 22])))
chk("(D) g(10) < 3 via (69,47,32,22,15): per-term strict upper brackets, sum 185 < 200",
    all(Fraction(b, 100) ** 6 * 10 ** (i + 1) > 1 for i, b in enumerate([69, 47, 32, 22, 15])))

print("FAILURES:", FAILS if FAILS else "none")
sys.exit(1 if FAILS else 0)
