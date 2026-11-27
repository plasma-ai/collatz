"""Common-denominator phase Pade: exact construction and independent seed checks.

Finite diagnostic, not a cofinal theorem. All phases and the original bank
are retained. N is the cancellation count in each phase; K=h*N.
"""

from __future__ import annotations

import math
from functools import lru_cache

from flint import fmpq, fmpq_poly
from util.common import verify


def vp(a, p):
    a = abs(int(a))
    verify(a, 'common_denominator: a')
    if p == 2:
        return (a & -a).bit_length() - 1
    out = 0
    while a % p == 0:
        a //= p
        out += 1
    return out


def phi(h, k):
    u, r = divmod(k, h)
    return h * u * (u + 1) // 2 + r * (u + 1)


@lru_cache(None)
def seed(h, precision, multiplier=3, sign=1):
    modulus = 1 << precision
    out = 0
    k = 0
    while 2 * k + phi(h, k) < precision:
        out -= (
            sign
            * (1 << 2 * k + phi(h, k))
            * pow(multiplier, -(k + phi(h, k) + 1), modulus)
        )
        k += 1
    return out % modulus


def solve(h, N, m, multiplier=3, sign=1):
    verify(
        h >= 1 and N >= 1 and (m >= 0),
        'common_denominator: h >= 1 and N >= 1 and (m >= 0)',
    )
    q, z = (fmpq(multiplier, 2), fmpq(4, multiplier))
    K = h * N
    L = K - 1 + m
    J = L + N + 1
    w = z**h
    weights = [(z / q) ** r for r in range(h)]
    p = fmpq_poly([1])
    for e in range(h * (L + 1), h * (L + N + 1)):
        p *= fmpq_poly([-(q**e), 1])
    b = [p[d] * q ** (h * (d * (d - 1) - K * (K - 1)) // 2) for d in range(K + 1)]
    phase_co = lambda r, j: q ** (-r * j - h * j * (j + 1) // 2)
    numerators = []
    for r in range(h):
        a = [
            sum((b[d] * phase_co(r, j - d) for d in range(min(j, K) + 1)))
            for j in range(J + 1)
        ]
        verify(
            all((a[j] == 0 for j in range(L + 1, J))),
            'common_denominator: all((a[j] == 0 for j in range(L + 1, J)))',
        )
        verify(a[J] != 0, 'common_denominator: a[J] != 0')
        numerators.append(sum((a[j] * w**j for j in range(L + 1))))
    B = sum((b[d] * w**d for d in range(K + 1)))
    C = sum((weights[r] * numerators[r] for r in range(h)))
    raw = [C, sign * multiplier * B]
    denominator = math.lcm(*(int(x.denominator) for x in raw))
    integer = [int(denominator * x) for x in raw]
    content = math.gcd(*integer)
    primitive = [x // content for x in integer]
    H = sum(map(abs, primitive)).bit_length()
    rawV = h * (N + m) * (N + m + 1) // 2 + 2 * h * J
    V = rawV + vp(denominator, 2) - vp(content, 2)
    precision = max(V + 64, 2 * H + 64)
    rho = seed(h, precision, multiplier, sign)
    val = (primitive[0] + primitive[1] * rho) % (1 << precision)
    verify(val and vp(val, 2) == V, 'common_denominator: val and vp(val, 2) == V')
    oddcontent = content >> vp(content, 2)
    E = h * K * (K + m) - (h - 1) * K * (K - 1) // 2
    A = h * K - 1 if m == 0 else h * K + h * m * (m + 1) // 2 + (h - 1) * m - 1
    verify(
        denominator == (1 << E) * multiplier**A,
        'common_denominator: denominator == (1 << E) * multiplier ** A',
    )
    verify(
        vp(content, 2) == 0 and math.gcd(content, multiplier) == 1,
        'common_denominator: vp(content, 2) == 0 and math.gcd(content, multiplier) == 1',
    )
    product = 1
    covers = {}
    for j in range(1, K + N + m + 1):
        product *= multiplier**j - 2**j
        if j in {K, K + N, K + N + m}:
            covers[str(j)] = int(oddcontent // math.gcd(oddcontent, product))
    return dict(
        h=h,
        N=N,
        m=m,
        K=K,
        L=L,
        multiplier=multiplier,
        sign=sign,
        H=H,
        V=V,
        margin=V - H,
        ratio=round(V / H, 6),
        coefficient_signs=[(x > 0) - (x < 0) for x in primitive],
        content_bits=content.bit_length(),
        odd_content_bits=oddcontent.bit_length(),
        denominator_v2=vp(denominator, 2),
        denominator_a_power=A,
        rawV=rawV,
        content_qfactorial_uncovered=covers,
    )
