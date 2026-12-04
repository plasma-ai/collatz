"""Certified native-fiber residual for the constant-A word.

Condition n=0 mod3, so both root inverse trees have no odd branch. Sum
late own/F head probabilities by the negative integer endpoints through
the known source odds, then clear the one extra known native trit. The
unseen endpoint tail is bounded analytically by reciprocal squares.
"""
import json
from fractions import Fraction as F
from pathlib import Path

def step(n):
    return (3 * n - 1) // 2 if n % 2 else n // 2

def main():
    B = 10000
    cycles = [[1], [5, 7, 10], [17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34]]
    for cycle in cycles:
        if not all((step(x) == cycle[(i + 1) % len(cycle)] for i, x in enumerate(cycle))):
            raise ValueError('evidence obligation failed')
    stopped = set((x for cycle in cycles for x in cycle))
    rows = []
    unresolved = []
    mass = F(0)
    counts = {14: 0, 20: 0, 'none': 0}
    for m in range(9, B + 1, 2):
        x = m
        s = j = 0
        seen = set()
        while x not in (14, 20) and x not in stopped and (x not in seen) and (s < 10000):
            seen.add(x)
            j += x % 2
            x = step(x)
            s += 1
        if x in (14, 20):
            q = x
            counts[q] += 1
            if q == 14 and j % 2 == 0 or (q == 20 and j % 2 == 1):
                continue
            if not (j >= 1 and (q != 20 or j >= 2)):
                raise ValueError('evidence obligation failed')
            h = s - (3 * j - 3) // 2 if q == 14 else s - 3 * j // 2 + 2
            residue = (5 * (1 if h % 2 == 0 else 2) - m) % 3
            g1 = (F(0), F(3, 5), F(12, 5))[residue]
            contribution = F(29, 25) * F(2) ** (-2 * h) * g1
            if not F(2) ** (3 * j - 2 * s) <= F(q * q, m * m):
                raise ValueError('evidence obligation failed')
            mass += contribution
            rows.append(dict(m=m, q=q, steps=s, odds=j, gamma_exponent=h, residual_mod3=residue, contribution=str(contribution)))
        elif x in stopped or x in seen:
            counts['none'] += 1
        else:
            unresolved.append(m)
    tail = F(29, 25) * F(12, 5) * (F(196, 8) + F(400, 16)) * F(1, 2 * B)
    unresolved_bound = sum((F(29, 25) * F(12, 5) * (F(196, 8) + F(400, 16)) / m ** 2 for m in unresolved), F(0))
    upper = mass + tail + unresolved_bound
    if not counts == {14: 1347, 20: 274, 'none': 3375}:
        raise ValueError('evidence obligation failed')
    if not not unresolved:
        raise ValueError('evidence obligation failed')
    if not upper < F(303666, 1000000):
        raise ValueError('evidence obligation failed')
    if not (1 - upper) / 3 > F(232111, 1000000):
        raise ValueError('evidence obligation failed')
    out = dict(B=B, cap=10000, cycles=cycles, counts=counts, unresolved=unresolved, rows=rows, finite_conditional_mass=str(mass), tail=str(tail), unresolved_bound=str(unresolved_bound), conditional_union_upper=str(upper), conditional_residual_lower=str(1 - upper), full_native_fiber_lower=str((1 - upper) / 3), scope='Word A^infinity only; native n=0 mod3. No positive Bernoulli-product residual theorem.')
    print(json.dumps(dict(counts=counts, unresolved=len(unresolved), finite=float(mass), tail=float(tail), upper=float(upper), residual_lower=float((1 - upper) / 3))))
