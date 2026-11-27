"""Exact balanced-word, source-quotient and literal-fold calculations."""

from fractions import Fraction as Q
from math import gcd
from sympy import Poly, QQ, invert, symbols
from .common import need

T = symbols("T")


def numerator(w, m=3):
    n = 0
    s = 0
    for j, a in enumerate(w):
        n += m ** (len(w) - 1 - j) * 2**s
        s += a
    return n


def literal(w, m=3, b=1):
    x = Q(b * numerator(w, m), 2 ** sum(w) - m ** len(w))
    xs = []
    for a in w:
        xs.append(x)
        x = (m * x + b) / 2**a
    need(x == xs[0], "x == xs[0]")
    need(
        all((x.numerator % 2 and x.denominator % 2 for x in xs)),
        "all((x.numerator % 2 and x.denominator % 2 for x in xs))",
    )
    return xs


def fold(w):
    d = gcd(len(w), sum(w))
    k, a = (len(w) // d, sum(w) // d)
    cs = [Q(0)] * k
    s = 0
    for j, z in enumerate(w):
        q, r = divmod(k * s - a * j, k)
        cs[r] += Q(2) ** q
        s += z
    cores = []
    heights = []
    for c in cs:
        n = c.numerator
        v = (n & -n).bit_length() - 1
        cores.append(n >> v)
        heights.append(v - (c.denominator.bit_length() - 1))
    rec = dict(
        w=w,
        counts=(len(w), sum(w)),
        reduced=(k, a),
        coefficients=list(map(str, cs)),
        odd_cores=cores,
    )
    if len(set(cores)) == 1:
        H = [heights[-a * j % k] + (a * j + k - 1) // k for j in range(k)]
        v = [H[(j + 1) % k] - H[j] + (a if j == k - 1 else 0) for j in range(k)]
        rec.update(target=v, positive=min(v) > 0, core=cores[0], source_scale_two=H[0])
    return rec


def pi(w):
    need(gcd(len(w), sum(w)) == 1, "gcd(len(w), sum(w)) == 1")
    k, a = (len(w), sum(w))
    s = 0
    ans = 0
    for j, z in enumerate(w):
        q, r = divmod(k * s - a * j, k)
        ans += Q(2) ** q * T**r
        s += z
    return Poly(ans, T, domain=QQ)


def quotient(w, v, m):
    k, a = (len(w), sum(w))
    mod = Poly(T**k - 2, T, domain=QQ)
    beta = Poly(T**a - m, T, domain=QQ).rem(mod)
    eta = ((pi(v) - pi(w)) * invert(beta, mod)).rem(mod)
    need(
        (eta * beta - (pi(v) - pi(w))).rem(mod).is_zero,
        "(eta * beta - (pi(v) - pi(w))).rem(mod).is_zero",
    )
    return str(eta.as_expr())


def source_quotient(w, m, b):
    d = gcd(len(w), sum(w))
    k, a = (len(w) // d, sum(w) // d)
    mod = Poly(T**k - 2, T, domain=QQ)
    beta = Poly(T**a - m, T, domain=QQ).rem(mod)
    xs = literal(w, m, b)
    pi_expr = eta_expr = 0
    s = 0
    for j, z in enumerate(w):
        q, r = divmod(k * s - a * j, k)
        term = Q(2) ** q * T**r
        pi_expr += term
        eta_expr += xs[j] * term / Q(b)
        s += z
    p = Poly(pi_expr, T, domain=QQ)
    e = Poly(eta_expr, T, domain=QQ)
    need((beta * e - p).rem(mod).is_zero, "(beta * e - p).rem(mod).is_zero")
    need(
        ((p * invert(beta, mod)).rem(mod) - e).is_zero,
        "((p * invert(beta, mod)).rem(mod) - e).is_zero",
    )
    return dict(
        degree=k,
        beta=str(beta.as_expr()),
        pi=str(p.as_expr()),
        eta=str(e.as_expr()),
        eta_denominators=[int(z.q) for z in e.all_coeffs()],
    )


def balanced_checks():
    count = 0
    for k in range(1, 201):
        for a in range(k, 3 * k + 1):
            for rho in range(k if k <= 25 else 1):
                w = tuple(
                    (((j + 1) * a + rho) // k - (j * a + rho) // k for j in range(k))
                )
                d = gcd(k, a)
                for m in (3, 5):
                    D = 2**a - m**k
                    D0 = 2 ** (a // d) - m ** (k // d)
                    expected = abs(D // D0)
                    need(
                        gcd(numerator(w, m), abs(D)) == expected,
                        "gcd(numerator(w, m), abs(D)) == expected",
                    )
                    count += 1
    return count


def run():
    controls = [
        ("retained", (1,) * 12 + (2, 3, 7), 3, 1),
        ("eight", (1, 1, 3, 1, 1, 2, 1, 3), 3, 1),
        ("minus5", (1, 2), 3, -1),
        ("minus17", (1, 1, 1, 2, 1, 1, 4), 3, -1),
        ("five13", (1, 1, 5), 5, 1),
        ("five17", (1, 3, 3), 5, 1),
        ("five1", (1, 4), 5, 1),
        ("offset59", (1, 2, 1, 2, 1, 3), 3, 59),
    ]
    folds = []
    for name, w, m, b in controls:
        rec = fold(w)
        rec.update(name=name, m=m, b=b, source_q=literal(w, m, b)[0].denominator)
        folds.append(rec)
        if gcd(len(w), sum(w)) == 1:
            rep = fold(w * 3)
            need(rep["target"] == list(w), "rep['target'] == list(w)")
            rep.update(
                name=name + "_displayed_repeat",
                m=m,
                b=b,
                note="same original primitive cycle; not a rank decrease",
            )
            folds.append(rep)
    formal_source = pi((4, 1, 2))
    mod = Poly(T**3 - 2, T, domain=QQ)
    beta = Poly(4 * T - 5, T, domain=QQ)
    move = Poly(Q(3, 8) * T**2, T, domain=QQ)
    after = formal_source + (beta * move).rem(mod)
    need(
        after == Poly(4 + T + T**2 / 8, T, domain=QQ),
        "after == Poly(4 + T + T ** 2 / 8, T, domain=QQ)",
    )
    need(
        after.mul_ground(Q(1, 4)) == pi((-2, 5, 4)),
        "after.mul_ground(Q(1, 4)) == pi((-2, 5, 4))",
    )
    data = dict(
        folds=folds,
        eta_115_to_133=quotient((1, 1, 5), (1, 3, 3), 5),
        balanced_checks=balanced_checks(),
        source_quotients={name: source_quotient(w, m, b) for name, w, m, b in controls},
        m5_single_term=dict(
            source_word=(4, 1, 2),
            before=str(formal_source.as_expr()),
            beta=str(beta.as_expr()),
            eta=str(move.as_expr()),
            after=str(after.as_expr()),
            decoded_after_normalization=(-2, 5, 4),
        ),
    )
    u = (1, 1, 3, 1, 1, 2, 1, 3)
    v = (1, 2, 1, 2, 1, 2, 2, 2)
    need(
        numerator(v) == 81 * numerator(u) - 620 * (2**13 - 3**8),
        "numerator(v) == 81 * numerator(u) - 620 * (2 ** 13 - 3 ** 8)",
    )
    data["same_count_unit_descent"] = dict(
        source=u,
        target=v,
        N_source=numerator(u),
        N_target=numerator(v),
        D=1631,
        unit=81,
        determinant_correction=-620,
    )
    return data
