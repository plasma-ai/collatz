"""Actual smooth checkpoints: finite tests, never a convergence oracle.

A step cap is reported as unresolved, not as a basin or a counterexample.
All arithmetic is integral and the original threshold is kept separately.
"""
import json
from smooth_siblings import step

def address(x):
    z = x + 3
    L = K = 0
    while z % 2 == 0:
        L += 1
        z //= 2
    while z % 3 == 0:
        K += 1
        z //= 3
    return (L, K, 2 * L + 3 * K) if z == 1 else None

def first_return(n, cap=100000):
    x = n
    a = b = 0
    for t in range(1, cap + 1):
        odd = x % 2
        a += int(odd or x % 4 == 0)
        b += 1 if odd else 2
        x = step(x)
        addr = address(x)
        if addr is not None:
            return dict(n=n, endpoint=x, time=t, address=addr, counts=[a, b], delta_weight=addr[2] - address(n)[2])
    return dict(n=n, unresolved=True, cap=cap, last_bits=x.bit_length())

def normalize(L, K):
    j, parity = divmod(K, 2)
    return 2 ** (L + 3 * j) * 3 ** parity - 3

def main():
    increases = []
    unresolved = []
    max_return = (0, None)
    checked = 0
    for L in range(3):
        for K in range(513):
            n = 2 ** L * 3 ** K - 3
            if n <= 0:
                continue
            row = first_return(n)
            checked += 1
            if row.get('unresolved'):
                unresolved.append(row)
            else:
                if row['delta_weight'] >= 0:
                    increases.append(dict(L=L, K=K, **row))
                if row['time'] > max_return[0]:
                    max_return = (row['time'], [L, K])
    print(json.dumps(dict(kind='three_boundary_faces', checked=checked, nondecreases=increases, unresolved=unresolved, max_return=max_return)), flush=True)
    identities = 0
    for L in range(20):
        for K in range(20):
            x = 2 ** L * 3 ** K - 3
            if x < 0:
                continue
            m = normalize(L, K)
            z = m
            for _ in range(K // 2):
                if not z % 2 == 1:
                    raise AssertionError('Exact mathematical check failed')
                z = step(z)
                if not z % 4 == 0:
                    raise AssertionError('Exact mathematical check failed')
                z = step(z)
            if not z == x:
                raise AssertionError('Exact mathematical check failed')
            identities += 1
    print(json.dumps(dict(kind='normalizer', literal_checks=identities)), flush=True)
if __name__ == '__main__':
    main()
