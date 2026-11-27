"""Repetition transport, full projective content and CRT controls.

Finite checks do not assert an infinite integer realization or an H2 supplier.
"""

from __future__ import annotations

from fractions import Fraction as F
from math import gcd, log2


def need(condition, message):
    if not condition:
        raise ArithmeticError(message)


def val(n, p):
    need(n != 0, 'valuation of nonzero integer')
    n = abs(n)
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e


def pabs(q, p):
    q = F(q)
    if q == 0:
        return F(0)
    e = val(q.numerator, p) - val(q.denominator, p)
    return F(1, p**e) if e >= 0 else F(p ** (-e))


def trajectory(seed, p, offset, n):
    x = F(seed)
    states, bits = [x], []
    for _ in range(n):
        need(x.denominator % 2 == 1, 'odd rational denominator')
        odd = x.numerator % 2
        bits.append(odd)
        x = (p * x + offset) / 2 if odd else x / 2
        states.append(x)
    return states, bits


def word_data(bits, p, offset):
    count, E = 0, 0
    for t, bit in enumerate(bits):
        if bit:
            E = p * E + offset * 2**t
            count += 1
    return count, E


def inspect(seed, p, offset, W, U, observed_L=None):
    w, u = len(W), len(U)
    need(u > 0, 'nonempty period')
    a, EW = word_data(W, p, offset)
    b, EU = word_data(U, p, offset)
    D = 2**u - p**b
    Q = p**a * D
    N = 2**w * EU - EW * D
    xp = F(N, Q)
    need(Q % 2 == 1, 'odd original denominator')
    _, xpbits = trajectory(xp, p, offset, w + 3 * u)
    need(xpbits == W + U * 3, 'exact rational itinerary')
    states, seedbits = trajectory(seed, p, offset, w + u)
    need(seedbits == W + U, 'one fixed integer history')
    V = Q * seed - N
    Z = D * int(states[w]) - EU
    need(2**w * Z == V, 'exact preperiod transport')
    row = dict(
        seed=str(seed),
        prime=p,
        offset=offset,
        w=w,
        u=u,
        a=a,
        b=b,
        W=''.join(map(str, W)),
        U=''.join(map(str, U)),
        x_prime=str(xp),
        Q=str(Q),
        N=str(N),
        V=str(V),
        Z=str(Z),
        expanding=p**b > 2**u,
    )
    if not V:
        row['zero'] = True
        return row
    nu = val(V, 2)
    need(nu >= w + u, 'repetition agreement lower bound')
    _, exactbits = trajectory(seed, p, offset, nu + 1)
    _, approx_bits = trajectory(xp, p, offset, nu + 1)
    need(
        exactbits[:nu] == approx_bits[:nu] and exactbits[nu] != approx_bits[nu],
        'maximal agreement equals dyadic valuation',
    )
    row.update(
        zero=False,
        nu=nu,
        observed_L=observed_L,
        censored=(observed_L is not None and observed_L < nu),
    )
    if N == 0:
        row['zero_numerator'] = True
        return row
    tau, seed_val, mu = val(N, p), val(seed, p), val(V, p)
    common = p ** min(a, tau)
    X = (p**a * 2**u, p ** (a + b), N)
    need(gcd(gcd(X[0], X[1]), abs(N)) == common, 'complete projective gcd')
    X0 = tuple(v // common for v in X)
    H = max(map(abs, X0))
    Pi = F(abs(N), 2**nu * p**tau)
    direct = pabs(V, 2) * pabs(X[0], 2) * pabs(X[1], 2)
    direct *= pabs(X[0] * X[1] * X[2], p) * abs(X[0] * X[1] * X[2])
    need(Pi == direct, 'all nine original linear forms')
    vp0 = seed * X0[0] - seed * X0[1] - X0[2]
    primitive = pabs(vp0, 2) * pabs(X0[0], 2) * pabs(X0[1], 2)
    primitive *= pabs(X0[0] * X0[1] * X0[2], p) * abs(X0[0] * X0[1] * X0[2])
    need(primitive == Pi, 'product invariant under full projective content')
    need(mu >= min(a + seed_val, tau), 'forced prime content of the same error')
    c = abs(xp) / abs(F(seed) - xp)
    excess = max(0, tau - a - seed_val)
    lower = c / p**excess
    need(Pi >= lower, 'CRT-corrected product lower bound')
    need(abs(V) >= 2**nu * p**mu, 'simultaneous integer consumer')
    if row['expanding'] and offset == 1:
        need(xp <= -F(1, p), 'expanding sign and size')
        need(Pi >= F(1, (p * seed + 1) * p**excess), 'uniform expanding lower bound')
    if row['expanding'] and offset == -1:
        need(xp > 0, 'signed control has opposite sign')
    reduced_Pi = F(abs(xp.numerator), 2**nu) * pabs(xp.numerator, p)
    rational_gcd = gcd(abs(N), abs(Q))
    extra = rational_gcd // p ** val(rational_gcd, p)
    need(Pi == extra * reduced_Pi, 'reduced rational numerator loses nonprime content')
    row.update(
        tau=tau,
        excess=excess,
        error_prime_order=mu,
        projective_gcd=str(common),
        H=str(H),
        Pi=str(Pi),
        reduced_Pi=str(reduced_Pi),
        extra_rational_content=str(extra),
        log2_Pi=log2(Pi.numerator) - log2(Pi.denominator),
        log2_H=log2(H),
        corrected_lower=str(lower),
        crt_slack_bits=log2(abs(V)) - nu - mu * log2(p),
    )
    return row


def scan(seed, p, offset, n, umax):
    _, bits = trajectory(seed, p, offset, n)
    rows = []
    for w in range(n - 2):
        for u in range(1, min(umax, (n - w) // 2) + 1):
            ell = u
            while w + ell < n and bits[w + ell] == bits[w + ell - u]:
                ell += 1
            if ell < 2 * u:
                continue
            rows.append(inspect(seed, p, offset, bits[:w], bits[w : w + u], w + ell))
    valid = [r for r in rows if not r['zero'] and not r.get('zero_numerator')]
    expand = [r for r in valid if r['expanding']]
    neg_contract = [r for r in valid if not r['expanding'] and F(r['x_prime']) < 0]
    changed = [r for r in valid if int(r['extra_rational_content']) > 1]
    excess = [r for r in expand if r['excess'] > 0]
    return dict(
        seed=str(seed),
        prime=p,
        offset=offset,
        steps=n,
        umax=umax,
        total=len(rows),
        zero=sum(r['zero'] for r in rows),
        negative_contracting=len(neg_contract),
        changed_product=len(changed),
        expanding=len(expand),
        expanding_positive_excess=len(excess),
        expanding_max_excess=max((r['excess'] for r in expand), default=None),
        censored=sum(r.get('censored', False) for r in valid),
        smallest_Pi=sorted(valid, key=lambda r: F(r['Pi']))[:3],
        excess_examples=sorted(excess, key=lambda r: -r['excess'])[:3],
        largest_content=sorted(
            changed, key=lambda r: -int(r['extra_rational_content'])
        )[:2],
    )
