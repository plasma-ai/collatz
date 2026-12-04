"""Every source/target pair attaches if all rational contents are admitted.
The fixed negative palette covers both parities. Also tests why replacing the
primitive determinant by arbitrary winding determinants removes content guards.
"""

from paths import output_path
from fractions import Fraction as F
from math import gcd
import json
from repair_graph import orbit
from nb import P


def factors(n):
    out = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


def construct(mult, q, x0, y0, anchors):
    X = orbit(mult, q, x0)
    Y = orbit(mult, q, y0)
    if not max(Y) < max(X):
        raise ArithmeticError('Failed exact obligation: max(Y) < max(X)')
    T = lambda x: (mult * x + q) // 2 if x % 2 else x // 2
    successor = {a: -T(-a) for a in anchors}
    if not set(successor.values()) <= set(anchors):
        raise ArithmeticError(
            'Failed exact obligation: set(successor.values()) <= set(anchors)'
        )
    match = {p: min((a for a in anchors if a % 2 == p)) for p in (0, 1)}
    chart = lambda x, z, a, b: (F(z + b, x + a), F(z) - F(z + b, x + a) * x)
    charts = []
    transports = []
    x, z = (x0, y0)
    for kind, total in [('input', len(X)), ('output', len(Y))]:
        for _ in range(total):
            ai = match[x % 2] if kind == 'input' else anchors[0]
            ao = match[z % 2] if kind == 'output' else anchors[0]
            old = chart(x, z, ai, ao)
            xx = T(x) if kind == 'input' else x
            zz = T(z) if kind == 'output' else z
            bi = successor[ai] if kind == 'input' else ai
            bo = successor[ao] if kind == 'output' else ao
            new = chart(xx, zz, bi, bo)
            A = F(mult if x % 2 else 1, 2) if kind == 'input' else F(1)
            C = F(q, 2) if kind == 'input' and x % 2 else F(0)
            B = F(mult if z % 2 else 1, 2) if kind == 'output' else F(1)
            D = F(q, 2) if kind == 'output' and z % 2 else F(0)
            if not B * old[0] == new[0] * A:
                raise ArithmeticError(
                    'Failed exact obligation: B * old[0] == new[0] * A'
                )
            if not B * old[1] + D == new[0] * C + new[1]:
                raise ArithmeticError(
                    'Failed exact obligation: B * old[1] + D == new[0] * C + new[1]'
                )
            charts.extend([old, new])
            transports.append(
                dict(
                    x=x,
                    z=z,
                    ai=ai,
                    ao=ao,
                    xx=xx,
                    zz=zz,
                    bi=bi,
                    bo=bo,
                    rho=str(old[0]),
                    sigma=str(new[0]),
                    kind=kind,
                )
            )
            x, z = (xx, zz)
    if not (x, z) == (x0, y0):
        raise ArithmeticError('Failed exact obligation: (x, z) == (x0, y0)')
    fs = {}
    for rho, _ in charts:
        for n in (rho.numerator, rho.denominator):
            for p, e in factors(n).items():
                if p not in (2, mult):
                    fs[p] = max(fs.get(p, 0), e)
    Q = 1
    phi = 1
    for p, e in fs.items():
        Q *= p**e
        phi *= (p - 1) * p ** (e - 1)
    N, K = (len(X), sum((t % 2 for t in X)))
    if not gcd(Q, 2 * mult) == 1:
        raise ArithmeticError('Failed exact obligation: gcd(Q, 2 * mult) == 1')
    if not (pow(2, N * phi, Q) - pow(mult, K * phi, Q)) % Q == 0:
        raise ArithmeticError(
            'Failed exact obligation: (pow(2, N * phi, Q) - pow(mult, K * phi, Q)) % Q == 0'
        )
    primitive_D = abs(2**N - mult**K)
    return dict(
        mult=mult,
        q=q,
        start=x0,
        target=y0,
        source_type=[N, K],
        source_max=max(X),
        output_max=max(Y),
        contents_modulus=Q,
        clearing_winding=phi,
        primitive_D=primitive_D,
        primitive_det_already_pays=primitive_D % Q == 0,
        transports=transports,
    )


if __name__ == '__main__':
    rs = []
    for a, q, x, y, pa in [
        (3, 71, 3985, 71, [71 * t for t in P]),
        (3, 1753, 6431, 1753, [1753 * t for t in P]),
        (3, 5, 19, 5, [5 * t for t in P]),
        (3, -1, 17, 1, [1, 2]),
        (5, 1, 13, 1, [1, 2]),
    ]:
        r = construct(a, q, x, y, pa)
        rs.append(r)
        print({k: v for k, v in r.items() if k != 'transports'}, flush=True)
    with open(output_path(__file__), 'w') as f:
        json.dump(rs, f, indent=2)
