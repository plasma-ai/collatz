"""Full phase-matched carry automata and small-degree GF(2) invariants.

States retain the last e_(i-1) bits at phase i and the carry at that phase.
Every state, not sampled trajectories, enters each invariant constraint.
"""
from itertools import combinations
from pathlib import Path
import json

def machine(e):
    k = len(e)
    lengths = [e[(i - 1) % k] for i in range(k)]
    offsets = []
    n = 0
    for length in lengths:
        offsets.append(n)
        n += length
    carryoff = n
    n += k

    def pack(buf, h):
        return sum((x << o for x, o in zip(buf, offsets))) + sum((x << carryoff + i for i, x in enumerate(h)))

    def step(state, forcing=0):
        buf = [state >> o & (1 << l) - 1 for o, l in zip(offsets, lengths)]
        h = [state >> carryoff + i & 1 for i in range(k)]
        nb, nh = ([], [])
        for i, exponent in enumerate(e):
            target = buf[(i + 1) % k] >> exponent - 1 & 1
            q = (buf[i] & 1) + h[i] + forcing - target
            b = q % 2
            ch = (q + b) // 2
            if not ch in [0, 1]:
                raise AssertionError('Failed obligation: ch in [0, 1]')
            nb.append((buf[i] << 1 | b) & (1 << lengths[i]) - 1)
            nh.append(ch)
        return pack(nb, nh)
    initial = step(0, 1)
    transition = [step(s) for s in range(1 << n)]
    return (n, initial, transition)

def features(state, monomials):
    result = 0
    for j, mask in enumerate(monomials):
        if state & mask == mask:
            result |= 1 << j
    return result

def independent_constraint(row, rhs, basis):
    while row:
        p = row.bit_length() - 1
        if p not in basis:
            basis[p] = (row, rhs)
            return True
        r, b = basis[p]
        row ^= r
        rhs ^= b
    return rhs == 0

def test_degree(n, initial, transition, degree):
    monomials = [sum((1 << i for i in support)) for d in range(degree + 1) for support in combinations(range(n), d)]
    phi = [features(s, monomials) for s in range(1 << n)]
    basis = {}
    for s, t in enumerate(transition):
        if not independent_constraint(phi[s] ^ phi[t], 0, basis):
            raise AssertionError('Failed obligation: independent_constraint(phi[s] ^ phi[t], 0, basis)')
    rank = len(basis)
    if not independent_constraint(phi[0], 0, basis):
        raise AssertionError('Failed obligation: independent_constraint(phi[0], 0, basis)')
    possible = independent_constraint(phi[initial], 1, basis)
    result = dict(degree=degree, features=len(monomials), transition_rank=rank, separates=possible)
    if possible:
        solution = 0
        for p, (row, rhs) in sorted(basis.items()):
            bit = rhs ^ (row & solution).bit_count() % 2
            solution |= bit << p
        if not (phi[0] & solution).bit_count() % 2 == 0:
            raise AssertionError('Failed obligation: (phi[0] & solution).bit_count() % 2 == 0')
        if not (phi[initial] & solution).bit_count() % 2 == 1:
            raise AssertionError('Failed obligation: (phi[initial] & solution).bit_count() % 2 == 1')
        if not all((((phi[s] ^ phi[t]) & solution).bit_count() % 2 == 0 for s, t in enumerate(transition))):
            raise AssertionError('Failed obligation: all((((phi[s] ^ phi[t]) & solution).bit_count() % 2 == 0 for s, t in enumerate(transition)))')
        result['monomial_masks'] = [m for j, m in enumerate(monomials) if solution >> j & 1]
    return result

def run(e):
    n, initial, t = machine(e)
    reverse = [[] for _ in t]
    for s, z in enumerate(t):
        reverse[z].append(s)
    basin = {0}
    queue = [0]
    for s in queue:
        for z in reverse[s]:
            if z not in basin:
                basin.add(z)
                queue.append(z)
    seen = {}
    s = initial
    while s not in seen:
        seen[s] = len(seen)
        s = t[s]
    tests = []
    for d in range(1, n + 1):
        result = test_degree(n, initial, t, d)
        tests.append(result)
        if result['separates']:
            break
    return dict(word=list(e), state_bits=n, states=len(t), zero_basin=len(basin), initial=initial, initial_in_zero_basin=initial in basin, preperiod=seen[s], period=len(seen) - seen[s], tests=tests)

def main():
    report = []
    for word in [(2,), (1, 1, 3), (1, 1, 1, 4), (1, 2, 1, 3)]:
        row = run(word)
        report.append(row)
        print({**row, 'tests': [{key: value for key, value in test.items() if key != 'monomial_masks'} for test in row['tests']]}, flush=True)
    Path(__file__).with_suffix('.json').write_text(json.dumps(report, indent=2) + '\n')
if __name__ == '__main__':
    main()
