"""Exact reconstruction of native two-state Padé coefficients and source forms."""

from fractions import Fraction as F
from functools import reduce
from math import gcd, lcm, log2
from flint import fmpq, fmpq_mat
from model import need, compose, vp, lg

q = F(2, 3)
x = F(2**19, 3**17)


def ff(k):
    return (7 if k % 2 == 0 else 2) * q ** (k * (k - 1) // 2)


def gaussian(n):
    e = [F(1)]
    for h in range(n):
        ee = e + [F()]
        for j in range(1, len(ee)):
            ee[j] += q ** (2 * h) * e[j - 1]
        e = ee
    return [e[j] / q ** (j * (j - 1)) for j in range(n + 1)]


def finite_check(kind, m, n, coeff, cut, fixed):
    rho, rows, aa = fixed
    deg = len(coeff) - 1
    pp = [
        sum((coeff[j] * ff(k - j) for j in range(min(k, deg) + 1)), F())
        for k in range(cut + 1)
    ]
    Q = sum((a * x**j for j, a in enumerate(coeff)), F())
    P = sum((a * x**j for j, a in enumerate(pp)), F())
    A0, B0 = (3**16 * Q, P)
    den = lcm(A0.denominator, B0.denominator)
    Ar, Br = (int(A0 * den), int(B0 * den))
    gg = gcd(Ar, Br)
    A, B = (Ar // gg, Br // gg)
    power, carry, clock = compose(3, rows)
    fs = F(3**16 * carry, 3**power)
    need(
        fs == sum((ff(k) * x**k for k in range(len(rows))), F()),
        'exact arithmetic obligation',
    )
    factor = F(den, gg)
    endpoint = factor * 3**16 * Q * F(2**clock * aa[-1][2], 3**power)
    residual = factor * (Q * fs - P)
    value = A * rho + B
    need(value == endpoint - residual, 'exact arithmetic obligation')
    precision = min(vp(endpoint, 2), vp(residual, 2))
    need(vp(value, 2) >= precision, 'exact arithmetic obligation')
    if value:
        need(
            F(2) ** precision <= max(abs(A), abs(B)) * (rho + 1),
            'exact arithmetic obligation',
        )
    cden = reduce(lcm, (a.denominator for a in coeff), 1)
    outside = cden // (2 ** vp(cden, 2) * 3 ** vp(cden, 3))
    return dict(
        kind=kind,
        m=m,
        n=n,
        cut=cut,
        source_bits=rho.bit_length(),
        precision=precision,
        value_precision=vp(value, 2),
        height=lg(max(abs(A), abs(B))),
        paid_gain=precision - lg(max(abs(A), abs(B))),
        raw_denominator_log=lg(den),
        content_log=lg(gg),
        outside_coeff_log=lg(outside),
        Q=str(Q),
        P=str(P),
        positive_pair=A > 0 and B > 0,
        ternary_guard=A % 3 == 0 and B % 3 != 0,
        A=str(A),
        B=str(B),
        content=str(gg),
        coefficients=[str(a) for a in coeff],
        endpoint_precision=vp(endpoint, 2),
        residual_precision=vp(residual, 2),
    )


def joint(m, n, fixed):
    need(m >= 2 * n + 1, 'exact arithmetic obligation')
    G = gaussian(n)
    coef = [F() for _ in range(2 * n + 1)]
    for j in range(n + 1):
        coef[2 * j] = (-1) ** j * q ** (2 * (m - 1) * j - j * j) * G[j]
    for k in range(2 * n, m + n + 5):
        value = sum((coef[j] * ff(k - j) for j in range(2 * n + 1)), F())
        prod = ff(k)
        for h in range(m, m + n):
            prod *= 1 - q ** (2 * (h - k))
        need(value == prod, 'exact arithmetic obligation')
        if m <= k < m + n:
            need(value == 0, 'exact arithmetic obligation')
    J = (m - 1) * (m - 2) // 2 + n * n + n + 17 * (m - 1)
    E = (m + n) * (m + n - 1) // 2 - n * (n + 1) + 19 * (m + n) + (m + n) % 2
    rec = finite_check('joint_even', m, n, coef, m - 1, fixed)
    need(rec['precision'] == E, 'exact arithmetic obligation')
    need(rec['positive_pair'] and rec['ternary_guard'], 'exact arithmetic obligation')
    rec.update(E=E, H=J, before_gcd_gain=E - (J + 16) * log2(3))
    return rec


def adaptive(m, n, fixed):
    rows = [[ff(k - j) for j in range(1, n + 1)] for k in range(m + 1, m + n + 1)]
    M = fmpq_mat(n, n, [fmpq(a.numerator, a.denominator) for row in rows for a in row])
    rr = [-ff(k) for k in range(m + 1, m + n + 1)]
    rhs = fmpq_mat(n, 1, [fmpq(a.numerator, a.denominator) for a in rr])
    sol = M.solve(rhs)
    coeff = [F(1)] + [F(int(sol[j, 0].p), int(sol[j, 0].q)) for j in range(n)]
    for k in range(m + 1, m + n + 1):
        need(
            sum((coeff[j] * ff(k - j) for j in range(n + 1)), F()) == 0,
            'exact arithmetic obligation',
        )
    return finite_check('combined_pade', m, n, coeff, m, fixed)
