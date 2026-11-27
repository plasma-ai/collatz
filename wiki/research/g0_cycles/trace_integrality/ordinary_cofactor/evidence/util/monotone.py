"""Exact monotone bound propagation for the integer cofactor return.

This is a finite decision procedure, not a uniform nonreturn theorem.
Only the partial integer maps are used: no rounding of a row is allowed.
"""
from collections import deque
from fractions import Fraction
from pathlib import Path
import json
import math
P = Path(__file__).resolve().parents[1] / 'output'

def ceildiv(a, b):
    return -(-a // b)

class Row:

    def __init__(self, v, m=3, b=1):
        if not (1 <= v <= 3 and (m, b) in [(3, 1), (3, -1), (5, 1)]):
            raise ArithmeticError('Failed obligation: 1 <= v <= 3 and (m, b) in [(3, 1), (3, -1), (5, 1)]')
        self.v, self.m, self.b = (v, m, b)
        self.slope = 8 * m // (1 << v)
        self.parts = []
        for r in range(1, 8):
            n = m * r + b * (r & -r)
            if n % (1 << v) == 0:
                self.parts.append((r, n >> v))
        pairs = [(r + 8 * q, d + self.slope * q) for q in range(2) for r, d in self.parts]
        if not all((a[1] <= b_[1] for a, b_ in zip(pairs, pairs[1:]))):
            raise ArithmeticError('Failed obligation: all((a[1] <= b_[1] for a, b_ in zip(pairs, pairs[1:])))')

    def next_domain(self, lo):
        return min((8 * max(0, ceildiv(lo - r, 8)) + r for r, _ in self.parts))

    def threshold_inverse(self, y):
        return min((8 * max(0, ceildiv(y - d, self.slope)) + r for r, d in self.parts))

    def at(self, z):
        r = z % 8
        if not (r and (self.m * z + self.b * (r & -r)) % (1 << self.v) == 0):
            raise ArithmeticError('Failed obligation: r and (self.m * z + self.b * (r & -r)) % (1 << self.v) == 0')
        return self.m * z + self.b * (r & -r) >> self.v

def setup(K, A, m=3, b=1):
    if not math.gcd(K, A) == 1:
        raise ArithmeticError('Failed obligation: math.gcd(K, A) == 1')
    l, t = divmod(A, K)
    vs = [l + (i * t % K + t >= K) for i in range(K)]
    D = (1 << A) - m ** K
    if not b * D > 0:
        raise ArithmeticError('Failed obligation: b * D > 0')
    R, power = (0, 1)
    for v in vs:
        R = m * R + power
        power <<= v
    base, cur = ([], Fraction(b * R, D))
    for v in vs:
        base.append(cur)
        cur = (m * cur + b) / (1 << v)
    if not (cur == base[0] and all((z > 0 for z in base))):
        raise ArithmeticError('Failed obligation: cur == base[0] and all((z > 0 for z in base))')
    lo = [ceildiv(z.numerator, z.denominator) for z in base]
    hi = [4 * z.numerator // z.denominator for z in base]
    return (vs, lo, hi)

def solve(K, A, m=3, b=1, record=False):
    vs, lo, hi = setup(K, A, m, b)
    initial = [lo[:], hi[:]]
    rows = [Row(v, m, b) for v in vs]
    queue = deque(range(K))
    queued = set(range(K))
    updates = 0
    visits = 0
    proof = []
    last = None

    def raise_bound(i, value, reason):
        nonlocal updates, last
        if value <= lo[i]:
            return
        last = [i, lo[i], value, reason]
        if record:
            proof.append(last)
        lo[i] = value
        updates += 1
        for j in [i, (i - 1) % K]:
            if j not in queued:
                queued.add(j)
                queue.append(j)
    while queue:
        i = queue.popleft()
        queued.remove(i)
        j = (i + 1) % K
        visits += 1
        raise_bound(i, rows[i].next_domain(lo[i]), 'domain')
        raise_bound(j, rows[i].at(lo[i]), ['forward', i])
        raise_bound(i, rows[i].threshold_inverse(lo[j]), ['backward', j])
        if lo[i] > hi[i] or lo[j] > hi[j]:
            failed = i if lo[i] > hi[i] else j
            return dict(K=K, A=A, m=m, b=b, outcome='empty', initial_interval=[initial[0][0], initial[1][0]], updates=updates, visits=visits, failed=[failed, lo[failed], hi[failed]], last=last, proof=proof)
    if not all((rows[i].at(lo[i]) == lo[(i + 1) % K] for i in range(K))):
        raise ArithmeticError('Failed obligation: all((rows[i].at(lo[i]) == lo[(i + 1) % K] for i in range(K)))')
    hs = [(z & -z).bit_length() - 1 for z in lo]
    xs = [z >> h for z, h in zip(lo, hs)]
    es = [v - hs[i] + hs[(i + 1) % K] for i, v in enumerate(vs)]
    if not min(es) >= 1:
        raise ArithmeticError('Failed obligation: min(es) >= 1')
    if not all((m * xs[i] + b == (1 << es[i]) * xs[(i + 1) % K] for i in range(K))):
        raise ArithmeticError('Failed obligation: all((m * xs[i] + b == (1 << es[i]) * xs[(i + 1) % K] for i in range(K)))')
    return dict(K=K, A=A, m=m, b=b, outcome='cycle', initial_interval=[initial[0][0], initial[1][0]], updates=updates, visits=visits, lifts=lo, states=xs, word=es, proof=proof)

def completed_fixed(K, A):
    vs, lo, hi = setup(K, A)
    hits = []
    for z0 in range(lo[0], hi[0] + 1):
        z = z0
        bad = []
        for i, v in enumerate(vs):
            r = z % 8
            f = r & -r
            n = 3 * z + f
            if not r or n % (1 << v):
                bad.append([i, z, v, 'height' if not r else 'division'])
            z = n >> v
        if z == z0:
            hits.append(dict(start=z0, bad=bad))
    return hits
if __name__ == '__main__':
    previous = json.loads((P / 'unit_carry.json').read_text())
    rows = []
    for old in previous['rows']:
        r = solve(old['K'], old['A'])
        if not r['outcome'] == 'empty':
            raise ArithmeticError("Failed obligation: r['outcome'] == 'empty'")
        rows.append(r)
    print('ordinary cells complete', len(rows), flush=True)
    controls = [solve(1, 2), solve(2, 3, 3, -1), solve(7, 11, 3, -1), solve(2, 5, 5, 1), solve(3, 7, 5, 1)]
    if not [set(r['states']) for r in controls] == [{1}, {5, 7}, {17, 25, 37, 55, 41, 61, 91}, {1, 3}, {17, 27, 43}]:
        raise ArithmeticError("Failed obligation: [set(r['states']) for r in controls] == [{1}, {5, 7}, {17, 25, 37, 55, 41, 61, 91}, {1, 3}, {17, 27, 43}]")
    z = 52
    second = []
    for v in setup(3, 7, 5, 1)[0]:
        second.append(z)
        z = Row(v, 5, 1).at(z)
    if not (z == second[0] and {n // (n & -n) for n in second} == {13, 33, 83}):
        raise ArithmeticError('Failed obligation: z == second[0] and {n // (n & -n) for n in second} == {13, 33, 83}')
    completion = []
    for old in previous['rows']:
        if old['K'] > 12:
            continue
        hits = completed_fixed(old['K'], old['A'])
        if hits:
            completion.append(dict(K=old['K'], A=old['A'], hits=hits))
    if not (completion and all((h['bad'] for r in completion for h in r['hits']))):
        raise ArithmeticError("Failed obligation: completion and all((h['bad'] for r in completion for h in r['hits']))")
    out = dict(rows=rows, controls=controls, second_control_lifts=second, rounded_completion=completion, certificate=solve(17, 27, record=True))
    (P / 'monotone.json').write_text(json.dumps(out, indent=2) + '\n')
    print('cells', len(rows), 'updates', sum((r['updates'] for r in rows)), 'visits', sum((r['visits'] for r in rows)))
    print('large cell', [r for r in rows if r['K'] > 80])
    print('controls', [(r['m'], r['b'], r['states']) for r in controls])
    print('rounded completion first', completion[0])
    print('largest update count', max(rows, key=lambda r: r['updates']))
