"""Independent small exact renewal check and guarded excursion first tests.

Universal statements are proved on the owning claim pages. This program checks finite native
objects, complete small maps, and the stated parametric examples only.
"""
import itertools
import json
import math
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent / 'output'
ROOT.mkdir(exist_ok=True)

def step(x, a=3, c=1):
    return (a * x + c) // 2 if x & 1 else x // 2

def trace(x, a=3, c=1, cap=None):
    result = []
    seen = set()
    while x not in seen and (cap is None or x < cap):
        result.append(x)
        seen.add(x)
        x = step(x, a, c)
    return (result, x)

def small(a, c, n):
    d = [0] * (a * n // 2 + 2)
    h = [0] * (n + 1)
    first = {}
    for x in range(1, n):
        path, terminal = trace(x, a, c, cap=n)
        path.append(terminal)
        old = x
        for t, v in enumerate(path[1:], 1):
            if v > old:
                if v >= len(d):
                    raise AssertionError((a, c, x, v))
                d[v] = max(d[v], t)
                for y in range(old + 1, min(v, n) + 1):
                    h[y] = max(h[y], t)
                old = v
        local, _ = trace(x, a, c, cap=x + 1)
        v = step(local[-1], a, c)
        if v > x:
            first[x] = (v, len(local))
    h2 = [0] * (n + 1)
    for r, (y, ell) in first.items():
        for cutoff in range(r + 1, min(y, n) + 1):
            h2[cutoff] = max(h2[cutoff], d[r] + ell)
    if not h == h2:
        raise ValueError('failed exact obligation: h == h2')
    if (a, c) == (3, 1):
        if not all((d[r] == 1 for r in range(2, n) if r % 9 in (2, 5))):
            raise ValueError('failed exact obligation: all((d[r] == 1 for r in range(2, n) if r % 9 in (2, 5)))')
        if not all((d[r] == 0 for r in range(1, n) if r % 3 != 2)):
            raise ValueError('failed exact obligation: all((d[r] == 0 for r in range(1, n) if r % 3 != 2))')
    return dict(a=a, c=c, n=n, max_H=max(h), checked_cutoffs=n - 1, first_record_edges=len(first))

def guard_word(e, k):
    A = 3 ** k
    M = 2 ** (e + k)
    B = 2 ** e * (3 ** k - 2 ** k)
    if not (M < A and 2 * A < 3 * M):
        raise ValueError('failed exact obligation: M < A and 2 * A < 3 * M')
    preA = 3 ** (k - 1)
    preM = 2 ** (e + k - 1)
    preB = 2 ** e * (3 ** (k - 1) - 2 ** (k - 1))
    lower = (preB + preM - preA - 1) // (preM - preA)
    return (A, B, M, lower)

def certificate(blocks, record_type=True):
    A, B, M = (1, 0, 1)
    lower = 1
    for e, k in blocks:
        a, b, m, lo = guard_word(e, k)
        lower = max(lower, lo)
        A, B, M = (a * A, a * B + b * M, m * M)
    x = -B * pow(A, -1, M) % M
    if x < lower:
        x += (lower - x + M - 1) // M * M
    if record_type:
        while x % 3 != 2:
            x += M
    start = x
    total = 0
    records = [x]
    for e, k in blocks:
        old = x
        for t in range(e + k):
            if not x & 1 == (t >= e):
                raise ValueError('failed exact obligation: x & 1 == (t >= e)')
            x = step(x)
            total += 1
            if t + 1 < e + k:
                if not x <= old:
                    raise ValueError('failed exact obligation: x <= old')
        if not (x > old and x % 3 == 2):
            raise ValueError('failed exact obligation: x > old and x % 3 == 2')
        records.append(x)
    if not M * x == A * start + B:
        raise ValueError('failed exact obligation: M * x == A * start + B')
    if not len(set(records)) == len(records):
        raise ValueError('failed exact obligation: len(set(records)) == len(records)')
    return dict(blocks=blocks, source=start, endpoint=x, length=total, source_bits=start.bit_length(), records=records, logsource_per_step=math.log2(start) / total, endpoint_mod9=x % 9)

def main():
    rows = [small(a, c, 512) for a, c in ((3, 1), (3, -1), (5, 1))]
    native = []
    for x, t, R, prev in ((2754, 77, 4616, 3644), (10507503, 233, 7604364104, 7121050604)):
        path = []
        v = x
        for _ in range(t + 1):
            path.append(v)
            v = step(v)
        if not (path[-1] == R and max(path[:-1]) == prev):
            raise ValueError('failed exact obligation: path[-1] == R and max(path[:-1]) == prev')
        if not len(set(path)) == len(path):
            raise ValueError('failed exact obligation: len(set(path)) == len(path)')
        native.append(dict(source=x, time=t, record=R, previous=prev, record_ratio=t / math.log2(R), cutoff=prev + 1, cutoff_ratio=t / math.log2(prev + 1)))
    odd = []
    for k in (12, 41, 53, 306, 665):
        path = [3 ** i * 2 ** (k - i) - 1 for i in range(k + 1)]
        if not all((step(x) == y and x < y for x, y in zip(path, path[1:]))):
            raise ValueError('failed exact obligation: all((step(x) == y and x < y for x, y in zip(path, path[1:])))')
        bill = sum((math.log2(x) for x in path[:-1]))
        odd.append(dict(k=k, actual_time=k, log_endpoint=math.log2(path[-1]), proposed_log_bill=bill, bill_to_log_endpoint=bill / math.log2(path[-1])))
    bases = ((7, 12), (31, 53), (389, 665))
    repeated = []
    for pair in bases:
        for j in (2, 3, 4):
            row = certificate([pair] * j)
            a, b, m, _ = guard_word(*pair)
            z = (a - m) * row['source'] + b
            if not (z > 0 and z % m ** j == 0):
                raise ValueError('failed exact obligation: z > 0 and z % m ** j == 0')
            if not (a - m) * row['source'] >= m ** j - b:
                raise ValueError("failed exact obligation: (a - m) * row['source'] >= m ** j - b")
            if not (all(((e + k) * 2 > math.log2(row['source']) - 2 for e, k in [pair])) if j == 2 else True):
                raise ValueError("failed exact obligation: all(((e + k) * 2 > math.log2(row['source']) - 2 for e, k in [pair])) if j == 2 else True")
            repeated.append(row)
    mixed = []
    for length in range(1, 5):
        best = None
        for word in itertools.product(bases, repeat=length):
            row = certificate(word)
            if best is None or row['logsource_per_step'] < best['logsource_per_step']:
                best = row
        mixed.append(best)
    e, k = bases[-1]
    r = 2 ** e * (2 ** k - 1)
    if not r % 9 == 2:
        raise ValueError('failed exact obligation: r % 9 == 2')
    predecessor = (2 * r - 1) // 3
    if not (predecessor % 3 != 2 and 2 * predecessor > r):
        raise ValueError('failed exact obligation: predecessor % 3 != 2 and 2 * predecessor > r')
    deep_slow = []
    for e, k in bases:
        length = e + k
        j = max(2, length // 10)
        mod = 3 ** j
        u = (2 ** e - 1) * pow(2 ** length, -1, mod) % mod
        if u % 2 == 0:
            u += mod
        root = 2 ** e * (2 ** k * u - 1)
        if root <= 0:
            u += 2 * mod
            root = 2 ** e * (2 ** k * u - 1)
        if not ((root + 1) % mod == 0 and root % 9 == 8):
            raise ValueError('failed exact obligation: (root + 1) % mod == 0 and root % 9 == 8')
        source = 2 ** j * ((root + 1) // mod) - 1
        x = source
        seen = {x}
        for _ in range(j):
            if not x & 1:
                raise ValueError('failed exact obligation: x & 1')
            x = step(x)
            if not x not in seen:
                raise ValueError('failed exact obligation: x not in seen')
            seen.add(x)
        if not x == root:
            raise ValueError('failed exact obligation: x == root')
        for t in range(length):
            if not x & 1 == (t >= e):
                raise ValueError('failed exact obligation: x & 1 == (t >= e)')
            x = step(x)
            if not x not in seen:
                raise ValueError('failed exact obligation: x not in seen')
            seen.add(x)
            if t + 1 < length:
                if not x <= root:
                    raise ValueError('failed exact obligation: x <= root')
        if not x > root:
            raise ValueError('failed exact obligation: x > root')
        deep_slow.append(dict(e=e, k=k, incoming_length=j, outgoing_length=length, source=source, root=root, endpoint=x, u=u, log_root=math.log2(root), outgoing_to_log_root=length / math.log2(root)))
    result = dict(small_exact=rows, record_witnesses=native, odd_run_overpayment=odd, repeated_certificates=repeated, mixed_minimum_ratio=mixed, shallow_665=dict(source=r, depth=1, delay=1054, endpoint=3 ** 665 - 1), deep_then_slow=deep_slow)
    (ROOT / 'clock_audit.json').write_text(json.dumps(result, indent=2) + '\n')
    for key in ('small_exact', 'record_witnesses', 'odd_run_overpayment'):
        print(key, json.dumps(result[key]))
    print('repeated', [(r['blocks'][0], len(r['blocks']), r['source_bits'], r['length']) for r in repeated])
    print('mixed', [(len(r['blocks']), r['blocks'], r['source_bits'], r['length'], r['logsource_per_step']) for r in mixed])
    print('shallow_665', {'depth': 1, 'delay': 1054, 'source_bits': r.bit_length()})
    print('deep_then_slow', [(row['incoming_length'], row['outgoing_length'], row['log_root']) for row in deep_slow])
if __name__ == '__main__':
    main()
