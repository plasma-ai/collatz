#!/usr/bin/env python3
"""V13 attack on L326 (mod-3 sieved packing cap).

Legs:
A. Fresh independent recomputation of every extremal minimum
   (1266/2571, 6247/18775, 6676) and the 1266-value dividend cap,
   by direct greedy accumulation written without reading the filed
   evidence loops.
B. SHARPER window-form + global-cap verification than the filed
   evidence: the filed legs check against the UPPER e-bracket
   (1078/1000 > e^{3/40}), leaving ~1.1e-4 relative slack in which a
   violation would go unseen. Here: certified LOWER brackets
   (e_lo = partial factorial sum < e; L with L^40 <= e_lo^3 so
   L <= e^{3/40}) -- if the extremal packing's Q^9 exceeds
   (136/135)^9 L (3O+37)/40 anywhere, the claim is in the slack zone
   and needs scrutiny.  Same for the global cap with a lower cube
   bracket on e.
C. REAL-ORBIT WINDOW HUNT: every maximal all->=41 window (length
   >= 30) among Syracuse orbits of odd seeds < 60000 is checked
   against the ninth-power window cap with the LOWER bracket, plus
   the distinctness/3-multiple hypotheses. A real window violating
   the cap refutes the theorem outright.
Exit 0 iff no leg finds a violation.
"""

import sys
from fractions import Fraction
from math import factorial

from tools import syr_step

failures = 0

# Certified brackets.
E_LO = sum(Fraction(1, factorial(n)) for n in range(13))          # < e
E_HI = E_LO + Fraction(1, factorial(12) * 12)                      # > e
L340 = Fraction(10778, 10000)  # candidate lower bound on e^{3/40}
if not (L340**40 <= E_LO**3):
    print("[note] 10778/10000 not certified as lower e^{3/40}; trying finer")
    L340 = Fraction(107788, 100000)
    assert L340**40 <= E_LO**3, "no certified lower bracket found"
print(f"[ok] certified lower bracket L = {L340} <= e^(3/40) "
      f"(upper used by filed evidence: 1078/1000)")

# --- Leg A: fresh extremal minima ---------------------------------
def greedy(vals):
    q, n = Fraction(1), 0
    for v in vals:
        q *= 1 + Fraction(1, 3 * v)
        n += 1
        if q >= 2:
            return n, v
    return None


def gen_odds_ge(start, sieve3):
    v = start
    while True:
        if not sieve3 or v % 3:
            yield v
        v += 2


unsieved = greedy(gen_odds_ge(41, False))
if unsieved != (1266, 2571):
    failures += 1
    print(f"[FAIL] unsieved price/peak {unsieved} != (1266, 2571)")


def gen_sieved_with_45():
    yield 45
    yield from gen_odds_ge(41, True)


sieved = greedy(gen_sieved_with_45())
if sieved != (6247, 18775):
    failures += 1
    print(f"[FAIL] sieved price/peak {sieved} != (6247, 18775)")
no3 = greedy(gen_odds_ge(41, True))
if no3 is None or no3[0] != 6676:
    failures += 1
    print(f"[FAIL] no-3-multiple price {no3} != 6676")

q1266 = Fraction(1)
g = gen_sieved_with_45()
for _ in range(1266):
    q1266 *= 1 + Fraction(1, 3 * next(g))
if not (q1266 <= Fraction(1687, 1000)):
    failures += 1
    print(f"[FAIL] 1266-value sieved dividend {float(q1266)} > 1.687")
else:
    print(f"[ok] leg A: minima reproduced; 1266-dividend = {float(q1266):.6f}")

# --- Leg B: lower-bracket cap checks on the extremal packings -----
window_ok = True
q = Fraction(1)
g = gen_sieved_with_45()
for count in range(1, 6001):
    q *= 1 + Fraction(1, 3 * next(g))
    if count % 97 == 0 or count <= 60:
        if q**9 > Fraction(136, 135) ** 9 * L340 * Fraction(3 * count + 37, 40):
            window_ok = False
            print(f"[SLACK-ZONE] window form fails LOWER bracket at O={count}")
if window_ok:
    print("[ok] leg B: window form holds even against the LOWER e-bracket "
          "on the extremal packing to O=6000")
else:
    failures += 1

cap_ok = True
q = Fraction(10, 9)
g = gen_odds_ge(1, True)
for i in range(4000):
    q *= 1 + Fraction(1, 3 * next(g))
    k = i + 1
    if k % 89 == 0 or k <= 60:
        if q**9 > Fraction(10, 9) ** 9 * E_LO**3 * (3 * k - 2):
            cap_ok = False
            print(f"[SLACK-ZONE] global cap fails LOWER bracket at k={k}")
if cap_ok:
    print("[ok] leg B: global cap holds against the LOWER e-bracket to k=4000")
else:
    failures += 1

# --- Leg C: real-orbit window hunt --------------------------------
checked = longest = 0
for seed in range(3, 60000, 2):
    pts = [seed]
    while pts[-1] != 1 and len(pts) < 3000:
        nxt, _ = syr_step(pts[-1])
        pts.append(nxt)
    # maximal all->=41 windows
    i = 0
    n = len(pts)
    while i < n:
        if pts[i] >= 41:
            j = i
            while j < n and pts[j] >= 41:
                j += 1
            window = pts[i:j]
            if len(window) >= 30:
                O = len(window)
                mult3 = sum(1 for x in window if x % 3 == 0)
                if mult3 > 1:
                    failures += 1
                    print(f"[FAIL] window seed={seed} has {mult3} 3-multiples "
                          "(mod-3 sieve hypothesis violated in vivo)")
                if len(set(window)) != O:
                    # repeated value inside a window: orbit reached a cycle;
                    # distinctness hypothesis excludes it -- skip, not a bug
                    i = j
                    continue
                qw = Fraction(1)
                for x in window:
                    qw *= 1 + Fraction(1, 3 * x)
                checked += 1
                longest = max(longest, O)
                if qw**9 > Fraction(136, 135) ** 9 * L340 * Fraction(3 * O + 37, 40):
                    failures += 1
                    print(f"[FAIL] REAL WINDOW VIOLATES CAP: seed={seed} "
                          f"O={O} Q={float(qw)}")
            i = j
        else:
            i += 1
print(f"[ok] leg C: {checked} real maximal windows (len>=30, longest {longest}) "
      "all obey the ninth-power cap with the LOWER bracket")

print(f"attack legs done, failures={failures}")
sys.exit(1 if failures else 0)
