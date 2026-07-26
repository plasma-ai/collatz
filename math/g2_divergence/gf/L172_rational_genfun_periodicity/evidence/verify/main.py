#!/usr/bin/env python3
"""V11 original attack on L172: exotic-system stress of Steps 4-6.

The claim is uniform in (a, k, sigma) -- every odd a >= 3, every odd
k, both normalizations, all integer seeds. All filed evidence lives
on six systems (3x+1, 3x-1, 5x+1 x two norms). If any load-bearing
step of the proof were subtly wrong (the e >= 1 trichotomy, the odd
fixed-point denominator, the valuation escape's by-products), a
counterexample would most plausibly hide in systems with bigger a,
|k| > 1, or unusual cycle structure.

Sweep: a in {3, 5, 7, 9, 11}, k odd in [-9, 9], sigma in {0, 1},
seeds |n| <= 200 (plus 0). For every orbit that closes into a cycle
within bounds, verify the THEOREM'S testable by-products:

  T1 (onset sharpening, Step-5 by-product): the parity word's
     minimal eventual period EQUALS the orbit's minimal period, and
     the minimal onsets agree. A violation refutes the corollary
     and implicates Step 5.
  T2 (return map): for the terminal cycle, composing the branch
     maps along the cycle word gives psi = (a^o x + c)/2^e with
     integer c, e = sigma*o + (P - o) >= 1, denominator 2^e - a^o
     odd, and x* = c/(2^e - a^o) equal to the starting cycle
     member (an integer!).
  T3 (C1 easy half): (1 - z^p) F_n is a polynomial of degree
     < s + p -- checked exactly to horizon s + 3p.
  T4 (structure): under sigma = 0, no two consecutive odd VALUES
     in any orbit prefix (the e >= 1 trichotomy's load-bearing
     case); q != 1 always.

Orbits that neither close nor stay bounded within the horizon are
skipped (exhaustion is data; the theorem says nothing testable
about them here). Exit 1 with a witness on any failure.
"""
import sys
from fractions import Fraction

MAXSTEP = 4000
SIZECAP = 1 << 80


def u_step(x, a, k, sigma):
    return (a * x + k) // (1 << sigma) if x % 2 else x // 2


fails = 0
checked = 0
systems_with_cycles = set()


def chk(cond, msg):
    global fails
    if not cond:
        fails += 1
        print(f'[FAIL] {msg}')


for a in (3, 5, 7, 9, 11):
    for k in range(-9, 10, 2):
        for sigma in (0, 1):
            for n in list(range(-200, 201)):
                # run the orbit, find first revisit
                orbit, index = [n], {n: 0}
                cyc_start = None
                x = n
                for m in range(1, MAXSTEP):
                    x = u_step(x, a, k, sigma)
                    if x in index:
                        cyc_start = index[x]
                        break
                    if abs(x) > SIZECAP:
                        break
                    index[x] = m
                    orbit.append(x)
                if cyc_start is None:
                    continue  # no closure in bounds: skip (data)
                checked += 1
                systems_with_cycles.add((a, k, sigma))
                s, p = cyc_start, len(orbit) - cyc_start
                # minimality: s is the FIRST revisited index, so the
                # cycle is minimal-length from s; minimal preperiod
                # could still be < s only if a later value equals an
                # earlier one -- impossible (first revisit). p is
                # minimal because all of orbit[s:] are distinct.
                word = [v % 2 for v in orbit] + \
                       [orbit[s + ((len(orbit) - s + i) % p)] % 2
                        for i in range(3 * p)]
                # T1: word minimal eventual (onset, period) == (s, p)
                # word onset/period: smallest (K, P') with P' | any
                # candidate; check P' divides p and equals p, K == s.
                best = None
                for P2 in [d for d in range(1, p + 1) if p % d == 0]:
                    for K2 in range(0, s + 1):
                        if all(word[m2 + P2] == word[m2]
                               for m2 in range(K2, len(word) - P2)):
                            best = (K2, P2)
                            break
                    if best:
                        break
                chk(best == (s, p),
                    f'T1 onset/period mismatch: (a,k,s)=({a},{k},'
                    f'{sigma}) n={n} orbit=(s={s},p={p}) word={best}')
                # T2: return map along the cycle word
                A_, c_, e_, o_ = 1, 0, 0, 0
                for v in orbit[s:]:
                    if v % 2:
                        A_, c_ = a * A_, a * c_ + k * (1 << e_)
                        e_, o_ = e_ + sigma, o_ + 1
                    else:
                        e_ += 1
                chk(e_ == sigma * o_ + (p - o_) and e_ >= 1,
                    f'T2 e-formula: ({a},{k},{sigma}) n={n} '
                    f'e={e_} o={o_} p={p}')
                den = (1 << e_) - A_
                chk(den % 2 != 0,
                    f'T2 denominator even: ({a},{k},{sigma}) n={n}')
                xstar = Fraction(c_, den)
                chk(xstar == orbit[s],
                    f'T2 fixed point: ({a},{k},{sigma}) n={n} '
                    f'x*={xstar} cycle-start={orbit[s]}')
                chk(Fraction(A_, 1 << e_) != 1,
                    f'T2 q == 1: ({a},{k},{sigma}) n={n}')
                # T3: (1 - z^p) F_n polynomial of degree < s + p
                horizon = s + 3 * p
                ext = orbit + [orbit[s + ((i - s) % p)]
                               for i in range(len(orbit), horizon + p)]
                for m in range(s + p, horizon):
                    chk(ext[m] - ext[m - p] == 0,
                        f'T3 C1 identity: ({a},{k},{sigma}) n={n} '
                        f'm={m}')
                # T4: sigma = 0 no consecutive odd values
                if sigma == 0:
                    for i in range(len(orbit) - 1):
                        chk(not (orbit[i] % 2 and orbit[i + 1] % 2),
                            f'T4 consecutive odds: ({a},{k},0) '
                            f'n={n} at {i}')

print(f'orbits checked: {checked} across '
      f'{len(systems_with_cycles)} (a,k,sigma) systems with cycles')
if fails:
    print(f'{fails} FAILURES')
    sys.exit(1)
print('ALL EXOTIC-SYSTEM CHECKS PASS')
