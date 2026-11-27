"""Paid periodic-window forms, including exact valuations and evaluated gcds."""

from fractions import Fraction as F
from math import gcd, log2
import random
from checks import require
from rectangular import matrix, cumulative, vp, v2, evaluate, dominance_half


def gauss(n, q):
    row = [F(1)]
    for m in range(1, n + 1):
        row = [
            (row[k] if k < m else 0) + (q ** (m - k) * row[k - 1] if k else 0)
            for k in range(m + 1)
        ]
    return row


def build(pattern, n, p=3, prefix=True):
    period = len(pattern)
    s = sum(pattern)
    M = 18 * n
    d = period * n
    q, z = (F(8, p * p), F(128, p**5))
    f = [-period * (period - 1) * j * j // 2 + s * j for j in range(n + 1)]
    h = [f[j] + period * j * (n - j) for j in range(n + 1)]
    ell, u = (min(f), max(h))
    D = 2 ** (-3 * ell) * p ** (2 * u)
    g = gauss(n, q**period)
    coeff = [0] * (d + 1)
    for j in range(n + 1):
        value = D * (-1) ** j * q ** f[j] * g[j]
        require(value.denominator == 1, 'Exact obligation: value.denominator == 1')
        coeff[period * j] = value.numerator
        require(
            v2(coeff[period * j]) == 3 * (f[j] - ell),
            'Exact obligation: v2(coeff[period * j]) == 3 * (f[j] - ell)',
        )
        require(
            vp(coeff[period * j], p) == 2 * (u - h[j]),
            'Exact obligation: vp(coeff[period * j], p) == 2 * (u - h[j])',
        )
    rng = random.Random(4474 + period * 100 + n)
    offset = M - d
    bits = [rng.randrange(2) if prefix else pattern[j % period] for j in range(offset)]
    bits += [pattern[(j - offset) % period] for j in range(offset, M + 4 * d + 100)]
    C = cumulative(bits)
    A = matrix(bits, M, d, range(1, n + 1), p)
    require(
        all(
            (
                sum((int(A[i, k]) * coeff[k] for k in range(d + 1))) == 0
                for i in range(n)
            )
        ),
        'Exact obligation: all((sum((int(A[i, k]) * coeff[k] for k in range(d + 1))) == 0 for i in range(n)))',
    )
    E = M * M + 4 * M + 2 * C[M] - 2 * u + period * n * (n + 1)
    V = 3 * (
        (M + n + 1) * (M + n) // 2 - period * n * (n + 1) // 2 + s * n - ell
    ) + 7 * (M + n + 1)
    t = q**M * z
    Q = sum((coeff[k] * t**k for k in range(d + 1)), F(0))
    partial = [F(1)]
    for j in range(1, M + 1):
        partial.append(partial[-1] + q ** (j * (j - 1) // 2 + C[j]) * z**j)
    P = sum((coeff[k] * t**k * partial[M - k] for k in range(d + 1)), F(0))
    aa, bb = (p**E * P, p**E * Q)
    require(
        aa.denominator == 1 and bb.denominator == 1,
        'Exact obligation: aa.denominator == 1 and bb.denominator == 1',
    )
    aa, bb = (aa.numerator, bb.numerator)
    require(
        Q and dominance_half(M, coeff, p),
        'Exact obligation: Q and dominance_half(M, coeff, p)',
    )
    require(
        max(abs(aa), abs(bb)) < 4 * D * p**E,
        'Exact obligation: max(abs(aa), abs(bb)) < 4 * D * p ** E',
    )
    require(abs(P / Q) < 7, 'Exact obligation: abs(P / Q) < 7')
    source_margin = V - log2(4 * D * p**E)
    expanded = (
        3 * ((M + n + 1) * (M + n) // 2 - period * n * (n + 1) // 2 + s * n)
        + 7 * (M + n + 1)
        - log2(p) * (M * M + 4 * M + 2 * C[M] + period * n * (n + 1))
        - 2
    )
    require(
        abs(source_margin - expanded) < 1e-07,
        'Exact obligation: abs(source_margin - expanded) < 1e-07',
    )
    ev = evaluate(bits, M, coeff, p, include_pair=True)
    a1, b1 = ev.pop('_pair')
    gg = gcd(aa, bb)
    if bb < 0:
        gg = -gg
    require(
        (aa // gg, bb // gg) == (a1, b1),
        'Exact obligation: (aa // gg, bb // gg) == (a1, b1)',
    )
    require(ev['value_certified'], "Exact obligation: ev['value_certified']")
    require(
        ev['valuation'] + v2(gg) >= V, "Exact obligation: ev['valuation'] + v2(gg) >= V"
    )
    for w in (129, -127):
        require(bb * w - aa != 0, 'Exact obligation: bb * w - aa != 0')
    return dict(
        period=period,
        pattern=''.join(map(str, pattern)),
        n=n,
        p=p,
        prefix_length=offset if prefix else 0,
        l=ell,
        u=u,
        coefficient_bits=max(map(abs, coeff)).bit_length(),
        D_bits=D.bit_length(),
        E=E,
        V=V,
        raw_margin=source_margin,
        primitive_gain=ev['gain_lower'],
        evaluated_gcd_bits=abs(gg).bit_length(),
        evaluated_gcd_v2=v2(gg),
        ratio_approx=float(P / Q),
        q_nonzero=bool(Q),
        cone=True,
    )
