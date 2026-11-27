"""Exact finite checks; see the owning evidence page for scope."""

def need(condition, message):
    if not condition:
        raise ValueError(message)

from fractions import Fraction
from functools import lru_cache

def T(x):
    return (3 * x + 1) // 2 if x & 1 else x // 2

def residue(word):
    p, c = (1, 0)
    for i, e in enumerate(word):
        if e == '1':
            p *= 3
            c = 3 * c + (1 << i)
    m = 1 << len(word)
    return (-c * pow(p, -1, m) % m, p, c)

@lru_cache(None)
def anchor(a, k):
    p = (3 ** a - k) // 2
    d = 3 ** a
    odds, steps = (0, 0)
    while d > 1:
        if p & 1:
            p = (p + d // 3) // 2
            d //= 3
            odds += 1
        else:
            p //= 2
        steps += 1
        need(steps < 100 * a + 100, 'exact obligation: steps < 100 * a + 100')
    need(odds == a and p > 0, 'exact obligation: odds == a and p > 0')
    return (p, steps)
stats = dict(centers=0, price_failures=[], exponent_failures=[], maximum_exponent_ratio=[0, None], late_centers=0, negative_exponent_example=None, nonmerge_zero_example=None)

def check(n, limit, word=None):
    x, y, a, pa = (T(n), (n - 1) // 2, 1, 3)
    floor = x >= n
    last = None
    for t in range(limit):
        if word is not None and t < len(word) - 1:
            need(x % 2 == int(word[t + 1]), 'exact obligation: x % 2 == int(word[t + 1])')
        if a >= 1:
            k = 2 * x - pa * (2 * y - 1)
            if k in (1, 7, -1) and pa > k:
                m, ell = anchor(a, k)
                desc = dict(n=str(n), input_time=t + 1, a=a, kappa=k, M=m, floor=floor)
                stats['centers'] += 1
                if t > 2 * n.bit_length():
                    stats['late_centers'] += 1
                if m >= n:
                    stats['price_failures'].append(desc)
                if 2 ** (2 * a) > (n + 1) ** 3:
                    stats['exponent_failures'].append(desc)
                ratio = a / n.bit_length()
                if ratio > stats['maximum_exponent_ratio'][0]:
                    stats['maximum_exponent_ratio'] = [ratio, desc]
                last = (a, k, m)
        if a < 0 and stats['negative_exponent_example'] is None:
            stats['negative_exponent_example'] = dict(n=str(n), time=t + 1, a=a, x=str(x), y=str(y))
        if a == 0 and x != y and (stats['nonmerge_zero_example'] is None):
            stats['nonmerge_zero_example'] = dict(n=str(n), time=t + 1, a=a, x=str(x), y=str(y))
        e, f = (x & 1, y & 1)
        a += e - f
        if e > f:
            pa *= 3
        elif f > e:
            pa = pa / 3 if isinstance(pa, Fraction) else Fraction(pa, 3)
        if isinstance(pa, Fraction) and pa.denominator == 1:
            pa = pa.numerator
        x, y = (T(x), T(y))
        floor &= x >= n
    return (last, (x, y, a), floor)
E, C, F = ('000111110', '110', '0101000')
constructed = []
for r in (5, 10):
    for q in (29, 50, 100):
        U = E + C * q + F
        for blocks in (0, 1, 2, 4, 8):
            for common in (0, 1, 5):
                for loops in (0, 1, 5, 20, 80):
                    for sign in (0, 1):
                        tail = '111' + '1' * common + '0' + '00' + '1' + '01' * loops
                        tail += '1' if sign == 0 else '00'
                        word = '1' * r + '011000' + U * blocks + E + C * q + tail
                        n, _, _ = residue(word)
                        need(n >= 3 and n % 4 == 3, 'exact obligation: n >= 3 and n % 4 == 3')
                        last, end, floor = check(n, len(word) - 1, word)
                        X, Y, a = end
                        kappa = 7 if sign == 0 else 1
                        expected_a = loops + 3 if sign == 0 else loops + 2
                        need(a == expected_a, 'exact obligation: a == expected_a')
                        need(2 * X - 3 ** a * (2 * Y - 1) == kappa, 'exact obligation: 2 * X - 3 ** a * (2 * Y - 1) == kappa')
                        m, ell = anchor(a, kappa)
                        need(m < n and 2 ** (2 * a) <= (n + 1) ** 3, 'exact obligation: m < n and 2 ** (2 * a) <= (n + 1) ** 3')
                        constructed.append(dict(r=r, q=q, return_blocks=blocks, common_run=common, loops=loops, a=a, kappa=kappa, M=m, forward_floor=floor, source_bits=n.bit_length(), prefix_length=len(word)))
seeds = {27, 23547, 837799, 63728127, 670617279, 9780657631}
for r in (10, 31, 63, 127, 255, 511, 1023, 2047):
    for c in (1, 5, 13, 101):
        seeds.add(2 ** r - c)
controls = []
for n in sorted(seeds):
    x, y = (n, (n - 1) // 2)
    length = 0
    while (x not in (1, 2) or y not in (1, 2)) and length < 50000:
        x, y = (T(x), T(y))
        length += 1
    check(n, length + 4)
    controls.append(dict(n=str(n), bits=n.bit_length(), checked=length + 4, both_cycle=x in (1, 2) and y in (1, 2)))
out = dict(stats=stats, constructed=constructed, controls=controls)
need(not stats['price_failures'] and not stats['exponent_failures'], 'retained structured observations')
need(len(constructed) == 900 and len(controls) == 38, 'complete structured domain')
