"""Exact helpers shared by the signed-transfer evidence."""

import itertools
from pathlib import Path

from checks import require
from core import source as source

EV = Path(__file__).resolve().parents[1]


def vals(n, p=3):
    """Return v_2, v_p and the remaining positive numerator; zero is separate."""
    if not n:
        return None
    n = abs(n)
    a = (n & -n).bit_length() - 1
    n >>= a
    b = 0
    pp = p**8
    while n % pp == 0:
        n //= pp
        b += 8
    while n % p == 0:
        n //= p
        b += 1
    return a, b, n


def forms(n):
    """All odd-sum forms of support <=3 and height <=2, up to sign."""
    for i in range(n):
        yield ((1, i),)
    for i in range(n):
        for j in range(n):
            if i != j:
                yield ((1, i), (2, j))
                yield ((1, i), (-2, j))
    for i, j, k in itertools.combinations(range(n), 3):
        for s, t in itertools.product((1, -1), repeat=2):
            yield ((1, i), (s, j), (t, k))
        for oi, oj, ok in ((i, j, k), (j, i, k), (k, i, j)):
            for s, t in itertools.product((2, -2), repeat=2):
                yield ((1, oi), (s, oj), (t, ok))


def primitive(w):
    return not any(
        len(w) % k == 0 and w == w[:k] * (len(w) // k) for k in range(1, len(w))
    )


def least_odd(N, D, M):
    require(M % 2, 'odd local modulus')
    r = N * pow(D, -1, 2 * M) % (2 * M)
    return r - 2 * M if r >= M else r
