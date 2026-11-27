"""Exact finite-distance and ternary-preload first tests.

Rebuild the nine declared complete seed unions. Record both the distance
from the least reaching seed and the shortest distance from any seed.
No cutoff expansion and no assumption of uniform finite closure.
"""
from collections import deque
from fractions import Fraction
from pathlib import Path
import json


def need(ok, msg):
    if not ok:
        raise ArithmeticError(msg)


def val(n, p=2):
    need(n != 0, 'nonzero valuation')
    n = abs(n)
    if p == 2:
        return (n & -n).bit_length() - 1
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k


def order(d):
    y, k = 2 % d, 1
    while y != 1:
        y, k = 2 * y % d, k + 1
    return k


def step(y, d):
    num = 3*y + d
    e = val(num)
    return num >> e, e


def inspect(d):
    h = order(d)
    seeds = list(range(1, (d-1)//3 + 1, 2))
    first = {v: (d-3*v) >> val(d-3*v) for v in seeds}
    least = {}
    for v in seeds:
        y, dist = first[v], 1
        while y not in least:
            need(len(least) < 5000000, 'cap is inconclusive')
            least[y] = (v, dist)
            y, _ = step(y, d)
            dist += 1
    need(all(step(y, d)[0] in least for y in least), 'complete union closure')
    shortest = {}
    queue = deque()
    for v in seeds:
        y = first[v]
        if y not in shortest:
            shortest[y] = (v, 1)
            queue.append(y)
    while queue:
        y = queue.popleft()
        out, _ = step(y, d)
        if out not in shortest:
            v, dist = shortest[y]
            shortest[out] = (v, dist+1)
            queue.append(out)
    need(shortest.keys() == least.keys(), 'same complete union by two traversals')
    events = []
    for y in sorted(least):
        out, e = step(y, d)
        if e <= h:
            continue
        v, dist = least[y]
        z, path, letters = v, [v], []
        for _ in range(dist+1):
            num = 3*z - d
            ell = val(num)
            z = num // (1 << ell)
            path.append(z)
            letters.append(ell)
        need(path[-2] == -y and z == -out and letters[-1] == e,
             'least-seed path exact')
        # Growth bound: from the positive seed, magnitudes satisfy
        # y_j/d+1 < (3/2)^j. Terminal event therefore requires this.
        need(Fraction(3,2)**dist > Fraction((1 << e) + 2*d, 3*d),
             'exact time-of-flight lower bound')
        events.append(dict(Y=y, valuation=e, output=out,
                           least_seed=v, least_distance=dist,
                           shortest_seed=shortest[y][0],
                           shortest_distance=shortest[y][1],
                           letters=letters, path=path,
                           incoming_ternary_preload=v % 3 != 0))
    gamma = max(step(y, d)[1] for y in least)
    return dict(d=d, order=h, vertices=len(least), Gamma=gamma,
                above_order=len(events), U2_failures=sum(e['valuation'] >= 2*h+2 for e in events),
                events=events)


def logarithm2_3power(target, k):
    """2 generates the units modulo 3^k; lift its exact discrete log."""
    modulus, period = 3, 2
    a = 0 if target % 3 == 1 else 1
    for _ in range(1, k):
        modulus *= 3
        hits = [a + j*period for j in range(3)
                if pow(2, a+j*period, modulus) == target % modulus]
        need(len(hits) == 1, 'unique ternary log lift')
        a = hits[0]
        period *= 3
    return a, period


def preload(d, seed, j, tail):
    need(d % 3 != 0 and seed % 3 != 0, 'unit seed')
    modulus = 3**(j+1)
    a, period = logarithm2_3power((-d * pow(seed, -1, modulus)) % modulus, j+1)
    if a == 0:
        a += period
    # Choose the incoming valuation to be exactly j, not merely at least j.
    while (pow(2, a, 3*modulus)*seed+d) % (3*modulus) == 0:
        a += period
    V = ((1 << a)*seed+d)//3
    need(V % 2 == 1 and val(V, 3) == j, 'odd incoming ternary spacing')
    need((3*V-d) == (1 << a)*seed and val(3*V-d) == a, 'literal predecessor')
    letters = [a] + tail
    A, N = sum(letters), len(letters)
    return dict(d=d, seed=seed, J=j, a=a,
                V_bits=V.bit_length(), A=A, N=N,
                entry_size=V < (1 << (A-N)))


def main():
    rows = [inspect(d) for d in (5,19,31,127,3949,4933,5461,8191,26777)]
    r127 = next(r for r in rows if r['d'] == 127)
    ev = next(e for e in r127['events'] if e['valuation'] == 10)
    preloads = [preload(127, ev['least_seed'], j, ev['letters']) for j in range(1,9)]
    need(all(p['entry_size'] for p in preloads), 'preload retains entry size on exact control')
    out = dict(rows=rows, preloads=preloads,
               scope='Complete nine finite seed unions, plus finite exact tests of the written ternary-preload lemma.')
    return out
