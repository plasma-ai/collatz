"""Exact sign fixtures, bounded challenge, and native forcing controls."""
from pathlib import Path
import json
from bit_transport import cap, rational_cycle, trajectory
from boundary_test import data

def native_bits(a, c, e, values):
    depth = max(values).bit_length() + max(e) + a.bit_length() + abs(c).bit_length() + 2
    bits = []
    carries = []
    h = [0] * len(e)
    for j in range(depth):
        bj = []
        hj = []
        for i, v in enumerate(e):
            low = sum((bits[j - shift][i] for shift in range(1, a.bit_length()) if a >> shift & 1 and j >= shift))
            target = bits[j - v][(i + 1) % len(e)] if j >= v else 0
            q = low + h[i] + (c if j == 0 else 0) - target
            b = q % 2
            carry = (q + b) // 2
            if not b == values[i] >> j & 1:
                raise AssertionError('Failed obligation: b == values[i] >> j & 1')
            bj.append(b)
            hj.append(carry)
        bits.append(bj)
        carries.append(hj)
        h = hj
    if not (not any(h) and all((not any(row) for row in bits[-max(e):]))):
        raise AssertionError('Failed obligation: not any(h) and all((not any(row) for row in bits[-max(e):]))')
    return depth

def main():
    report = {}
    survivors = []
    for seed, k, endpoint in [(27, 37, 23), (31, 35, 23), (41, 37, 35), (47, 35, 35), (63, 34, 61), (71, 32, 61), (73, 37, 61)]:
        e, values, end = trajectory(3, 1, seed, k)
        c, d = data(e)
        Q = 1 << sum(e) + 1
        r = c * pow(d, -1, Q) % Q
        if not (cap(e) and d > 0 and (end == endpoint) and (r == seed)):
            raise AssertionError('Failed obligation: cap(e) and d > 0 and (end == endpoint) and (r == seed)')
        delta = (c - d * r) // Q
        if not (c - d * r == Q * delta and delta == (end - seed) // 2 < 0):
            raise AssertionError('Failed obligation: c - d * r == Q * delta and delta == (end - seed) // 2 < 0')
        survivors.append(dict(seed=seed, K=k, E=sum(e), end=end, Delta=delta))
    report['survivors'] = survivors
    e, _, end = trajectory(3, 1, 257, 17)
    if not (sum(e) == 27 and end == 263 and (not cap(e))):
        raise AssertionError('Failed obligation: sum(e) == 27 and end == 263 and (not cap(e))')
    e, _, end = trajectory(3, 1, 7, 3)
    if not (sum(e) == 4 and end == 13):
        raise AssertionError('Failed obligation: sum(e) == 4 and end == 13')
    controls = []
    for a, c, seed in [(3, 1, 1), (3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17), (3, 5, 19), (3, 5, 23), (3, 5, 187), (3, 59, 217)]:
        e, values, end = trajectory(a, c, seed)
        if not end == seed:
            raise AssertionError('Failed obligation: end == seed')
        if seed != 1:
            if not all((3 <= v for v in values)):
                raise AssertionError('Failed obligation: all((3 <= v for v in values))')
        fixed = rational_cycle(e, a, c)
        if not fixed == values:
            raise AssertionError('Failed obligation: fixed == values')
        if not all((a * n + c == (1 << v) * values[(i + 1) % len(values)] for i, (n, v) in enumerate(zip(values, e)))):
            raise AssertionError('Failed obligation: all((a * n + c == (1 << v) * values[(i + 1) % len(values)] for i, (n, v) in enumerate(zip(values, e))))')
        depth = native_bits(a, c, e, values)
        controls.append(dict(a=a, c=c, seed=seed, K=len(e), E=sum(e), bits_checked=depth, floor_remainders=[0] * len(e)))
    report['native_controls'] = controls
    failures = []
    uncapped = 0
    max_steps = 0
    limit = 100001
    for seed in range(3, limit + 1, 2):
        y = seed
        S = [0]
        power3 = 1
        while y != 1:
            z = 3 * y + 1
            v = (z & -z).bit_length() - 1
            y = z >> v
            S.append(S[-1] + v)
            power3 *= 3
            k = len(S) - 1
            total = S[-1]
            if not k < 10000:
                raise AssertionError('Failed obligation: k < 10000')
            if y >= seed and 1 << total > power3:
                uncapped += 1
                if all((s * k <= total * j + k - 1 for j, s in enumerate(S))):
                    failures.append(dict(seed=seed, K=k, E=total, end=y))
        max_steps = max(max_steps, len(S) - 1)
    if not (not failures and uncapped > 0):
        raise AssertionError('Failed obligation: not failures and uncapped > 0')
    report['exact_seed_scan'] = dict(limit=limit, seeds=(limit - 1) // 2, max_steps=max_steps, uncapped_nondecreasing_positive_gap=uncapped, cap_failures=failures)
    Path(__file__).with_suffix('.json').write_text(json.dumps(report, indent=2) + '\n')
    print(report)
if __name__ == '__main__':
    main()
