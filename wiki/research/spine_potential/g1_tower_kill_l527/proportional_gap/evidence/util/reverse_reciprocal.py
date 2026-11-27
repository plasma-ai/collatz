"""Constant-numerator reverse contact: exact value, positivity, and full gcd."""

from __future__ import annotations

import math
import sys

from flint import fmpq

sys.set_int_max_str_digits(1000000)
from util.core import bank, vp


def require(condition, message):
    if not condition:
        raise ValueError(message)


def alpha(j):
    return -(-(13 * j * j + 282 * j - 3) // 20)


def run(m, q, a=3, eta=1):
    require(1 <= q <= m, '1 <= q <= m')
    n, s = divmod(m, 10)
    sig = (13 * s * s + 282 * s) % 20
    nu = lambda k: -(-(sig + 13 * k * k - (282 + 26 * s) * k - 3) // 20)
    phis = [fmpq(eta, a**10) * fmpq(2) ** nu(0)]
    for k in range(1, q + 1):
        exponent = (-k * k + (21 + 2 * s) * k) // 2 - 10
        gap = -(-3 * (m - k + 11) // 10)
        phis.append(eta * fmpq(a) ** exponent * fmpq(2) ** nu(k) * (1 - 2**gap))
    den = [fmpq(1)]
    for j in range(1, q + 1):
        den.append(
            -sum((phis[k] * den[j - k] for k in range(1, j + 1)), fmpq(0)) / phis[0]
        )
    require(all((v > 0 for v in den)), 'all((v > 0 for v in den))')
    require(
        all(
            (
                sum((den[j] * phis[k - j] for j in range(k + 1)), fmpq(0)) == 0
                for k in range(1, q + 1)
            )
        ),
        'all((sum((den[j] * phis[k - j] for j in range(k + 1)), fmpq(0)) == 0 for k in range(1, q + 1)))',
    )
    Z = fmpq(a**10, 2**13) ** n
    Av = sum((v * Z**j for j, v in enumerate(den)), fmpq(0))
    Dm = alpha(m) - alpha(m - 1)
    N = Av * 2 ** (q * Dm)
    require(
        N.q == 1 and N.p % 2 and (math.gcd(int(N.p), a) == 1),
        'N.q == 1 and N.p % 2 and (math.gcd(int(N.p), a) == 1)',
    )
    N = int(N.p)
    f = fmpq(eta, a**10)
    for k in range(1, m + 1):
        S = k * (k + 21) // 2 + 10
        f += fmpq(eta * 2 ** alpha(k), a**S) - fmpq(
            eta * 2 ** (alpha(k) - k - 10), a ** (S - k - 10)
        )
    Sm = m * (m + 21) // 2 + 10
    P = f * a**Sm
    require(P.q == 1, 'P.q == 1')
    raw0 = N * int(P.p) - eta * 2 ** (alpha(m) + q * Dm)
    raw1 = N * a**Sm
    content = math.gcd(raw1, raw0)
    require(content == math.gcd(a**Sm, raw0), 'content == math.gcd(a ** Sm, raw0)')
    require(math.gcd(N, raw0) == 1, 'math.gcd(N, raw0) == 1')
    v1, v0 = (raw1 // content, raw0 // content)
    require(
        math.gcd(v1, v0) == 1 and v1 >= N and (v0 * eta < 0),
        'math.gcd(v1, v0) == 1 and v1 >= N and (v0 * eta < 0)',
    )
    gprev = -(-3 * (m + 10) // 10)
    require(
        N >= a ** (q * (m + 10)) * (2**gprev - 1) ** q,
        'N >= a ** (q * (m + 10)) * (2 ** gprev - 1) ** q',
    )
    H = (v1 + abs(v0)).bit_length()
    tau = alpha(m) + -(-3 * (m + 11) // 10)
    precision = 2 * H + 100
    ev = (v1 * bank(a, eta, 10, precision) - v0) % (1 << precision)
    require(vp(ev, 2) == tau, 'vp(ev, 2) == tau')
    record = dict(
        m=m,
        q=q,
        a=a,
        eta=eta,
        K=tau,
        H=H,
        margin=tau - H,
        N_bits=N.bit_length(),
        full_content_a_order=vp(content, a),
        S_m=Sm,
        remaining_a_order=Sm - vp(content, a),
        primitive=[str(v1), str(v0)],
    )
    if q < m:
        w = m - q - 1
        gw = -(-3 * (w + 11) // 10)
        r = vp(2**gw - 1, a)
        Sw = w * (w + 21) // 2 + 10
        actual = Sm - vp(content, a)
        if q > r:
            require(actual == Sw - r, 'actual == Sw - r')
        record.update(
            w=w,
            r=r,
            exceptional=q <= r,
            first_term_remaining=Sw - r,
            excess_over_first_content=Sw - r - actual,
        )
    return record


def replay():
    results = [
        run(m, q)
        for m, q in [
            (20, 4),
            (20, 8),
            (20, 12),
            (20, 16),
            (40, 8),
            (40, 16),
            (40, 24),
            (40, 32),
        ]
    ]
    results.extend((run(20, 8, a, eta) for a, eta in [(3, -1), (5, 1)]))
    for q in (2, 3, 4):
        gap = 2 * 3 ** (q - 1)
        upper = 10 * gap // 3 - 11
        for w in range(upper - 3, upper + 1):
            require(-(-3 * (w + 11) // 10) == gap, '-(-3 * (w + 11) // 10) == gap')
            results.append(run(w + q + 1, q))
    return results
