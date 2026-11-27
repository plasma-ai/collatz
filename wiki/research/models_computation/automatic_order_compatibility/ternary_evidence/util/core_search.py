"""Exact literal-block cores and finite synthesis with their carry features.

All synthesis uses rational linear
arithmetic; its conclusions are about the listed basis and finite edges.
"""
from fractions import Fraction
from itertools import product
from math import gcd
import json
import sys
import time
import z3

def block(word, q=3, offset=1):
    a, b, c = (1, 1, 0)
    for bit in word:
        if bit:
            a, c = (q * a, q * c + offset * b)
        b *= 2
    return (a, b, c)

def iterate(n, word, q=3, offset=1):
    for bit in word:
        if n <= 1 or n % 2 != bit:
            return None
        n = (q * n + offset) // 2 if bit else n // 2
    return n

def valuation_core(x, q=3):
    if not x > 0:
        raise ValueError('Failed exact obligation: x > 0')
    b = 0
    while x % q == 0:
        x //= q
        b += 1
    return (b, x)

def features(n, centres):
    if n == 1:
        return [0] * (1 + 5 * len(centres))
    ans = [n]
    for a, c in centres:
        x = a * n + c
        b, u = valuation_core(x)
        r = 2 ** b * u
        ans.extend((u, x - u, r, x - r, b))
    return ans

def get_centres(depth):
    centres = {(1, 1), (1, 10), (11, 29), (11, 38)}
    for length in range(1, depth + 1):
        for word in product((0, 1), repeat=length):
            a, b, c = block(word)
            if a > b:
                g = gcd(a - b, c)
                centres.add(((a - b) // g, c // g))
    return sorted(centres)

def check_identities():
    count = 0
    for length in range(1, 9):
        for word in product((0, 1), repeat=length):
            a, b, c = block(word)
            r = -c * pow(a, -1, b) % b
            for t in (1, 2, 7):
                n = r + b * t
                y = iterate(n, word)
                if not y == (a * n + c) // b:
                    raise ValueError('Failed exact obligation: y == (a * n + c) // b')
                dx, dy = ((a - b) * n + c, (a - b) * y + c)
                if not b * dy == a * dx:
                    raise ValueError('Failed exact obligation: b * dy == a * dx')
                if dx:
                    _, u = valuation_core(abs(dx))
                    _, v = valuation_core(abs(dy))
                    if not u == b * v:
                        raise ValueError('Failed exact obligation: u == b * v')
                count += 1
    recharge = []
    for n in range(2, 10000):
        v, u = valuation_core(n + 1)
        r = 2 ** v * u
        y = (3 * n + 1) // 2 if n % 2 else n // 2
        vy, uy = valuation_core(y + 1)
        ry = 2 ** vy * uy
        if n % 2:
            if not r == ry:
                raise ValueError('Failed exact obligation: r == ry')
        else:
            if not (ry > r) == (v >= 2):
                raise ValueError('Failed exact obligation: (ry > r) == (v >= 2)')
            if not (ry == r) == (n == 2):
                raise ValueError('Failed exact obligation: (ry == r) == (n == 2)')
            if ry > r and len(recharge) < 8:
                recharge.append([n, y, r, ry, v])
    return {'block_checks': count, 'rho_edge_checks': 9998, 'first_recharges': recharge}

def synthesize(depth, kind, limit, q=3, offset=1, modbits=0):
    centres = get_centres(depth)
    base_dim = 2 + 5 * len(centres)
    modulus = 2 ** modbits
    dim = base_dim * modulus
    w = [z3.Real(f'w{i}') for i in range(dim)]
    solver = z3.SolverFor('QF_LRA')
    solver.set(timeout=15000)
    solver.add(*[x >= 0 for x in w])
    fv = {}

    def phi(n):
        if n not in fv:
            base = [int(n != 1)] + features(n, centres)
            fv[n] = base
        return fv[n]

    def edge(n):
        y = (q * n + offset) // 2 if n % 2 else n // 2
        row = {}
        for i, value in enumerate(phi(n)):
            if value:
                j = n % modulus * base_dim + i
                row[j] = value
        for i, value in enumerate(phi(y)):
            if value:
                j = y % modulus * base_dim + i
                row[j] = row.get(j, 0) - value
        return {j: a for j, a in row.items() if a}
    edges = set()

    def add(n):
        edges.add(n)
        row = edge(n)
        solver.add(sum((w[j] * a for j, a in row.items())) >= int(n % 2 == kind))
    for n in range(2, 33):
        if n % 3:
            add(n)
    records = []
    start = time.monotonic()
    for iteration in range(100):
        status = solver.check()
        rec = {'iteration': iteration, 'status': str(status), 'edges': sorted(edges)}
        records.append(rec)
        if status != z3.sat:
            if status == z3.unknown:
                rec['reason'] = solver.reason_unknown()
            break
        model = solver.model()
        weights = [Fraction(str(model.eval(x, model_completion=True))) for x in w]
        rec['nonzero_weights'] = {str(i): str(x) for i, x in enumerate(weights) if x}
        bad = []
        for n in range(2, limit + 1):
            if n % 3 and sum((a * weights[j] for j, a in edge(n).items())) < int(n % 2 == kind):
                bad.append(n)
                if len(bad) >= 8:
                    break
        rec['new_failures'] = bad
        if not bad:
            rec['scope'] = 'finite survivor; no all-input cone certificate'
            break
        for n in bad:
            add(n)
        if time.monotonic() - start >= 45:
            rec['stopped'] = 'explicit time cap'
            break
    return {'centres': centres, 'basis': ['1', 'n', 'core', 'x-core', 'rho', 'x-rho', 'v3'], 'dimension': dim, 'kind': kind, 'limit': limit, 'q': q, 'offset': offset, 'modulus': modulus, 'base_dimension': base_dim, 'records': records, 'seconds': time.monotonic() - start}
if __name__ == '__main__':
    if len(sys.argv) == 1:
        result = check_identities()
    else:
        result = synthesize(*map(int, sys.argv[1:]))
    print(json.dumps(result, indent=2))
