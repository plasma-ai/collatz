"""Exchange adjacent homogeneous blocks at actual cyclic source cuts.

Each output pays the whole residual determinant, literal parity, cyclic closure,
and whole-height test. No new source residue representative is selected.
"""

from paths import output_path
from fractions import Fraction as F
from math import gcd
from repair_graph import orbit
from word_trades import carry, canonical
import json


def test(a, q, x0):
    X = orbit(a, q, x0)
    W = [x % 2 for x in X]
    N = len(X)
    K = sum(W)
    D = 2**N - a**K
    d = abs(D) // gcd(abs(D), abs(q))
    seen = set()
    out = []
    tests = paid = 0
    for origin in range(N):
        U = W[origin:] + W[:origin]
        p = U[0]
        n = 0
        while n < N and U[n] == p:
            n += 1
        m = 0
        while n + m < N and U[n + m] != p:
            m += 1
        for j in range(1, m + 1):
            V = U[n : n + j] + U[:n] + U[n + j :]
            r, s = (j, n) if p else (n, j)
            tests += 1
            delta = carry(V, a) - carry(U, a)
            sign = 1 if p else -1
            if not delta == sign * a ** (K - s) * (2**r - 1) * (
                (a**s - 2**s) // (a - 2)
            ):
                raise ArithmeticError(
                    'Failed exact obligation: delta == sign * a ** (K - s) * (2 ** r - 1) * ((a ** s - 2 ** s) // (a - 2))'
                )
            if delta % d:
                continue
            paid += 1
            y = F(q * carry(V, a), D)
            if not (y.denominator == 1 and y > 0):
                raise ArithmeticError(
                    'Failed exact obligation: y.denominator == 1 and y > 0'
                )
            Y = []
            z = int(y)
            for bit in V:
                if not z % 2 == bit:
                    raise ArithmeticError('Failed exact obligation: z % 2 == bit')
                Y.append(z)
                z = (a * z + q) // 2 if bit else z // 2
            if not z == y:
                raise ArithmeticError('Failed exact obligation: z == y')
            key = canonical(Y)
            if key in seen:
                continue
            seen.add(key)
            out.append(
                dict(
                    origin=origin,
                    even=r,
                    odd=s,
                    word=''.join(map(str, V)),
                    seed=int(y),
                    rows=Y,
                    maximum=max(Y),
                    strict=max(Y) < max(X),
                    same_cycle=key == canonical(X),
                    delta_c=delta,
                )
            )
    return dict(
        a=a,
        q=q,
        x0=x0,
        N=N,
        K=K,
        D=D,
        residual_d=d,
        source_max=max(X),
        block_pairs=tests,
        integral=paid,
        outputs=out,
    )


if __name__ == '__main__':
    reports = []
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
        reports.append(r)
        print({k: v for k, v in r.items() if k != 'outputs'}, flush=True)
        print('output caps', [v['maximum'] for v in r['outputs']], flush=True)
    with open(output_path(__file__), 'w') as f:
        json.dump(reports, f, indent=2)
