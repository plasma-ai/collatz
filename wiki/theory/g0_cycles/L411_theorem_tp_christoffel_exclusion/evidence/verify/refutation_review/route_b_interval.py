"""Route B (independent, covers ALL m, n >= 1 for each pair): the interval reduction.
Lemma: for D_u, D_v of the same sign and every m, n >= 1, x(u^m v^n) lies strictly
between x_u and x_v (weighted mediant with positive weights; x_u != x_v).  Hence an
integer cycle word u^m v^n would give a T_{+1}-periodic INTEGER strictly between x_u
and x_v (c = -1 is the mirror image: T_{-1}-periodic y <=> T_{+1}-periodic -y, and the
c = -1 interval is the negation).  So for each pair: enumerate every integer strictly
between x_u and x_v, iterate T_{+1} on Z, and report any periodic one together with its
cycle word; TP for that pair (all exponents, both signs) fails only if some such periodic
integer has cycle word a rotation of u^m v^n.
Primitive: orbit simulation of T on Z, no rho, no gcd.
"""
import sys
from fractions import Fraction
from math import gcd, floor, ceil

def christoffel(p, q):
    n = p + q
    return tuple(((i + 1) * p) // n - (i * p) // n for i in range(n))

def x_of(w):
    n = len(w); b = sum(w)
    rho = 0
    for k in range(n):
        if w[k]:
            rho += 3 ** sum(w[k + 1:]) * 2 ** k
    return Fraction(rho, 2 ** n - 3 ** b)

def T(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2

def periodic(y, cap=10**6):
    """Return the cycle word if y is T_{+1}-periodic on Z; None if the orbit enters a cycle
    not containing y (a repeated value other than y); "CAP" if neither within cap steps."""
    x = y; word = []; seen = {y}
    for _ in range(cap):
        word.append(x % 2)
        x = T(x)
        if x == y:
            return tuple(word)
        if x in seen:
            return None
        seen.add(x)
    return "CAP"

PMAX, QMAX = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) > 2 else (120, 80)
slopes = [(0, 1), (1, 0)] + [(p, q) for p in range(1, PMAX + 1) for q in range(1, QMAX + 1) if gcd(p, q) == 1]
X = {}
for p, q in slopes:
    w = christoffel(p, q)
    X[(p, q)] = x_of(w)

pairs = 0; ints_checked = 0; periodic_found = []; widest = (0, None); biggest = (0, None); caps = 0
for (p1, q1) in slopes:
    for (p2, q2) in slopes:
        if (p1, q1) >= (p2, q2) or abs(p1 * q2 - p2 * q1) != 1:
            continue
        xu, xv = X[(p1, q1)], X[(p2, q2)]
        Du_sign = 1 if xu >= 0 else -1  # sign of x equals sign of D (rho > 0) except rho = 0 for the word 0
        # same-sign test via D directly:
        wu = christoffel(p1, q1); wv = christoffel(p2, q2)
        Du = 2 ** len(wu) - 3 ** sum(wu); Dv = 2 ** len(wv) - 3 ** sum(wv)
        if Du * Dv <= 0 or abs(Du * Dv) < 2:
            continue
        pairs += 1
        lo, hi = min(xu, xv), max(xu, xv)
        first = floor(lo) + 1; last = ceil(hi) - 1
        count = max(0, last - first + 1)
        if count > widest[0]:
            widest = (count, (p1, q1, p2, q2, float(lo), float(hi)))
        for y in range(first, last + 1):
            ints_checked += 1
            if abs(y) > biggest[0]:
                biggest = (abs(y), (p1, q1, p2, q2))
            res = periodic(y)
            if res == "CAP":
                caps += 1
                print("CAP reached for", y, (p1, q1, p2, q2))
            elif res is not None:
                periodic_found.append((y, res, (p1, q1, p2, q2)))
print(f"grid p<={PMAX} q<={QMAX} (+ trivial words 0 and 1): same-sign Farey-adjacent |DuDv|>=2 pairs = {pairs}")
print(f"integers strictly between x_u and x_v checked: {ints_checked}; iteration caps hit: {caps}")
print(f"widest interval: {widest[0]} integers, pair (p1,q1,p2,q2,lo,hi) = {widest[1]}")
print(f"largest |integer| examined: {biggest}")
print(f"T_{{+1}}-periodic integers found in intervals: {len(periodic_found)}")
from collections import Counter
cyc = Counter()
for y, word, pair in periodic_found:
    cyc[(y, ''.join(map(str, word)))] += 1
for k, v in sorted(cyc.items()):
    print(f"   periodic integer {k[0]} with cycle word {k[1]} appears in {v} pair-intervals")
