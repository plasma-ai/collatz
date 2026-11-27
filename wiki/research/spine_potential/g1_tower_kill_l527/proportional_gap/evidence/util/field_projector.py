"""Explicit q-coefficient projectors giving A(1)=1, without LLL.

Only the endpoint H0 coefficients are inverted; both are monomials.
The interpolation q-products and rational projection pay full denominator.
"""

from __future__ import annotations

import math
import time

from flint import fmpq

from .core import bank, evalmod, vp
from .exact import require
from .field_descent import ONE, ZERO, inv, monomial, mul, power, project, v20


def run(h, m, endpoint, a=3, eta=1):
    start = time.monotonic()
    N = 2 * h
    require(
        m >= 2 * N and endpoint in (0, N),
        'Exact obligation: m >= 2 * N and endpoint in (0, N)',
    )
    r = monomial(26, a)
    c = monomial(295, a**11)
    z = [c, c * fmpq(a, 2)]
    sourceh = fmpq(a, 2) ** 10
    H = [ONE]
    for s in range(2):
        for k in range(m + 1, m + h + 1):
            node = mul(power(r, -k), inv(z[s]))
            nxt = [ZERO] * (len(H) + 1)
            for i, hc in enumerate(H):
                nxt[i] -= mul(node, hc)
                nxt[i + 1] += hc
            H = nxt
    F = [ONE]
    den = ONE
    target = power(r, -endpoint)
    for i in range(N + 1):
        if i == endpoint:
            continue
        node = power(r, -i)
        nxt = [ZERO] * (len(F) + 1)
        for j, fc in enumerate(F):
            nxt[j] -= mul(node, fc)
            nxt[j + 1] += fc
        F = nxt
        den = mul(den, target - node)
    scaling = mul(power(r, endpoint * (endpoint + 1) // 2), inv(mul(H[endpoint], den)))
    U = [mul(mul(fc, scaling), power(r, j * (j + 1) // 2)) for j, fc in enumerate(F)]
    product = [ZERO] * (2 * N + 1)
    for i, hc in enumerate(H):
        for j, uc in enumerate(U):
            product[i + j] += mul(hc, uc)
    av = [mul(hc, power(r, -i * (i + 1) // 2)) for i, hc in enumerate(product)]
    Aval = sum(av, ZERO)
    require(Aval == ONE, 'Exact obligation: Aval == ONE')
    Bs = []
    for s in range(2):
        partial = [ZERO]
        for k in range(m + 1):
            partial.append(
                partial[-1] + mul(power(r, k * (k - 1) // 2), power(z[s], k))
            )
        Bs.append(sum((mul(ac, partial[m - i + 1]) for i, ac in enumerate(av)), ZERO))
        for k in range(m + 1, m + h + 1):
            val = sum(
                (
                    mul(
                        ac,
                        mul(power(r, (k - i) * (k - i - 1) // 2), power(z[s], k - i)),
                    )
                    for i, ac in enumerate(av)
                ),
                ZERO,
            )
            require(not val, 'Exact obligation: not val')
    approx = project((Bs[0] - sourceh * Bs[1] + sourceh * ONE) * fmpq(eta, a**10))
    co = [-int(approx.p), int(approx.q)]
    require(math.gcd(*co) == 1, 'Exact obligation: math.gcd(*co) == 1')
    height = sum(map(abs, co)).bit_length()
    k0 = m + h + 1
    tail20 = min(
        (
            26 * (k0 * (k0 - 1) // 2 - k0 * (N + j))
            + 275 * (k0 - N - j)
            - 200
            + v20(uc)
            for j, uc in enumerate(U)
            if uc
        )
    )
    lower = -(-(tail20 - 3) // 20) + vp(co[1], 2)
    precision = max(4096, 2 * height + 1024, lower + 1024)
    rho = bank(a, eta, 10, precision)
    ev = evalmod(co, rho, 1 << precision)
    require(ev and vp(ev, 2) >= lower, 'Exact obligation: ev and vp(ev, 2) >= lower')
    rec = dict(
        h=h,
        m=m,
        endpoint=endpoint,
        a=a,
        eta=eta,
        H=height,
        lower_value=lower,
        observed_value=vp(ev, 2),
        margin=lower - height,
        constant_mod_a=co[0] % a,
        linear_mod_a=co[1] % a,
        seconds=round(time.monotonic() - start, 3),
        polynomial_hex=[hex(v) for v in co],
    )
    return rec
