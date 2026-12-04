"""Exact finite checks for fast shadow; no asymptotic inference."""

from __future__ import annotations

from fractions import Fraction as F

from .native import require
from .transport_checks import driver, scalar


def valuation2(x):
    return (abs(x) & -abs(x)).bit_length() - 1


def series(a, s, x0, N):
    xs = [x0]
    ks = [0]
    sig = [F(0)]
    for n in range(N):
        x = xs[-1]
        v = x % 2
        k = ks[-1]
        sig.append(sig[-1] + F(s * v * 2**n, a ** (k + v)))
        ks.append(k + v)
        xs.append((a * x + s) // 2 if v else x // 2)
    for n in range(N + 1):
        require(
            sig[n] + x0 == F(2**n * xs[n], a ** ks[n]),
            'fast_shadow: sig[n] + x0 == F(2 ** n * xs[n], a ** ks[n])',
        )
    th = F(2**N * xs[N], a ** ks[N])
    tests = 0
    for n in range(N):
        eps = (th - sig[n] - x0) * F(a ** ks[n], 2**n)
        require(
            eps == th * F(a ** ks[n], 2**n) - xs[n],
            'fast_shadow: eps == th * F(a ** ks[n], 2 ** n) - xs[n]',
        )
        v = xs[n] % 2
        if v:
            product = abs(sig[-1] - sig[n]) * F(1, 2**n)
            require(
                product == abs(eps) / a ** ks[n],
                'fast_shadow: product == abs(eps) / a ** ks[n]',
            )
            require(abs(eps) >= F(1, a), 'fast_shadow: abs(eps) >= F(1, a)')
            H = max(abs(sig[n].numerator), sig[n].denominator)
            require(product >= F(1, a * H), 'fast_shadow: product >= F(1, a * H)')
            tests += 1
    return {'a': a, 's': s, 'x0': x0, 'N': N, 'odd_checks': tests}


def run():
    rows = [
        series(a, s, x, N)
        for a, s, x, N in [
            (3, 1, 27, 60),
            (3, 1, 703, 60),
            (3, -1, 7, 60),
            (3, -1, 25, 60),
            (5, 1, 7, 40),
            (5, 1, 9, 40),
        ]
    ]
    require(
        sum((r['odd_checks'] for r in rows)) == 207,
        "fast_shadow: sum((r['odd_checks'] for r in rows)) == 207",
    )
    diagonal = []
    for N in [1, 2, 5, 10, 20, 40]:
        m = 2 * 3**N
        z = m
        w = driver(N)
        for k in w:
            actual = 2 if 2 * z < 3 * m else 1
            require(actual == k, 'fast_shadow: actual == k')
            require(z % 3 == 0, 'fast_shadow: z % 3 == 0')
            nxt = scalar(z, k)
            require(nxt == F(2**k * z, 3), 'fast_shadow: nxt == F(2 ** k * z, 3)')
            z = nxt
            require(m <= z < 2 * m, 'fast_shadow: m <= z < 2 * m')
        diagonal.append({'N': N, 'm': m, 'end': z})
    xs = [27]
    while xs[-1] != 1:
        x = xs[-1]
        xs.append((3 * x + 1) // 2 if x % 2 else x // 2)
    witness = None
    for r in [4, 3, 2]:
        for i, x in enumerate(xs[:-r]):
            for j in range(i + 1, len(xs) - r):
                y = xs[j]
                if x.bit_length() != y.bit_length() or (y - x) % 2**r:
                    continue
                bits = [z % 2 for z in xs[i : i + r]]
                require(
                    bits == [z % 2 for z in xs[j : j + r]],
                    'fast_shadow: bits == [z % 2 for z in xs[j:j + r]]',
                )
                if bits == [1] * r or bits == [0] * r:
                    witness = {
                        'r': r,
                        'times': [i, j],
                        'values': [x, y],
                        'future': bits,
                        'first_path': xs[i : i + r + 1],
                        'second_path': xs[j : j + r + 1],
                    }
                    break
            if witness:
                break
        if witness:
            break
    require(
        witness['times'] == [33, 34]
        and witness['values'] == [319, 479]
        and (witness['r'] == 4),
        "fast_shadow: witness['times'] == [33, 34] and witness['values'] == [319, 479] and (witness['r'] == 4)",
    )
    for x in [143, 159]:
        z = x
        for _ in range(4):
            require(z % 2, 'fast_shadow: z % 2')
            z = (3 * z + 1) // 2
    S = {0, 1, 2, 7, 8}
    I = {3}
    require(len(S & I) == 0, 'fast_shadow: len(S & I) == 0')
    require(
        abs(F(len(S & I)) - F(len(S) * len(I), 9)) == F(5, 9),
        'fast_shadow: abs(F(len(S & I)) - F(len(S) * len(I), 9)) == F(5, 9)',
    )
    out = {
        'two_place_checks': rows,
        'diagonal': diagonal,
        'same_orbit_collision': witness,
        'fourier_error': '5/9',
    }
    return out
