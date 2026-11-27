"""Exact prime factors and 2-primary order buckets for odd heights."""
from math import prod, isqrt

def prime(n):
    return n >= 2 and all((n % d for d in range(2, isqrt(n) + 1)))

def order_two_part_of_three(p):
    n = p - 1
    while n % 2 == 0:
        n //= 2
    value = pow(3, n, p)
    k = 0
    while value != 1:
        value = value * value % p
        k += 1
    return k
for H, ps in [(35, [31, 71, 127, 122921]), (39, [7, 79, 8191, 121369]), (43, [431, 9719, 2099863])]:
    if not (H % 2 == 1 and prod(ps) == (1 << H) - 1):
        raise RuntimeError('Failed obligation: H % 2 == 1 and prod(ps) == (1 << H) - 1')
    buckets = {}
    for p in ps:
        if not prime(p):
            raise RuntimeError('Failed obligation: prime(p)')
        if not pow(2, H, p) == 1:
            raise RuntimeError('Failed obligation: pow(2, H, p) == 1')
        k = order_two_part_of_three(p)
        buckets[k] = buckets.get(k, 1) * p
    print('H', H, '2-primary buckets of ord(3)', buckets)
