"""Native cyclic adjacent-transposition first test; exact carry/lattice/height.

The fixed type makes nonterminality automatic for positive unit sources with E>0.
It does not presume attachment to a chart, or preservation of integrality.
"""

from paths import output_path
from itertools import combinations
from math import gcd
from fractions import Fraction as F
from repair_graph import orbit
import json


def carry(word, a=3):
    c = 0
    for i, p in enumerate(word):
        if p:
            c = a * c + 2**i
    return c


def canonical(X):
    j = X.index(min(X))
    return tuple(X[j:] + X[:j])


def test(a, q, x0, rmax=2):
    X = orbit(a, q, x0)
    W = [x % 2 for x in X]
    N = len(X)
    K = sum(W)
    D = 2**N - a**K
    d = abs(D) // gcd(abs(D), abs(q))
    c0 = carry(W, a)
    if not F(q * c0, D) == x0:
        raise ArithmeticError('Failed exact obligation: F(q * c0, D) == x0')
    places = [i for i in range(N) if W[i] != W[(i + 1) % N]]
    seen = {tuple(W)}
    counts = []
    successes = {}
    integral = []
    for r in range(1, rmax + 1):
        count = 0
        valid = 0
        for inds in combinations(places, r):
            supports = [{i, (i + 1) % N} for i in inds]
            if len(set.union(*supports)) != 2 * r:
                continue
            V = W.copy()
            for i in inds:
                V[i], V[(i + 1) % N] = (V[(i + 1) % N], V[i])
            if tuple(V) in seen:
                continue
            seen.add(tuple(V))
            count += 1
            c = carry(V, a)
            if (c - c0) % d:
                continue
            y = F(q * c, D)
            if not (y.denominator == 1 and y > 0):
                raise ArithmeticError(
                    'Failed exact obligation: y.denominator == 1 and y > 0'
                )
            valid += 1
            Y = []
            z = int(y)
            for p in V:
                if not z % 2 == p:
                    raise ArithmeticError((a, q, W, V, y, z, p))
                Y.append(z)
                z = (a * z + q) // 2 if p else z // 2
            if not z == y:
                raise ArithmeticError('Failed exact obligation: z == y')
            if max(Y) < max(X):
                successes.setdefault(
                    canonical(Y),
                    dict(
                        swaps=inds,
                        word=''.join(map(str, V)),
                        seed=int(y),
                        rows=Y,
                        maximum=max(Y),
                        delta_c=c - c0,
                    ),
                )
            integral.append(
                dict(
                    r=r,
                    seed=int(y),
                    maximum=max(Y),
                    same_cycle=canonical(Y) == canonical(X),
                )
            )
        counts.append(dict(swaps=r, words=count, integral=valid))
    return dict(
        a=a,
        q=q,
        x0=x0,
        N=N,
        K=K,
        D=D,
        residual_d=d,
        maximum=max(X),
        counts=counts,
        integral=integral,
        descents=list(successes.values()),
    )


if __name__ == '__main__':
    out = []
    for a, q, x0 in [
        (3, 71, 3985),
        (3, 1753, 6431),
        (3, 5, 19),
        (3, 5, 187),
        (3, -1, 5),
        (3, -1, 17),
        (5, 1, 13),
        (5, 1, 17),
    ]:
        r = test(a, q, x0)
        out.append(r)
        print(
            {k: v for k, v in r.items() if k not in ('integral', 'descents')},
            flush=True,
        )
        print('descents', r['descents'], flush=True)
    with open(output_path(__file__), 'w') as f:
        json.dump(out, f, indent=2)
