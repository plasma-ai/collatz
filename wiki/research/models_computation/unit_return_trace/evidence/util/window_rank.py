"""Exact finite-window obstruction for a monotone binary-digit potential.

Ranks are certified by elimination over a prime field; the upper bound is
the binary de Bruijn cycle-space dimension with the all-zero edge removed.
No optimization tolerance is used.
"""
from io_paths import ASSETS, OUT, require
import json
from pathlib import Path
PRIME = 1000003

def cyclic_feature(a, N, h):
    mask = (1 << h) - 1
    word = a | a << N
    f = [0] * (1 << h)
    for i in range(N):
        f[word >> i & mask] += 1
    f[0] = 0
    return f

def finite_feature(n, h):
    word = n << h - 1
    mask = (1 << h) - 1
    f = [0] * (1 << h)
    while word:
        f[word & mask] += 1
        word >>= 1
    f[0] = 0
    return f
certificate = json.loads((ASSETS / 'window_rows.json').read_text())
require([v['h'] for v in certificate] == list(range(1, 11)), "[v['h'] for v in certificate] == list(range(1, 11))")
require(all((PRIME % k for k in range(2, 1001))), 'all((PRIME % k for k in range(2, 1001)))')
rows = []
for h in range(1, 11):
    N = 2 * h + 1
    M = (1 << N) - 1
    target = 1 << h - 1
    basis = {}
    witness = []
    processed = 0
    for a in certificate[h - 1]['witness_words']:
        require(1 <= a < M, '1 <= a < M')
        b = 3 * a % M
        fa, fb = (cyclic_feature(a, N, h), cyclic_feature(b, N, h))
        row = [(v - u) % PRIME for u, v in zip(fa, fb)][1:]
        for pivot, brow in sorted(basis.items()):
            coeff = row[pivot]
            if coeff:
                row = [(x - coeff * y) % PRIME for x, y in zip(row, brow)]
        p = next((i for i, v in enumerate(row) if v), None)
        if p is not None:
            inv = pow(row[p], -1, PRIME)
            basis[p] = [x * inv % PRIME for x in row]
            witness.append(a)
        processed = a
        if len(basis) == target:
            break
    require(len(basis) == target, (h, len(basis), target))
    repeat_checks = 0
    for a in witness[:12]:
        while a % 2 == 0:
            a = a >> 1 | (a & 1) << N - 1
        b = 3 * a % M
        slope = [v - u for u, v in zip(cyclic_feature(a, N, h), cyclic_feature(b, N, h))]
        previous = None
        for k in (4, 5, 6):
            n = a * ((1 << N * k) - 1) // M
            require(n % 2 == 1, 'n % 2 == 1')
            delta = [v - u for u, v in zip(finite_feature(n, h), finite_feature(3 * n + 1, h))]
            if previous is not None:
                require([v - u for u, v in zip(previous, delta)] == slope, '[v - u for u, v in zip(previous, delta)] == slope')
            previous = delta
            repeat_checks += 1
    out = dict(h=h, N=N, prime=PRIME, rank=len(basis), target=target, processed=processed, witness_words=witness, repeat_checks=repeat_checks)
    rows.append(out)
    print(json.dumps({k: v for k, v in out.items() if k != 'witness_words'}), flush=True)
(OUT / 'window_rank.json').write_text(json.dumps(rows, indent=2))
