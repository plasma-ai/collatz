"""Exact continuum certificate for the mixed-order Beatty obstruction.

No ordinary infinite source is asserted.  The certificate is for the binary
word floor(sqrt(n+2))-floor(sqrt(n+1)).  Fractions certify positivity of all
required continuum derivatives and a sufficient (large) discrete threshold.
The proof and the interpretation of the conservative threshold accompany it.
"""

from checks import require
import json
from fractions import Fraction as Q
from math import comb, factorial


def add(a, b):
    out = [Q(0)] * max(len(a), len(b))
    for i, x in enumerate(a):
        out[i] += x
    for i, x in enumerate(b):
        out[i] += x
    return out


def mul(a, b):
    out = [Q(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def scale(a, c):
    return [x * c for x in a]


def deriv(a):
    return [i * a[i] for i in range(1, len(a))] or [Q(0)]


def value(a, x):
    v = Q(0)
    for y in reversed(a):
        v = v * x + y
    return v


def bernstein(a, lo, hi):
    n = len(a) - 1
    shifted = [
        sum(
            (
                a[j] * comb(j, i) * lo ** (j - i) * (hi - lo) ** i
                for j in range(i, n + 1)
            )
        )
        for i in range(n + 1)
    ]
    return [
        sum((shifted[j] * Q(comb(i, j), comb(n, j)) for j in range(i + 1)))
        for i in range(n + 1)
    ]


def rising(x, n):
    v = Q(1)
    for i in range(n):
        v *= x + i
    return v


def make(lam, D):
    alpha, beta, c, lo, hi = (Q(1, 2), Q(3, 2), Q(1, 2), Q(3, 4), Q(1))
    zlo, zhi = (c / (lam + hi), c / lo)
    for m in range(D, 1000):
        ps = [[Q(1)]]
        for q in range(D - 1):
            p = ps[-1]
            ps.append(
                add(
                    mul([-(beta + q), beta + m], p),
                    scale(mul([0, 1, -1], deriv(p)), -1),
                )
            )
        minima = [min(bernstein(p, zlo, zhi)) for p in ps]
        if min(minima) > 0:
            break
    else:
        raise AssertionError("No certificate")
    power = m + D + 3
    psi = [Q(1)]
    base = [-lo * hi, lo + hi, Q(-1)]
    for _ in range(power):
        psi = mul(psi, base)
    S = [Q(0)]
    p = psi
    for j in range(m + 1):
        w = -Q(comb(m, j)) * (-c) ** j / rising(alpha, j + 1)
        S = add(S, scale(p, w))
        p = deriv(p)
    integ = (hi - lo) ** (2 * power + 1) * Q(
        factorial(power) ** 2, factorial(2 * power + 1)
    )
    norms = []
    p = S
    for d in range(D + 2):
        norms.append(sum(map(abs, p)))
        p = deriv(p)
    out = []
    kappa = Q(1, 2)
    for d in range(1, D + 1):
        q = d - 1
        mu = integ * (lam + hi) ** (-d - 1) * (1 - c / lo) ** (m - q) * minima[q]
        C = rising(alpha, d) * (
            norms[1] * lo ** (-d - 1)
            + (d + 3) * (alpha + d) * norms[0] * lo ** (-d - 2)
        )
        E = 2 * norms[d + 1]
        need = max((4 * E / (kappa * mu)) ** 2, 4 * C / mu, Q(2 * (D + 2)))
        bits = need.numerator.bit_length() - need.denominator.bit_length() + 2
        K = 1 << max(bits, 1)
        require("Q(K) > need", Q(K) > need)
        require("mu > 0", mu > 0)
        out.append(
            dict(
                d=d,
                P=[str(x) for x in ps[q]],
                bernstein_min=str(minima[q]),
                K_power_two=bits,
                mu_num_bits=mu.numerator.bit_length(),
                mu_den_bits=mu.denominator.bit_length(),
            )
        )
    return dict(
        lam=str(lam),
        D=D,
        m=m,
        bump_power=power,
        word="floor(sqrt(n+2))-floor(sqrt(n+1))",
        certificates=out,
        threshold_power_two=max((x["K_power_two"] for x in out)),
    )


if __name__ == "__main__":
    for lam, D in ((Q(2), 2), (Q(3), 2), (Q(3), 3), (Q(3), 4), (Q(8), 3)):
        print(json.dumps(make(lam, D)), flush=True)
