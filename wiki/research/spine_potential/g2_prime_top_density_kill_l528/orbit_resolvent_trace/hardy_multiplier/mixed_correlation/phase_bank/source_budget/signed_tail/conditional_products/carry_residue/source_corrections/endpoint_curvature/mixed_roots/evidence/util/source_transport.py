"""Exact first tests for successor densities and fixed-point anchoring.

Only finite Laurent-polynomial identities, explicit forcing failures and
closed-form moment checks are asserted. No quadrature decides a sign.
"""

from __future__ import annotations

from collections import defaultdict
from fractions import Fraction
from math import comb


def add(*items):
    out = defaultdict(int)
    for p in items:
        for k, v in p.items():
            out[k] += v
    return {k: v for k, v in out.items() if v}


def scale(p, c):
    return {k: c * v for k, v in p.items() if c * v}


def shift(p, t=0, x=0):
    return {(i + t, j + x): v for (i, j), v in p.items()}


def spatial(p, a):
    return {(i, a * j): v for (i, j), v in p.items()}


def mul(p, q):
    out = defaultdict(int)
    for (i, j), v in p.items():
        for (k, l), w in q.items():
            out[i + k, j + l] += v * w
    return {k: v for k, v in out.items() if v}


def bar(p):
    return {(-i, -j): v for (i, j), v in p.items()}


def square(p):
    return mul(p, bar(p))


def root(p, m):
    return {k: v for k, v in p.items() if k[1] % m == 0}


def real(p):
    return add(p, bar(p))  # Twice the real part.


ONE = {(0, 0): 1}


def step(x, a=3, c=1):
    return (a * x + c) // 2 if x % 2 else x // 2


def history(n, N, a=3, c=1):
    xs = [n]
    for _ in range(N):
        xs.append(step(xs[-1], a, c))
    return xs


def check_source(n, N, a=3, c=1):
    xs = history(n, N, a, c)
    F = dict.fromkeys(enumerate(xs[:-1]), 1)
    Q = {(t + 1, x): 1 for t, x in enumerate(xs[1:])}
    Fnew = add(Q, {(0, n): 1})
    if Fnew != add(F, {(N, xs[-1]): 1}):
        raise AssertionError('Both endpoints must agree')
    E = {(t, x // 2): 1 for t, x in enumerate(xs[:-1]) if x % 2 == 0}
    O = {(t, (x - 1) // 2): 1 for t, x in enumerate(xs[:-1]) if x % 2}
    odd = shift(spatial(O, a), x=(a + c) // 2)
    if shift(add(E, odd), t=1) != Q:
        raise AssertionError('Exact parity transport failed')
    levels = 0
    for q in range(4):
        for r in range(3):
            m = 2**q * a**r
            # a_m is the predecessor refinement with u^2 removed.
            aa = add(ONE, root(add(square(E), square(O)), m))
            if spatial(aa, 2) != add(ONE, root(square(F), 2 * m)):
                raise AssertionError('Predecessor refinement mismatch')
            bb = add(ONE, root(square(E), m), root(square(odd), m))
            jj = root(real(mul(E, bar(odd))), m)
            ee = add(ONE, root(real(shift(Q, x=-n)), m))
            target = add(ONE, root(square(Fnew), m))
            if add(bb, jj, ee) != target:
                raise AssertionError('Nonlinear density decomposition failed')
            if add(bb, jj) != add(ONE, root(square(Q), m)):
                raise AssertionError('Joining denominator is not the true density')
            levels += 1

    # y=(a-2)x+c turns the odd affine fixed point into zero.
    ys = [(a - 2) * x + c for x in xs]
    D = {(t, 0): 1 for t in range(N)}
    H = add(dict.fromkeys(enumerate(ys[:-1]), 1), scale(D, -1))
    Hminus = {k: v * (-1) ** k[1] for k, v in H.items()}
    middle = add(shift(add(H, scale(Hminus, -1)), x=c), spatial(add(H, Hminus), a))
    endpoint = add({(0, 2 * ys[0]): 1}, {(0, 0): -1})
    terminal = add({(N, 2 * ys[-1]): -1}, {(N, 0): 1})
    rhs = add(endpoint, terminal, scale(shift(middle, t=1), Fraction(1, 2)))
    if spatial(H, 2) != rhs:
        raise AssertionError('Anchored exact forcing lost an endpoint')
    for q in range(1, 8):
        m = 2**q
        marked = {(t, y): 1 for t, y in enumerate(ys[:-1]) if y % m == 0}
        rhs = add(
            root(square(dict.fromkeys(enumerate(ys[:-1]), 1)), m),
            square(D),
            scale(real(mul(marked, bar(D))), -1),
        )
        if root(square(H), m) != rhs:
            raise AssertionError('Anchored residue rows mismatch')
    return dict(
        source=n,
        N=N,
        a=a,
        c=c,
        levels=levels,
        endpoints=True,
        successor_densities=True,
        anchored_forcing=True,
    )


def moment(xs):
    pairs = defaultdict(int)
    for i, x in enumerate(xs):
        for j, y in enumerate(xs):
            pairs[i + j, x + y] += 1
    return sum(v * v for v in pairs.values())


def moments_controls():
    out = []
    for L in [4, 8, 16, 32, 64]:
        d, A = 3, 100
        line = [4 * (A + d * i) + 1 for i in range(L)]
        B = A + d * L
        quad = [4 * (B + d * i + i * i) + 1 for i in range(L)]
        E = moment(line + quad)
        P = (E - (2 * (2 * L) ** 2 - 2 * L)) // 4
        if comb(L, 3) > P or moment(quad) != 2 * L * L - L:
            raise AssertionError('Collision/dispersion moment mismatch')
        if not all(
            2 * (y + 1) <= 3 * (x + 1) for x, y in zip(line + quad, (line + quad)[1:])
        ):
            raise AssertionError('Height control failed')
        if not all((x + 1) % 4 == 2 for x in line + quad):
            raise AssertionError('Depth-one control failed')
        out.append(
            dict(
                L=L,
                pair_collisions=P,
                line_lower=comb(L, 3),
                quadratic_fourth=2 * L * L - L,
            )
        )
    return out


def anchored_moment(xs, a=3, c=1, q=1):
    N = len(xs)
    ys = [(a - 2) * x + c for x in xs]
    if len(set(ys)) != N or min(ys) <= 0:
        return dict(distinct_positive=False)
    selected = [t for t, y in enumerate(ys) if y % (2**q) == 0]
    index = {y: j for j, y in enumerate(ys)}
    R = sum(
        0 <= i + t - index.get(y + ys[t], 10 * N) < N
        for t in selected
        for i, y in enumerate(ys)
    )
    P = dict.fromkeys(enumerate(ys), 1)
    D = {(t, 0): 1 for t in range(N)}
    H = add(P, scale(D, -1))
    W = add(root(square(P), 2**q), square(D))
    actual = root(square(H), 2**q)

    def square_constant(p):
        return sum(v * p.get((-i, -j), 0) for (i, j), v in p.items())

    delta = square_constant(actual) - square_constant(W)
    if delta != 2 * N * len(selected) - 4 * R:
        raise AssertionError('Anchored collision expansion mismatch')
    return dict(
        distinct_positive=True, N=N, q=q, selected=len(selected), R=R, delta=delta
    )


def weak_anchor_certificates():
    rows = []
    for name, xs in [
        ('actual10', history(10, 5)[:-1]),
        ('wrong_forcing', [2, 4, 1, 6, 8]),
    ]:
        row = anchored_moment(xs)
        lam = Fraction(1, 2**24)
        N = len(xs)
        rem = ((4 * N * N * lam) ** 3 + (2 * N * N * lam) ** 3) / (
            3 * (1 - 4 * N * N * lam)
        )
        center = -Fraction(row['delta'], 2) * lam * lam
        lo, hi = center - rem, center + rem
        if (name == 'actual10' and not hi < 0) or (
            name == 'wrong_forcing' and not lo > 0
        ):
            raise AssertionError('Weak anchored sign is not certified')
        rows.append(
            dict(
                control=name,
                states=xs,
                **row,
                lambda_=str(lam),
                lower=str(lo),
                upper=str(hi),
                sign='negative' if hi < 0 else 'positive',
            )
        )
    return rows


def collect():
    controls = [
        (27, 70, 3, 1),
        (9, 8, 3, 1),
        (1, 12, 3, 1),
        (2**10, 16, 3, 1),
        (1, 12, 3, -1),
        (5, 15, 3, -1),
        (17, 23, 3, -1),
        (7, 20, 5, 1),
    ]
    controls += [((4**j - 1) // 3, 2 * j + 3, 3, 1) for j in [2, 4, 8]]
    rows = [check_source(*row) for row in controls]
    failures = []
    for name, xs in [
        ('product', [1, 3, 4, 6]),
        ('shallow_product', [33, 41, 45, 53]),
        ('quadratic', [4 * (t + 5) ** 2 + 1 for t in range(8)]),
        ('formal', [1, 1, 2, 1, 1, 2]),
    ]:
        t = next(i for i, (x, y) in enumerate(zip(xs, xs[1:])) if step(x) != y)
        failures.append(dict(name=name, t=t, given=xs[t + 1], forced=step(xs[t])))
    anchor_rows = []
    for name, n, N, a, c in [
        ('ternary27', 27, 70, 3, 1),
        ('ternary9', 9, 6, 3, 1),
        ('powers', 1024, 10, 3, 1),
        ('odd8', (4**8 - 1) // 3, 17, 3, 1),
        ('quinary7', 7, 20, 5, 1),
    ]:
        for q in range(4):
            anchor_rows.append(
                dict(control=name, **anchored_moment(history(n, N, a, c)[:-1], a, c, q))
            )
    result = dict(
        originals=rows,
        nonorbit_failures=failures,
        collision_dispersion=moments_controls(),
        anchor_moments=anchor_rows,
        weak_anchor=weak_anchor_certificates(),
        standing='exact finite checks only',
    )
    return result
