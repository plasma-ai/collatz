"""Exact all-scale paired resolvent bounds from integer orbit moments.

Gauss gives a lower bound to E(1+lambda*Y)^(-1), and left Radau
an upper bound. The rational functions are constructed directly, without
root evaluation. Polynomial positivity uses exact Bernstein coefficients.
"""

from phase_guard import require
from math import comb
from flint import fmpq, fmpq_mat, fmpq_poly, ctx
from phase_moments import moment_gap
from phase_orbits import orbit

ctx.threads = 1


def rule(mu, m, shift):
    A = fmpq_mat([[mu[i + j + shift] for j in range(m)] for i in range(m)])
    rhs = fmpq_mat([[-mu[i + m + shift]] for i in range(m)])
    cc = A.solve(rhs)
    pp = [cc[i, 0] for i in range(m)] + [fmpq(1)]
    require(
        all(
            (
                sum((pp[j] * mu[i + j + shift] for j in range(m + 1))) == 0
                for i in range(m)
            )
        ),
        'all((sum((pp[j] * mu[i + j + shift] for j in range(m + 1))) == 0 for i in range(m)))',
    )
    den = fmpq_poly([(-1) ** i * pp[m - i] for i in range(m + 1)])
    require(all((a > 0 for a in den.coeffs())), 'all((a > 0 for a in den.coeffs()))')
    top = m - 1 + shift
    num = fmpq_poly(
        [
            sum((den[i] * (-1) ** (k - i) * mu[k - i] for i in range(k + 1)))
            for k in range(top + 1)
        ]
    )
    require(
        all(
            (
                sum(
                    (den[i] * (-1) ** (k - i) * mu[k - i] for i in range(min(k, m) + 1))
                )
                == (num[k] if k <= top else 0)
                for k in range(2 * m + shift)
            )
        ),
        'all((sum((den[i] * (-1) ** (k - i) * mu[k - i] for i in range(min(k, m) + 1))) == (num[k] if k <= top else 0) for k in range(2 * m + shift)))',
    )
    return (num, den)


def subtract(r1, r2):
    a, b = r1
    c, d = r2
    return (a * d - c * b, b * d)


def scale(a, r):
    return (a * r[0], r[1])


def evaluate(r, lam):
    return r[0](lam) / r[1](lam)


def bernstein(poly):
    d = poly.degree()
    return [
        sum((poly[i] * fmpq(comb(k, i), comb(d, i)) for i in range(k + 1)))
        for k in range(d + 1)
    ]


def split(bb):
    rows = [bb]
    while len(rows[-1]) > 1:
        rows.append([(a + b) / 2 for a, b in zip(rows[-1][:-1], rows[-1][1:])])
    return ([r[0] for r in rows], [r[-1] for r in rows[::-1]])


def positive_unit(poly, maxdepth=12):
    van = 0
    while poly and poly[0] == 0:
        poly = fmpq_poly(poly.coeffs()[1:])
        van += 1
    if not poly:
        return dict(status='zero', vanishing=van, leaves=0)
    bb = bernstein(poly)
    stack = [(bb, 0)]
    leaves = 0
    deepest = 0
    while stack:
        b, d = stack.pop()
        deepest = max(deepest, d)
        if min(b) > 0:
            leaves += 1
            continue
        if max(b) < 0:
            return dict(status='negative_subinterval', vanishing=van, depth=d)
        if d == maxdepth:
            return dict(status='undecided', vanishing=van, depth=d)
        l, r = split(b)
        stack.extend([(r, d + 1), (l, d + 1)])
    return dict(status='strictly_positive', vanishing=van, leaves=leaves, depth=deepest)


def moments(N, maxr):
    xs = orbit(18, N)
    vals = [dict(r=0, actual=1, generic=1, gap=0)]
    vals.extend((moment_gap(xs, r) for r in range(1, maxr + 1)))
    return vals


def make_rules(vals, m):
    return {
        name: [rule([fmpq(v[name]) for v in vals], m, shift) for shift in [0, 1]]
        for name in ['actual', 'generic']
    }


def run():
    out = []
    allrules = {}
    for N, m in [(4, 24), (7, 8), (8, 8)]:
        vv = moments(N, 2 * m)
        rr = make_rules(vv, m)
        allrules[N] = rr
        lower = subtract(rr['actual'][0], rr['generic'][1])
        upper = subtract(rr['actual'][1], rr['generic'][0])
        row = dict(
            N=N,
            order=m,
            lower_positive=positive_unit(lower[0]),
            upper_negative=positive_unit(-upper[0]),
            approx_lambda1=[float(evaluate(r, fmpq(1))) for r in [lower, upper]],
        )
        key = 'lower_positive' if N == 8 else 'upper_negative'
        require(
            row[key]['status'] == 'strictly_positive',
            "row[key]['status'] == 'strictly_positive'",
        )
        out.append(row)
    lower8 = subtract(allrules[8]['actual'][0], allrules[8]['generic'][1])
    upper4 = subtract(allrules[4]['actual'][1], allrules[4]['generic'][0])
    lower = subtract(lower8, upper4)
    row = dict(window=[4, 8], paired_increment_positive=positive_unit(lower[0]))
    require(
        row['paired_increment_positive']['status'] == 'strictly_positive',
        "row['paired_increment_positive']['status'] == 'strictly_positive'",
    )
    out.append(row)
    lower4 = subtract(allrules[4]['actual'][0], allrules[4]['generic'][1])
    upper7 = subtract(allrules[7]['actual'][1], allrules[7]['generic'][0])
    loss = subtract(lower4, upper7)
    row = dict(window=[4, 7], paired_increment_negative=positive_unit(loss[0]))
    require(
        row['paired_increment_negative']['status'] == 'strictly_positive',
        "row['paired_increment_negative']['status'] == 'strictly_positive'",
    )
    out.append(row)
    return out
