"""Exact source reconstruction and saturated integer kernels; no search code."""

import math
from fractions import Fraction as Q

from flint import fmpz_mat

from tools import Checker

CHECK = Checker(quiet=True)
RHO = Q(2, 3)


def need(value, message):
    if not CHECK.check(message, bool(value)):
        raise ArithmeticError(message)


def conv(a, b, n):
    out = [0] * n
    for i, x in enumerate(a[:n]):
        if x:
            for j, y in enumerate(b[: n - i]):
                if y:
                    out[i + j] += x * y
    return out


def half_clock(n):
    c = [0] * n
    j = previous = 0
    while (r := j * (j + 3) // 2) < n:
        e = 1 + r // 2
        c[r] = 2**e - 2**previous
        previous = e
        j += 1
    return c


def four_block(n):
    c = [0] * n
    j = 0
    while (r := j * (j + 3) // 2) < n:
        c[r] = 15 * 16**j
        j += 1
    return c


def nonliteral(n):
    y, c = -3, []
    for _ in range(n):
        cc = 1 if y % 2 else 2
        c.append(cc)
        y = 3 * (y - cc) // 2
    return c, 3


def integer_source(start, n):
    need(start > 0, "positive ordinary source")
    x, odd, even, c = start, 0, 0, [0] * n
    while odd < n:
        if x % 2:
            x = (3 * x + 1) // 2
            odd += 1
        else:
            c[odd] += 2**even
            even += 1
            x //= 2
    return c, start + 1


def wnorm(P):
    return sum(abs(x) * RHO**a for p in P for a, x in enumerate(p))


def lg(x):
    """Display only; every bound is checked as an exact rational comparison."""
    x = Q(x)
    return math.log2(x.numerator) - math.log2(x.denominator) if x else -math.inf


def image(P, m):
    return tuple(sum(x * 2**a * 3 ** (m - 1 - a) for a, x in enumerate(p)) for p in P)


def contact_series(P, fs, n):
    out = conv(P[0], [1], n)
    for j in (1, 2):
        out = [x + y for x, y in zip(out, conv(P[j], fs[j], n))]
    return out


def kernel(c, m, s=0):
    """Return the entire integral native contact lattice, via unimodular HNF."""
    n = 2 * m - 2 + s
    fs = {1: c, 2: conv(c, c, len(c))}
    cols = [(j, a) for j in (1, 2) for a in range(m - 1)]
    jt = fmpz_mat([[fs[j][ell - a] for ell in range(m, n)] for j, a in cols])
    h, u = jt.hnf(transform=True)
    need(u * jt == h and abs(u.det()) == 1, "full unimodular contact kernel")
    zero = [i for i in range(u.nrows()) if not any(h[i, j] for j in range(h.ncols()))]
    need(len(zero) + h.rank() == u.nrows(), "saturated kernel dimension")
    result = []
    for i in zero:
        P = [[0] * m for _ in range(3)]
        for k, (j, a) in enumerate(cols):
            P[j][a] = int(u[i, k])
        P[0] = [
            -sum(P[j][a] * fs[j][ell - a] for j, a in cols if a <= ell)
            for ell in range(m)
        ]
        result.append(P)
    return result


def check_basis(c, m, s, forms):
    full = kernel(c, m, s)
    flatten = lambda basis: fmpz_mat([[x for p in P for x in p] for P in basis])
    need(
        flatten(full).hnf() == flatten(forms).hnf(),
        "stored basis equals whole integral lattice",
    )


def planted(a, b, n):
    total, previous, blocks = 1, 0, []
    for x in half_clock(n):
        total += x
        e = total.bit_length() - 1
        need(total == 2**e, "literal half-clock staircase")
        blocks.append(e - previous)
        previous = e
    for k in range(a + 1, b):
        blocks[k] = 0
    blocks[a] = max(1, blocks[a])
    blocks[b] = max(1, blocks[b])
    c, e = [], 0
    for r in blocks:
        c.append(2**e * (2**r - 1))
        e += r
    return c
