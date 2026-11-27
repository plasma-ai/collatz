"""Exact source and lattice utilities shared by L3350--L3352 evidence."""

from __future__ import annotations

from fractions import Fraction as F
from math import gcd, lcm

from flint import fmpq, fmpq_mat, fmpz_mat

from tools import Checker

CHECKER = Checker(quiet=True)


def check(ok, message):
    if not CHECKER.check(message, bool(ok)):
        raise RuntimeError(message)


def fq(x):
    return F(int(x.numerator), int(x.denominator))


def qm(rows):
    if not rows:
        return fmpq_mat(0, 0)
    return fmpq_mat([[fmpq(F(x).numerator, F(x).denominator) for x in r] for r in rows])


def v2(x):
    x = abs(int(x))
    if not x:
        raise ValueError('valuation of zero')
    return (x & -x).bit_length() - 1


def odd(x):
    x = abs(int(x))
    return x >> v2(x) if x else 0


def orbit_source(seed, count, a=3, eta=1):
    """Include the whole even run at every ordinal through count."""
    f, clock, states = [0] * (count + 1), [], []
    x, m, j = seed, 0, 0
    while m <= count:
        check(x > 0, 'control orbit remains positive')
        if x % 2:
            clock.append(j)
            states.append((a - 2) * x + eta)
            x = (a * x + eta) // 2
            m += 1
        else:
            f[m] += eta * 2**j
            j += 1
            x //= 2
    return f, clock, states


def word_source(word, count, eta=1):
    f, clock = [0] * (count + 1), []
    m = j = 0
    for bit in word:
        if bit:
            clock.append(j)
            m += 1
            if m > count:
                return f, clock
        else:
            f[m] += eta * 2**j
            j += 1
    raise ValueError('word must complete the requested odd ordinal')


def convolution(p, f, length):
    return [
        sum((F(p[ell]) * f[k - ell] for ell in range(min(k + 1, len(p)))), F(0))
        for k in range(length)
    ]


def image(p, c, n, a):
    return (
        sum(F(x) * 2**ell * a ** (n - ell) for ell, x in enumerate(p)),
        sum(F(x) * 2**ell * a ** (n - ell) for ell, x in enumerate(c)),
    )


def dot(p, q, n, a):
    return sum(
        F(x) * y * (2**ell * a ** (n - ell)) ** 2
        for ell, (x, y) in enumerate(zip(p, q))
    )


def norm2(p, n, a):
    return dot(p, p, n, a)


def current(f, a, bank):
    w = [F(bank + f[0])]
    for coefficient in f[1:]:
        w.append(F(a, 2) * w[-1] + coefficient)
    return w


def hankel(f, n):
    return fq(qm([[f[i + j + 1] for j in range(n)] for i in range(n)]).det())


def quadratic(x, y, metric):
    return sum(F(x[i]) * fq(metric[i, j]) * y[j] for i in range(2) for j in range(2))


def gauss(basis, metric):
    u, v = [list(r) for r in basis]
    for _ in range(10000):
        uu, vv = quadratic(u, u, metric), quadratic(v, v, metric)
        if vv < uu:
            u, v, uu = v, u, vv
        uv = quadratic(u, v, metric)
        if 2 * abs(uv) <= uu:
            return u, v
        nearest = uv / uu + F(1, 2)
        k = nearest.numerator // nearest.denominator
        v = [v[i] - k * u[i] for i in range(2)]
    raise RuntimeError('Gauss reduction did not terminate')


def root_geometry(alpha, beta, gamma, metric, bank, a):
    """Metric bounds on an arbitrary dyadic Hermite image lattice."""
    g = gcd(alpha * bank + beta, gamma)
    c = alpha * gamma // g
    root = [c, -c * bank]
    check(root[0] % alpha == 0, 'root slope lies in the Hermite lattice')
    check(
        (root[1] - root[0] // alpha * beta) % gamma == 0,
        'root intercept lies in the lattice',
    )
    root2 = quadratic(root, root, metric)
    z2 = quadratic([bank, 1], [bank, 1], metric.inv())
    area2 = (alpha * gamma) ** 2 * fq(metric.det())
    check(area2 == root2 * g**2 / z2, 'root ideal and metric area identity')
    reduced = gauss([[a * alpha, a * beta], [0, gamma]], metric)
    selected = reduced[0] if reduced[0][1] % a else reduced[1]
    check(
        selected[0] % a == 0 and selected[1] % a != 0,
        'selected vector has primitive guard',
    )
    minimum2 = quadratic(selected, selected, metric)
    check(g**2 / z2 <= minimum2, 'guarded perpendicular lower bound')
    check(
        minimum2 <= g**2 / z2 + F(a * a, 4) * root2, 'guarded nearest-root upper bound'
    )
    first = gauss([[alpha, beta], [0, gamma]], metric)[0]
    check(
        quadratic(first, first, metric) <= root2, 'first minimum is no longer than root'
    )
    return c, g, selected, minimum2


def lattice(f, n, a):
    """Complete integer kernel, image, odd saturation and unique-lift metric."""
    rows = [[f[k - ell] for ell in range(n + 1)] for k in range(n + 1, 2 * n)]
    if rows:
        cancellation = fmpz_mat(rows)
        transformed, change = cancellation.transpose().lll(transform=True)
        check(
            change * cancellation.transpose() == transformed,
            'integer kernel transformation',
        )
        zero = [
            i for i in range(n + 1) if not any(transformed[i, j] for j in range(n - 1))
        ]
        kernel = fmpz_mat([[change[i, j] for j in range(n + 1)] for i in zero])
        check(
            kernel * cancellation.transpose() == fmpz_mat(2, n - 1), 'kernel equations'
        )
    else:
        kernel = fmpz_mat([[1, 0], [0, 1]])
    check(kernel.nrows() == 2, 'normal-cut kernel dimension')
    smith = kernel.snf()
    check(smith[0, 0] == smith[1, 1] == 1, 'integer kernel saturation')
    polynomials = [[int(kernel[i, j]) for j in range(n + 1)] for i in range(2)]
    constants = [convolution(p, f, n + 1) for p in polynomials]
    images = qm([image(p, c, n, a) for p, c in zip(polynomials, constants)])
    check(images.det() != 0, 'normal-cut image has rank two')
    integer_images = fmpz_mat([[int(images[i, j]) for j in range(2)] for i in range(2)])
    hermite = integer_images.hnf()
    h1, h12, h2 = int(hermite[0, 0]), int(hermite[0, 1]), int(hermite[1, 1])
    alpha, gamma = 2 ** v2(h1), 2 ** v2(h2)
    beta = h12 * pow(h1 // alpha, -1, gamma) % gamma if gamma > 1 else 0
    for x, y in ((alpha, beta), (0, gamma)):
        s = F(x, h1)
        t = (y - s * h12) / h2
        check(s.denominator % 2 and t.denominator % 2, 'saturated basis has odd lift')
    weighted = qm(
        [[x * 2**ell * a ** (n - ell) for ell, x in enumerate(p)] for p in polynomials]
    )
    gram = weighted * weighted.transpose()
    inverse = images.inv()
    metric = inverse * gram * inverse.transpose()
    return kernel, images, metric, (alpha, beta, gamma)


def root_polynomial(f, n, a, bank):
    kernel, images, metric, sat = lattice(f, n, a)
    lifted = qm([[1, -bank]]) * images.inv() * fmpq_mat(kernel)
    p = [fq(lifted[0, ell]) for ell in range(n + 1)]
    denominator = lcm(*(x.denominator for x in p))
    return p, 2 ** v2(denominator), metric, sat
