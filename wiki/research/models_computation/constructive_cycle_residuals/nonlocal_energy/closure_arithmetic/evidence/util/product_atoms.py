from checks import require

"""Exact finite product-balance search, with a two-variable divisor finish.

For sorted distinct odd inputs x_i >= 5, product balance implies
prod(3+1/x_i)=2**A. No orbit joining is presumed.
"""
from fractions import Fraction
from functools import lru_cache
from math import isqrt, prod
import time
from sympy import divisors


def orbit(n):
    z = 3 * n + 1
    e = (z & -z).bit_length() - 1
    return (z >> e, e)


def valid(n):
    return n >= 5 and n % 2 and n % 3 and (orbit(n)[0] > 3)


@lru_cache(maxsize=100000)
def divs(n):
    return tuple((int(d) for d in divisors(n) if d <= isqrt(n)))


def enumerate_atoms(K, A):
    start = time.monotonic()
    visits = [0] * (K + 1)
    found = []

    def rec(P, Q, r, lower, prefix):
        visits[r] += 1
        require(P > 3**r * Q, 'P > 3 ** r * Q')
        if r == 2:
            H = P - 9 * Q
            for u in divs(P * Q):
                v = P * Q // u
                if (u + 3 * Q) % H or (v + 3 * Q) % H:
                    continue
                x = (u + 3 * Q) // H
                y = (v + 3 * Q) // H
                if x < lower or x >= y or (not valid(x)) or (not valid(y)):
                    continue
                ns = prefix + (x, y)
                ys = [orbit(n)[0] for n in ns]
                require(
                    prod((3 * n + 1 for n in ns)) == 2**A * prod(ns),
                    'prod((3 * n + 1 for n in ns)) == 2 ** A * prod(ns)',
                )
                require(
                    sum((orbit(n)[1] for n in ns)) == A,
                    'sum((orbit(n)[1] for n in ns)) == A',
                )
                require(prod(ns) == prod(ys), 'prod(ns) == prod(ys)')
                if len(set(ys)) < K:
                    continue
                a = sorted(set(ns) - set(ys))
                b = sorted(set(ys) - set(ns))
                moments = [
                    sum((y**j - n**j for n, y in zip(ns, ys))) for j in (1, 2, 3)
                ]
                shift = Fraction(prod((n + 1 for n in ys)), prod((n + 1 for n in ns)))
                found.append(
                    dict(
                        ns=ns,
                        ys=ys,
                        A=A,
                        K=K,
                        starts=a,
                        ends=b,
                        moments=moments,
                        shift1=[shift.numerator, shift.denominator],
                    )
                )
            return

        def possible(n):
            return P * n**r < Q * (3 * n + 1) ** r

        if not possible(lower):
            return
        hi = lower
        while possible(hi):
            hi *= 2
        lo = lower
        while hi - lo > 1:
            mid = (hi + lo) // 2
            if possible(mid):
                lo = mid
            else:
                hi = mid
        lower = max(lower, Q * 3 ** (r - 1) // (P - Q * 3**r) + 1)
        if lower % 2 == 0:
            lower += 1
        for n in range(lower, lo + 1, 2):
            if not valid(n):
                continue
            R = Fraction(P * n, Q * (3 * n + 1))
            if R <= 3 ** (r - 1):
                continue
            rec(R.numerator, R.denominator, r - 1, n + 2, prefix + (n,))

    complete = True
    try:
        rec(2**A, 1, K, 5, ())
    except TimeoutError:
        complete = False
    out = dict(
        K=K,
        A=A,
        complete=complete,
        seconds=time.monotonic() - start,
        visits=visits,
        atoms=found,
    )
    print(
        {k: v for k, v in out.items() if k != 'atoms'},
        'atom_count',
        len(found),
        flush=True,
    )
    print(
        'Q2',
        sum((a['moments'][:2] == [0, 0] for a in found)),
        'Q01',
        sum((a['moments'][0] == 0 and a['shift1'] == [1, 1] for a in found)),
        flush=True,
    )
    print('four-boundary', sum((len(a['starts']) == 4 for a in found)), flush=True)
    return out
