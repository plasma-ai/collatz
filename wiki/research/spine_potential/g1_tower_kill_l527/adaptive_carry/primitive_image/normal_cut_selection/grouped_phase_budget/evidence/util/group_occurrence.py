"""Arithmetic first tests of the nonlocal grouped occurrence argument.

The long AP windows are represented by closed formulas, not materialized.
Their clocks below are arbitrary cuts: cofinal normal-cut availability is a
separate proved input. This is not an integer realization of the formal word.
"""
from local_checks import require
from fractions import Fraction as F
from pathlib import Path
import json
from math import ceil
HERE = Path(__file__).resolve().parent.parent / 'output'
KAPPA = F(13, 376960)
ASPECT = ceil(8 / KAPPA)

def exit_clock(j):
    return j * (j + 11) // 2

def start_clock(i):
    return i * (i + 9) // 2 - 4

def local_length(i):
    return 2 * i + 10

def mass(a, b):
    """Sum d_i=i+4 for a<=i<b."""
    return (b - a) * (a + b + 7) // 2 if b >= a else 0

def parity_mass(a, b, p):
    first = a + (p - a) % 2
    if first >= b:
        return 0
    count = (b - 1 - first) // 2 + 1
    return count * (first + count + 3)

def first_true(test):
    lo, hi = (0, 1)
    if test(lo):
        return lo
    while not test(hi):
        hi *= 2
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if test(mid):
            hi = mid
        else:
            lo = mid
    return hi

def test_groups():
    old = exit_clock(100) + 3
    out = []
    for k in range(3, 8):
        eps = F(1, 10 ** k)
        inner = min(eps / 2, KAPPA / 8)
        first_short = first_true(lambda i: local_length(i) < inner * exit_clock(i + 1))
        j = first_true(lambda j: j >= 100 * (first_short + 1) and exit_clock(j) >= 4 * (old + 4) / KAPPA)
        new = exit_clock(j)
        total = mass(first_short, j)
        require(total >= KAPPA * new, 'total >= KAPPA * new')
        first_inside = max(first_short, first_true(lambda i: start_clock(i) >= old))
        inside = mass(first_inside, j)
        full_before = first_true(lambda i: exit_clock(i + 1) > old)
        straddlers = [i for i in range(max(0, full_before - 2), full_before + 3) if i >= first_short and start_clock(i) < old < exit_clock(i + 1)]
        require(len(straddlers) <= 2, 'len(straddlers) <= 2')
        require(mass(first_short, min(j, max(first_short, full_before))) <= old + 4, 'mass(first_short, min(j, max(first_short, full_before))) <= old + 4')
        require(sum((i + 4 for i in straddlers)) <= 2 * inner * new, 'sum((i + 4 for i in straddlers)) <= 2 * inner * new')
        require(inside >= KAPPA * new / 2, 'inside >= KAPPA * new / 2')
        require(inside >= KAPPA * (new - old) / 2, 'inside >= KAPPA * (new - old) / 2')
        require(local_length(j - 1) < inner * new <= eps * (new - old), 'local_length(j - 1) < inner * new <= eps * (new - old)')
        even, odd = (parity_mass(first_inside, j, p) for p in (0, 1))
        require(even + odd == inside, 'even + odd == inside')
        require(max(even, odd) >= KAPPA * new / 4, 'max(even, odd) >= KAPPA * new / 4')
        require(local_length(first_inside) <= ASPECT * (first_inside + 4), 'local_length(first_inside) <= ASPECT * (first_inside + 4)')
        require(start_clock(first_inside + 2) > exit_clock(first_inside + 1), 'start_clock(first_inside + 2) > exit_clock(first_inside + 1)')
        out.append(dict(epsilon=str(eps), inner=str(inner), old_clock=str(old), new_clock=str(new), first_short=first_short, last_index=j - 1, depth_mass=str(inside), straddlers=straddlers, disjoint_depth_mass=str(max(even, odd)), aspect_bound=ASPECT))
        old = new
    return out

def controls():
    require(3 ** 5 < 2 ** 8, '3 ** 5 < 2 ** 8')
    require(F(1) - F(5, 2) * F(3, 8) == F(1, 16), 'F(1) - F(5, 2) * F(3, 8) == F(1, 16)')
    require(F(13, 589) * (F(2, 5) - F(3, 8)) * F(1, 16) == KAPPA, 'F(13, 589) * (F(2, 5) - F(3, 8)) * F(1, 16) == KAPPA')
    require(5 ** 3 > 2 ** 5, '5 ** 3 > 2 ** 5')
    d = 7
    N = 0
    out = []
    for _ in range(3):
        nxt = d ** 3
        G = (3 * nxt - d) // 2
        N += G + nxt
        require(F(nxt, N) > F(3, 8), 'F(nxt, N) > F(3, 8)')
        out.append(dict(next_depth=str(nxt), exit_clock=str(N), selected_depth_fraction=str(F(nxt, N))))
        d = nxt
    return out
if __name__ == '__main__':
    data = dict(groups=test_groups(), formal_density_counterword=controls())
    (HERE / 'group_occurrence.json').write_text(json.dumps(data, indent=2) + '\n')
    print('five compressed complete-group and disjoint-parity tests passed; three formal counterword exits violate Q=1 concentration')
    print('exact rational mass constant', KAPPA)
