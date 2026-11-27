from math import gcd


def rational_cycle(word, mult=3, offset=1):
    n, p = (0, 1)
    for e in word:
        n = mult * n + offset * p
        p <<= e
    q = p - mult ** len(word)
    out, v = ([], n)
    for e in word:
        out.append(v)
        v, rem = divmod(mult * v + offset * q, 1 << e)
        if not rem == 0:
            raise ValueError('Exact invariant failed: rem == 0')
    if not v == n:
        raise ValueError('Exact invariant failed: v == n')
    g = gcd(q, *out)
    out, q = ([x // g for x in out], q // g)
    if q < 0:
        out, q = ([-x for x in out], -q)
    return (out, q)


def core(n, prime=3):
    n = abs(n)
    if not n:
        raise ValueError('Exact invariant failed: n')
    n >>= (n & -n).bit_length() - 1
    while n % prime == 0:
        n //= prime
    return n


def vals_of(n, prime=3):
    n = abs(n)
    a = (n & -n).bit_length() - 1
    n >>= a
    b = 0
    while n % prime == 0:
        n //= prime
        b += 1
    return (a, b)
