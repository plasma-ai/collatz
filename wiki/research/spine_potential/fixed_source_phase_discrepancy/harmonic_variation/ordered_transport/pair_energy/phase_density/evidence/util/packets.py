"""Joint packet comparison and an exact phase-character recurrence.

The packet counterexamples use rational outward bounds. The retained computation uses rational outward bounds throughout.
No arbitrary-depth density bound is asserted.
"""
from util.checks import check
from fractions import Fraction as F
import json
from math import isqrt
from collections import Counter
B = 70
UNIT = 1 << B

def weight_bounds(o, n):
    lo = isqrt(isqrt(3 ** o << 4 * B >> n))
    exact = lo ** 4 << n == 3 ** o << 4 * B
    return (lo, lo if exact else lo + 1)

def law(n):
    out = []
    for m in range(2, 3 * 2 ** n, 3):
        x, o = (m, 0)
        for _ in range(n):
            odd = x % 2
            o += odd
            x = ((1 + 2 * odd) * x + odd) // 2
        lo, hi = weight_bounds(o, n)
        out.append((F(x * 2 ** n, 3 ** o), lo, hi, m, o))
    return sorted(out)

def packet_comparisons():
    blo, bhi = weight_bounds(0, 1)
    alo, ahi = weight_bounds(1, 1)
    kup = F(bhi + ahi, 2 * UNIT)
    laws = [law(n) for n in range(15)]
    for d in (1, 2):
        for n in range(15 - d):
            L = 3 * 2 ** n
            old = sorted(((t + k * L, lo, hi, m + k * L, o) for k in range(2 ** d) for t, lo, hi, m, o in laws[n]))
            target = laws[n + d]
            old_index = 0
            old_hi = 0
            target_lo = 0
            witness = None
            for z, lo, hi, m, o in target:
                target_lo += lo
                while old_index < len(old) and old[old_index][0] <= z:
                    old_hi += old[old_index][2]
                    old_index += 1
                lower = F(target_lo, UNIT) - kup ** d * F(old_hi, UNIT)
                if lower > 0:
                    witness = dict(test='pointwise mean contraction fails', n=n, steps=d, z=str(z), original_source=m, positive_lower=str(lower), value=float(lower))
                    break
            if witness:
                print(json.dumps(witness), flush=True)
                break
    states = [(2, 3, 1, 0)]
    for depth in range(2):
        children = []
        for r, q, multiplicity, o in states:
            children.extend([(r * pow(2, -1, q) % q, q, multiplicity, o), ((3 * r + 1) * pow(2, -1, 3 * q) % (3 * q), 3 * q, multiplicity, o + 1)])
        states = children
    check([(r, q, o) for r, q, _, o in states] == [(2, 3, 0), (2, 9, 1), (4, 9, 1), (26, 27, 2)], '[(r, q, o) for r, q, _, o in states] == [(2, 3, 0), (2, 9, 1), (4, 9, 1), (26, 27, 2)]')
    print(json.dumps(dict(test='exact four-child root states', states=[(r, q, o) for r, q, _, o in states])))
    z = F(128, 3)
    counts = {n: dict(Counter((o for t, _, _, _, o in laws[n] if t <= z))) for n in (5, 7)}
    check(counts[5] == {0: 1, 1: 2, 2: 6, 3: 4, 4: 1}, 'counts[5] == {0: 1, 1: 2, 2: 6, 3: 4, 4: 1}')
    check(counts[7] == {1: 1, 2: 3, 3: 5, 4: 4, 6: 1}, 'counts[7] == {1: 1, 2: 3, 3: 5, 4: 4, 6: 1}')
    check(F(329, 250) ** 4 < 3 < F(1317, 1000) ** 4, 'F(329, 250) ** 4 < 3 < F(1317, 1000) ** 4')
    bracket = 1 - 9 * F(1317, 1000) + 5 * F(329, 250) ** 2 + F(329, 250) ** 3
    check(F(21, 25) ** 4 < F(1, 2), 'F(21, 25) ** 4 < F(1, 2)')
    check(F(21, 25) ** 7 * bracket / 2 > F(1, 100), 'F(21, 25) ** 7 * bracket / 2 > F(1, 100)')
    print(json.dumps(dict(test='small exact two-step witness polynomial', n=5, z=str(z), counts=counts, excess='b^7(1-9c+5c^2+c^3)/2', lower='1/100')))

def main():
    packet_comparisons()
