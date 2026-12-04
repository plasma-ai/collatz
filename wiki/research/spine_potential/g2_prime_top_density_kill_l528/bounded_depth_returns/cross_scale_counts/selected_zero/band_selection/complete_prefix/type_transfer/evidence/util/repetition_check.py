"""Exact checks for the periodic-approximant inequality (periodic approximation) and controls."""
from fractions import Fraction as Fr
from itertools import product
import json, sys
from straightening_check import need

def parity_prefix(x, L, sign=1):
    """First L parity bits of x under T(x)=x/2, (3x+sign)/2."""
    out = []
    for _ in range(L):
        b = x & 1
        out.append(b)
        x = (3 * x + sign) // 2 if b else x // 2
    return out

def S_of(word):
    m = sum(word)
    s = 0
    i = 0
    for k, b in enumerate(word):
        if b:
            s += 3 ** (m - 1 - i) * 2 ** k
            i += 1
    return (s, m)

def periodic_point(V, sign=1):
    S, m = S_of(V)
    n = len(V)
    return Fr(sign * S, 2 ** n - 3 ** m)
A2 = lambda t: 1 + Fr(4, 9) * (2 * t - 1)
A3 = lambda t: 1 + Fr(8, 27) * (2 * t - 1)
lo, hi = (Fr(19, 11), Fr(5))
need(A2(5) == 5 and A3(Fr(19, 11)) == Fr(19, 11), 'periodic parity comparison')
need(min(A2(lo), A3(lo)) == lo and max(A2(hi), A3(hi)) == hi, 'periodic parity comparison')
Nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 14
words = [w for n in range(1, 11) for w in product((0, 1), repeat=n) if 3 ** sum(w) > 2 ** n]
worst = Fr(0)
checked = 0
maxL = 0
for V in words:
    xV = periodic_point(V)
    need(xV < 0, 'periodic parity comparison')
    D = xV.denominator
    A = -xV.numerator
    Vinf = list(V) * (64 // len(V) + 2)
    for N in range(1, 2 ** Nmax):
        L = 0
        while L < 60 and (N * D + A) % 2 ** (L + 1) == 0:
            L += 1
        pv = parity_prefix(N, L + 1)
        need(pv[:L] == Vinf[:L] and (L == 60 or pv[L] != Vinf[L]), 'periodic parity comparison')
        bound = Fr(N * D + A)
        need(2 ** L <= bound, 'periodic parity comparison')
        worst = max(worst, Fr(2 ** L) / bound)
        maxL = max(maxL, L)
        checked += 1
need(periodic_point((1, 1, 0), sign=-1) == 5, 'periodic parity comparison')
need(parity_prefix(5, 30, sign=-1) == [1, 1, 0] * 10, 'periodic parity comparison')
need(periodic_point((1, 1, 0)) == -5, 'periodic parity comparison')
need(parity_prefix(-5, 30) == [1, 1, 0] * 10, 'periodic parity comparison')

def pp5(V):
    m = sum(V)
    n = len(V)
    s = 0
    i = 0
    for k, b in enumerate(V):
        if b:
            s += 5 ** (m - 1 - i) * 2 ** k
            i += 1
    return Fr(s, 2 ** n - 5 ** m)
neg5 = all((pp5(w) < 0 for n in range(1, 11) for w in product((0, 1), repeat=n) if 5 ** sum(w) > 2 ** n))
json.dump({'tau_range': [str(lo), str(hi)], 'words': len(words), 'pairs': checked, 'max_agreement': maxL, 'max_ratio_2^L_over_bound': str(worst), 'controls': {'3x-1 fixed point of 110': 5, '3x+1 fixed point of 110': -5, '5x+1 growing periodic points negative': neg5}}, open(sys.argv[2] if len(sys.argv) > 2 else 'repetition_result.json', 'w'), indent=1)
print(len(words), checked, maxL, worst, neg5)
