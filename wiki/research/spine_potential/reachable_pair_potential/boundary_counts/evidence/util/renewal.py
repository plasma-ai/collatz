from .checks import require

"""Exact finite return/incidence census. Aborts, rather than truncates, an orbit.

Counts all top-window ancestor pairs and their split at k=log2(N), and
the two Cauchy--Schwarz bounds for the actual image distribution. No
all-N or convergence claim follows from these finite cases.
"""
import argparse
from array import array
from collections import Counter
from fractions import Fraction
import json
import math

def census(k, multiplier=3, sign=1):
    N = 1 << k

    def step(x):
        return (multiplier * x + sign) // 2 if x & 1 else x // 2

    def land(x):
        for _ in range(100000):
            if x <= N:
                require(x > 0, 'exact obligation failed')
                return x
            require(x.bit_length() < 256, ('height limit', x))
            x = step(x)
        raise AssertionError('return time limit, no count may be reported')
    R = array('I', [0]) * (N + 1)
    deg = array('I', [0]) * (N + 1)
    count = array('Q', [1]) * (N + 1)
    win = bytearray(N + 1)
    for y in range(1, N + 1):
        R[y] = land(step(y))
        deg[R[y]] += 1
        win[y] = y & 1 and step(y) > N
    order = array('I', (y for y in range(1, N + 1) if not deg[y]))
    i = 0
    while i < len(order):
        y = order[i]
        r = R[y]
        count[r] += count[y]
        deg[r] -= 1
        if not deg[r]:
            order.append(r)
        i += 1
    cycles = [y for y in range(1, N + 1) if deg[y]]
    require(all((not win[y] for y in cycles)), 'top-window cycle needs separate treatment')
    if k <= 12:
        direct = Counter()
        for y in range(1, N + 1):
            x, seen = (y, set())
            while x not in seen:
                seen.add(x)
                if x <= N and win[x]:
                    direct[x] += 1
                x = step(x)
                require(len(seen) < 100000, 'exact obligation failed')
        require(all((count[p] == direct[p] for p in range(1, N + 1) if win[p])), 'exact obligation failed')
    visits = array('I', [0]) * (N + 1)
    for y in reversed(order):
        visits[y] = win[y] + visits[R[y]]
    early = array('I', [0]) * (N + 1)
    image = Counter()
    for y in range(1, N + 1):
        x = y
        for _ in range(k):
            if x <= N and win[x]:
                early[x] += 1
            x = step(x)
        image[x] += 1
    mass = array('Q', [0]) * (N + 1)
    squares = array('Q', [0]) * (N + 1)
    cubes = array('Q', [0]) * (N + 1)
    support = array('I', [0]) * (N + 1)
    energy_all = energy_active = max_visits = 0
    for z, weight in image.items():
        r = land(z)
        mass[r] += weight
        squares[r] += weight ** 2
        cubes[r] += weight ** 3
        support[r] += 1
        energy_all += weight ** 2
        if visits[r]:
            energy_active += weight ** 2
        max_visits = max(max_visits, visits[r])
    for y in order:
        r = R[y]
        mass[r] += mass[y]
        squares[r] += squares[y]
        cubes[r] += cubes[y]
        support[r] += support[y]
    ps = [p for p in range(1, N + 1) if win[p]]
    require(all((count[p] == early[p] + mass[p] for p in ps)), 'exact obligation failed')
    full2 = sum((count[p] ** 2 for p in ps))
    early2 = sum((early[p] ** 2 for p in ps))
    late2 = sum((mass[p] ** 2 for p in ps))
    cross = 2 * sum((early[p] * mass[p] for p in ps))
    incidence = sum((support[p] for p in ps))
    G = sum((squares[p] for p in ps))
    Rmax = max((support[p] for p in ps))
    fine = sum((support[p] * squares[p] for p in ps))
    full3 = sum((count[p] ** 3 for p in ps))
    late3 = sum((mass[p] ** 3 for p in ps))
    G3 = sum((cubes[p] for p in ps))
    fine3 = sum((support[p] ** 2 * cubes[p] for p in ps))
    require(full2 == early2 + late2 + cross, 'exact obligation failed')
    require(late2 <= fine <= Rmax * G <= Rmax * max_visits * energy_active, 'exact obligation failed')
    require(late2 <= energy_active * incidence, 'exact obligation failed')
    require(late3 <= fine3 <= Rmax ** 2 * G3, 'exact obligation failed')
    vals = dict(S2=full2, S2early=early2, S2late=late2, S2cross=cross, Eall=energy_all, Eactive=energy_active, I=incidence, G=G, Rmax=Rmax, dmax=max_visits, fine=fine, schur=Rmax * G, frobenius=energy_active * incidence, S3=full3, S3late=late3, G3=G3, fine3=fine3, schur3=Rmax ** 2 * G3, image_size=len(image), image_max=max(image), image_max_weight=max(image.values()))
    return dict(k=k, multiplier=multiplier, sign=sign, cycles=cycles, exact=vals, exponents={key: round(math.log2(v) / k, 6) for key, v in vals.items() if v})
if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('k', type=int, nargs='+')
    parser.add_argument('--minus', action='store_true')
    args = parser.parse_args()
    for k in args.k:
        print(json.dumps(census(k, sign=-1 if args.minus else 1)), flush=True)
