from collections import defaultdict
from fractions import Fraction as F
import math
from .checks import check
from .polynomials import clean, gradient, norm2, orbit, parse, product


def zero_projection(v, vf, xs):
    z = defaultdict(int, {x: w for (t, x), w in v.items() if t == 0 and x > 0})
    N = len(xs)
    for (t, x), w in vf.items():
        if 0 <= t < N and x > xs[t]:
            z[x - xs[t]] += w
    return clean(z)


def zero_run(name, n, oldN, newN, rows, frozen):
    h, den = parse(rows)
    xs = orbit(n, newN)
    old = F(norm2(h) + norm2(product(h, xs[:oldN])), den * den)
    g = product(h, xs)
    forced = F(norm2(h) + norm2(g), den * den)
    b = gradient(h, g, xs)
    bg = product(b, xs)
    b0 = {x: v for (t, x), v in b.items() if t == 0}
    check('b0 == zero_projection(h, g, xs)', b0 == zero_projection(h, g, xs))
    W = defaultdict(int)
    W[0, 0] = 1
    for i, x in enumerate(xs):
        for j, y in enumerate(xs):
            W[i - j, x - y] += 1
    modes = sorted((k for k in W if k[0] > 0))
    m = len(modes)
    lam = newN + 1
    Q = frozen['proposal_denominator']
    cs = frozen['time_proposal_numerators']
    check('Q == 100000000 and len(cs) == m + 1', Q == 100000000 and len(cs) == m + 1)
    hp = defaultdict(int, {k: Q * v for k, v in h.items()})
    for k, c in zip(modes, cs[:-1]):
        hp[k] += den * c
    for k, v in b.items():
        hp[k] += cs[-1] * v
    hp = clean(hp)
    gp = product(hp, xs)
    Z = zero_projection(hp, gp, xs)
    hn = defaultdict(int, {k: lam * v for k, v in hp.items()})
    for x, v in Z.items():
        hn[0, x] -= v
    hn = clean(hn)
    gn = product(hn, xs)
    finalden = den * Q * lam
    value = F(norm2(hn) + norm2(gn), finalden * finalden)
    before_zero = F(norm2(hp) + norm2(gp), den * den * Q * Q)
    check(
        'value == before_zero - F(norm2(Z), lam * den * den * Q * Q)',
        value == before_zero - F(norm2(Z), lam * den * den * Q * Q),
    )
    check('zero_projection(hn, gn, xs) == {}', zero_projection(hn, gn, xs) == {})
    check('hn[0, 0] == finalden', hn[0, 0] == finalden)
    check(
        'all((t > 0 or (t == 0 and x >= 0) for t, x in hn))',
        all((t > 0 or (t == 0 and x >= 0) for t, x in hn)),
    )
    check('value < forced', value < forced)
    row_l1 = F(sum((abs(v) for (t, x), v in hn.items() if t == 0 and x > 0)), finalden)
    return dict(
        name=name,
        source=n,
        old_cut=oldN,
        new_cut=newN,
        old=str(old),
        forced=str(forced),
        before_zero=str(before_zero),
        final=str(value),
        unpaid=str(value - old),
        old_decimal=float(old),
        forced_decimal=float(forced),
        final_decimal=float(value),
        unpaid_decimal=float(value - old),
        time_modes=m,
        zero_modes=len(Z),
        full_gradient_terms=len(b),
        final_terms=len(hn),
        final_product_terms=len(gn),
        full_last_time=max((t for t, x in gn)),
        zero_row_l1=str(row_l1),
        zero_row_outer_by_l1=bool(row_l1 < 1),
        proposal_denominator=Q,
        time_proposal_numerators=cs,
        zero_gradient_exactly_vanishes=True,
    )
