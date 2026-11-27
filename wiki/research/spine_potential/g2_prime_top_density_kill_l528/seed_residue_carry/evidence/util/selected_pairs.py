"""Exact source-dependent two-vector lifts, with full price and content."""

from .checks import require as need
from fractions import Fraction as F
from itertools import combinations
from math import gcd, lcm, floor, ceil
from flint import fmpz_mat
from .paid_support import kernel
from .words import orbit_tape
from .selected_norm import selected_norm
from .return_structure import v2


def egcd(a, b):
    if b == 0:
        return (abs(a), 1 if a >= 0 else -1, 0)
    g, u, v = egcd(b, a % b)
    return (g, v, u - a // b * v)


def setup(n, T, S, a, b):
    word, xs = orbit_tape(n, T + S + 2, a, b)
    zs = [(a - 2) * x + b for x in xs]
    p = 1
    dep = 0
    prefix = [(a - 2, b)]
    powers = [1]
    for t, bit in enumerate(word):
        p *= a**bit
        dep = a**bit * dep + b * (1 - bit) * 2**t
        prefix.append(((a - 2) * p, b * p + dep))
        powers.append(p)
    R = [zs[T : T + S + 1], zs[T + 1 : T + S + 2]]
    E = zs[T + 2 : T + S + 3]
    rho = [2 ** (S - j) for j in range(S + 1)]
    Phi = [[rho[j] * prefix[T + j + 2][k] for j in range(S + 1)] for k in (0, 1)]
    K = kernel(R)
    if not K:
        return None
    W = fmpz_mat([[rho[j] * q[j] for j in range(S + 1)] for q in K])
    red, U = W.lll(transform=True)
    need(
        red == U * W and abs(int(U.det())) == 1,
        'red == U * W and abs(int(U.det())) == 1',
    )
    K = [
        [sum((int(U[i, k]) * K[k][j] for k in range(len(K)))) for j in range(S + 1)]
        for i in range(len(K))
    ]
    result = selected_norm([[F(x) for x in r] for r in R], list(map(F, E)), rho)
    if result is None:
        return None
    beta, q, d = result
    if q not in K:
        K.append(q)
    return (R, E, rho, Phi, K, powers[T], beta)


def dot(a, b):
    return sum((x * y for x, y in zip(a, b)))


def solve(n, T, S, a, b):
    context = setup(n, T, S, a, b)
    if context is None:
        return None
    R, E, rho, Phi, K, pT, beta = context
    if not beta:
        return dict(n=n, T=T, S=S, a=a, b=b, beta='0', status='no selected value')
    rows = []
    for i, j in combinations(range(len(K)), 2):
        u, v = (K[i], K[j])
        eu, ev = (dot(E, u), dot(E, v))
        au, bu = [dot(r, u) for r in Phi]
        av, bv = [dot(r, v) for r in Phi]
        if au * bv == av * bu:
            continue
        e, s, t = egcd(eu, ev)
        target = lcm(e, pT)
        m = target // e
        base = [m * (s * x + t * y) for x, y in zip(u, v)]
        direction = [ev // e * x - eu // e * y for x, y in zip(u, v)]
        need(
            dot(E, base) == target and dot(E, direction) == 0,
            'dot(E, base) == target and dot(E, direction) == 0',
        )
        da, db = [dot(r, direction) for r in Phi]
        need(
            da * n + db == 0 and (da, db) != (0, 0),
            'da * n + db == 0 and (da, db) != (0, 0)',
        )
        candidates = {0}
        for x, y in zip(base, direction):
            if y:
                candidates.update([floor(F(-x, y)), ceil(F(-x, y))])

        def witness(k):
            q = [x + k * y for x, y in zip(base, direction)]
            need(
                all((dot(r, q) == 0 for r in R)) and dot(E, q) == target,
                'all((dot(r, q) == 0 for r in R)) and dot(E, q) == target',
            )
            A, B = [dot(r, q) for r in Phi]
            g = gcd(A, B)
            need(g % pT == 0, 'g % pT == 0')
            aa, bb = (A // g, B // g)
            M = v2(aa * n + bb)
            need(
                aa * n + bb and A * n + B == 2 ** (T + S + 2) * target,
                'aa * n + bb and A * n + B == 2 ** (T + S + 2) * target',
            )
            H = dot(rho, list(map(abs, q)))
            Q = F(2**M, abs(aa) + abs(bb))
            need(
                Q <= abs(n) and H >= target / beta, 'Q <= abs(n) and H >= target / beta'
            )
            return dict(
                q=q,
                parameter=k,
                price=H,
                quality=Q,
                full_content=g,
                primitive=[aa, bb],
                precision=M,
            )

        ww = [witness(k) for k in candidates]
        best = min(ww, key=lambda w: (w['price'], -w['quality']))
        primitive_best = None
        if gcd(*base + direction) == 1:
            pc = set()
            for k in candidates:
                for sign in (-1, 1):
                    param = k
                    for distance in range(100000):
                        if gcd(*(x + param * y for x, y in zip(base, direction))) == 1:
                            pc.add(param)
                            break
                        param += sign
                    else:
                        raise ValueError('Primitive search incomplete')
            pw = [witness(k) for k in pc]
            primitive_best = min(pw, key=lambda w: (w['price'], -w['quality']))
            need(gcd(*primitive_best['q']) == 1, "gcd(*primitive_best['q']) == 1")
        rows.append(
            dict(
                pair=[i, j],
                target=target,
                price_lower=str(target / beta),
                base=base,
                direction=direction,
                **best,
                primitive_coefficient_minimum=primitive_best,
            )
        )
    if not rows:
        return dict(n=n, T=T, S=S, a=a, b=b, beta=str(beta), status='rank one image')
    best = min(rows, key=lambda w: (w['price'], -w['quality']))
    quality = max(rows, key=lambda w: w['quality'])

    def conv(r):
        if r is None:
            return None
        return {
            k: str(v) if isinstance(v, F) else conv(v) if isinstance(v, dict) else v
            for k, v in r.items()
        }

    primitive_rows = [r for r in rows if r['primitive_coefficient_minimum']]
    prim_min = (
        min(primitive_rows, key=lambda r: r['primitive_coefficient_minimum']['price'])
        if primitive_rows
        else None
    )
    prim_quality = (
        max(primitive_rows, key=lambda r: r['primitive_coefficient_minimum']['quality'])
        if primitive_rows
        else None
    )
    return dict(
        n=n,
        T=T,
        S=S,
        a=a,
        b=b,
        beta=str(beta),
        prefix_power=pT,
        pairs=len(rows),
        minimum_over_tested_lines=conv(best),
        best_quality_among_line_minimizers=conv(quality),
        primitive_coefficient_minimum=conv(prim_min),
        primitive_coefficient_quality=conv(prim_quality),
    )


def run():
    cases = [(27, 6, s, 3, 1) for s in [3, 6, 9, 12, 18]]
    cases += [(27, t, 12, 3, 1) for t in [20, 37, 54]]
    cases += [
        (n, 0, 12, a, b)
        for n, a, b in [
            (1, 3, 1),
            (3, 3, 1),
            (-5, 3, 1),
            (-17, 3, 1),
            (5, 3, -1),
            (17, 3, -1),
            (7, 5, 1),
        ]
    ]
    cases += [((2 ** (k + 1) - 1) // 3, 0, k, 3, 1) for k in [5, 9, 15, 23]]
    rows = [solve(*c) for c in cases]
    need(
        len(rows) == 19 and sum((r.get('pairs', 0) for r in rows if r)) == 738,
        'complete pair-line domain',
    )
    return rows
