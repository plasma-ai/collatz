"""Move one odd letter across a contiguous even block, paying the cyclic lattice."""

from paths import output_path
from math import gcd
from fractions import Fraction as F
from word_trades import carry, canonical
from repair_graph import orbit
import json


def test(a, q, x0):
    X = orbit(a, q, x0)
    W = [x % 2 for x in X]
    N = len(X)
    K = sum(W)
    D = 2**N - a**K
    d = abs(D) // gcd(abs(D), abs(q))
    c0 = carry(W, a)
    candidates = {}
    checked = 0
    paid = 0
    for origin in range(N):
        U = W[origin:] + W[:origin]
        if U[0] != 1:
            continue
        for r in range(1, N):
            if U[r] != 0:
                break
            V = [0] * r + [1] + U[r + 1 :]
            checked += 1
            delta = carry(V, a) - carry(U, a)
            if not delta == a ** (K - 1) * (2**r - 1):
                raise ArithmeticError(
                    'Failed exact obligation: delta == a ** (K - 1) * (2 ** r - 1)'
                )
            if not (delta % d == 0) == ((2**r - 1) % d == 0):
                raise ArithmeticError(
                    'Failed exact obligation: (delta % d == 0) == ((2 ** r - 1) % d == 0)'
                )
            if delta % d:
                continue
            y = F(q * carry(V, a), D)
            if not (y.denominator == 1 and y > 0):
                raise ArithmeticError(
                    'Failed exact obligation: y.denominator == 1 and y > 0'
                )
            paid += 1
            Y = []
            z = int(y)
            for p in V:
                if not z % 2 == p:
                    raise ArithmeticError('Failed exact obligation: z % 2 == p')
                Y.append(z)
                z = (a * z + q) // 2 if p else z // 2
            if not z == y:
                raise ArithmeticError('Failed exact obligation: z == y')
            key = canonical(Y)
            candidates.setdefault(
                key,
                dict(
                    origin=origin,
                    zeros=r,
                    word=''.join(map(str, V)),
                    seed=int(y),
                    rows=Y,
                    maximum=max(Y),
                    strict=max(Y) < max(X),
                    same_cycle=key == canonical(X),
                ),
            )
    return dict(
        a=a,
        q=q,
        x0=x0,
        type=[N, K],
        D=D,
        residual_d=d,
        source_max=max(X),
        candidates=checked,
        integral=paid,
        cycles=list(candidates.values()),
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
        print(r, flush=True)
    with open(output_path(__file__), 'w') as f:
        json.dump(out, f, indent=2)
