"""Exact least raw l1 cost for one primitive three-row output direction.

Every output scalar is included. Two-dimensional Euclidean reduction bounds
the last coefficient to at most two; a piecewise-linear minimization handles
the other coefficient, with the zero-image line excluded explicitly.
"""

from fractions import Fraction
from math import gcd, isqrt
from random import Random

from forks import fork_data, history, image, xgcd


def dot(a, b):
    return sum((x * y for x, y in zip(a, b)))


def norm(a):
    return sum(map(abs, a))


def combine(a, b, x, y):
    return tuple((x * u + y * v for u, v in zip(a, b)))


def gauss(a, b):
    a, b = (tuple(a), tuple(b))
    ta, tb = ((1, 0), (0, 1))
    steps = 0
    while True:
        na, nb = (dot(a, a), dot(b, b))
        if not (na and nb):
            raise AssertionError('Exact obligation: na and nb')
        if nb < na:
            a, b, ta, tb = (b, a, tb, ta)
            na, nb = (nb, na)
        ab = dot(a, b)
        q = ab // na
        q = min((q, q + 1), key=lambda j: (abs(ab - j * na), abs(j)))
        if not q:
            if not 2 * abs(ab) <= na <= nb:
                raise AssertionError('Exact obligation: 2 * abs(ab) <= na <= nb')
            if not abs(ta[0] * tb[1] - ta[1] * tb[0]) == 1:
                raise AssertionError(
                    'Exact obligation: abs(ta[0] * tb[1] - ta[1] * tb[0]) == 1'
                )
            return (a, b, ta, tb, steps)
        b = combine(b, a, 1, -q)
        tb = combine(tb, ta, 1, -q)
        steps += 1


def breakpoints(a, b):
    """Integers sufficient to minimize ||j*a+b||_1, excluding one j."""
    out = {0, 1, -1}
    for x, y in zip(a, b):
        if x:
            q = -y // x
            out.update((q - 1, q, q + 1, q + 2))
    return sorted(out)


def setup(rows, z):
    F, G, K = map(tuple, rows)
    kap = K[0]
    if not (kap and K == (kap, -z * kap)):
        raise AssertionError('Exact obligation: kap and K == (kap, -z * kap)')
    e1, e2 = (F[0] * z + F[1], G[0] * z + G[1])
    E, u, v = xgcd(e1, e2)
    if not E:
        raise AssertionError('Exact obligation: E')
    a, b = (e1 // E, e2 // E)
    lam = (F[0] * G[1] - F[1] * G[0]) // E
    if not lam:
        raise AssertionError('Exact obligation: lam')
    A0 = u * F[0] + v * G[0]
    d, x, y = xgcd(lam, kap)
    kernel = (-kap * b // d, kap * a // d, lam // d)
    if not gcd(gcd(kernel[0], kernel[1]), kernel[2]) == 1:
        raise AssertionError(
            'Exact obligation: gcd(gcd(kernel[0], kernel[1]), kernel[2]) == 1'
        )
    if not all((sum((c * R[i] for c, R in zip(kernel, rows))) == 0 for i in (0, 1))):
        raise AssertionError(
            'Exact obligation: all((sum((c * R[i] for c, R in zip(kernel, rows))) == 0 for i in (0, 1)))'
        )
    return dict(
        rows=rows,
        z=z,
        E=E,
        u=u,
        v=v,
        a=a,
        b=b,
        lam=lam,
        A0=A0,
        d=d,
        x=x,
        y=y,
        kernel=kernel,
    )


def preimage(S, f):
    a, b = f
    if not gcd(a, b) == 1:
        raise AssertionError('Exact obligation: gcd(a, b) == 1')
    e = S['z'] * a + b
    if not e:
        raise AssertionError('Exact obligation: e')
    E, d, A0 = (S['E'], S['d'], S['A0'])
    h = gcd(d * e, E * a - A0 * e)
    scalar = E * d // h
    k = scalar * e // E
    if not scalar * e == E * k:
        raise AssertionError('Exact obligation: scalar * e == E * k')
    rhs = scalar * a - A0 * k
    if not rhs % d == 0:
        raise AssertionError('Exact obligation: rhs % d == 0')
    s, t = (S['x'] * (rhs // d), S['y'] * (rhs // d))
    w = (s * S['b'] + k * S['u'], -s * S['a'] + k * S['v'], t)
    if not tuple(
        (sum((c * R[i] for c, R in zip(w, S['rows']))) for i in (0, 1))
    ) == tuple((scalar * j for j in f)):
        raise AssertionError(
            "Exact obligation: tuple((sum((c * R[i] for c, R in zip(w, S['rows']))) for i in (0, 1))) == tuple((scalar * j for j in f))"
        )
    return (scalar, w, S['kernel'])


def least_cost(S, f):
    scalar, p, k = preimage(S, f)
    b1, b2, t1, t2, steps = gauss(p, k)
    candidates = []
    for w, tag in ((b1, t1), (b2, t2)):
        if tag[0]:
            candidates.append((norm(w), w, tag))
    best = min(candidates)
    g11, g12, g22 = (dot(b1, b1), dot(b1, b2), dot(b2, b2))
    determinant = g11 * g22 - g12 * g12
    jcap = isqrt(best[0] ** 2 * g11 // determinant)
    if not jcap <= 2:
        raise AssertionError('Exact obligation: jcap <= 2')
    checked = 0
    for j in range(-jcap, jcap + 1):
        jb2 = tuple((j * x for x in b2))
        for ell in breakpoints(b1, jb2):
            tag = combine(t1, t2, ell, j)
            if not tag[0]:
                continue
            w = combine(b1, b2, ell, j)
            item = (norm(w), w, tag)
            best = min(best, item)
            checked += 1
    cost, w, tag = best
    if tag[0] < 0:
        w, tag = (tuple((-x for x in w)), tuple((-x for x in tag)))
    raw = tuple((sum((c * R[i] for c, R in zip(w, S['rows']))) for i in (0, 1)))
    if not raw == tuple((scalar * tag[0] * x for x in f)):
        raise AssertionError(
            'Exact obligation: raw == tuple((scalar * tag[0] * x for x in f))'
        )
    if not gcd(gcd(*w[:2]), w[2]) == 1:
        raise AssertionError('Exact obligation: gcd(gcd(*w[:2]), w[2]) == 1')
    least_scalar = min(((norm(combine(p, k, 1, n)), n) for n in breakpoints(k, p)))
    return dict(
        primitive=f,
        cost=cost,
        weights=w,
        least_output_scalar=scalar,
        optimal_scalar_multiple=tag[0],
        output_scalar=scalar * tag[0],
        least_scalar_cost=least_scalar[0],
        gauss_steps=steps,
        last_coefficient_cap=jcap,
        checked=checked,
    )


def brute_directions(S, C):
    out = {}
    for u in range(-C, C + 1):
        for v in range(-C + abs(u), C - abs(u) + 1):
            rem = C - abs(u) - abs(v)
            for t in range(-rem, rem + 1):
                w = (u, v, t)
                A, B = (sum((c * R[i] for c, R in zip(w, S['rows']))) for i in (0, 1))
                e = S['z'] * A + B
                if not e:
                    continue
                h = gcd(A, B)
                if e < 0:
                    h = -h
                f = (A // h, B // h)
                out[f] = min(out.get(f, C + 1), norm(w))
    return out


def fixtures():
    out = []
    for z, d, abc in (
        (28, 1, (20, 43, 60)),
        (704, 1, (13, 22, 46)),
        (28, 1, (6, 43, 60)),
    ):
        H = history(z, 3, 5000)
        R = fork_data(H, 3, d, *abc)
        a, b, c = abc
        K = image(
            H, [a, b, b + 1, c + 1], [R['alpha'], -R['alpha'], -R['beta'], R['beta']], d
        )
        S = setup([R['F'], R['G'], K], z)
        brute = brute_directions(S, 12)
        outputs = []
        for f, cost in brute.items():
            exact = least_cost(S, f)
            if not exact['cost'] == cost:
                raise AssertionError((z, abc, f, cost, exact))
            if exact['optimal_scalar_multiple'] > 1:
                outputs.append(exact)
        outputs.sort(
            key=lambda r: (-Fraction(r['least_scalar_cost'], r['cost']), r['cost'])
        )
        out.append(
            dict(
                seed=z,
                d=d,
                starts=abc,
                rows=S['rows'],
                kernel=S['kernel'],
                exact_directions_checked=len(brute),
                scalar_gap_examples=outputs[:3],
            )
        )
        print(
            'fixture',
            z,
            abc,
            'directions',
            len(brute),
            'nonleast scalars',
            len(outputs),
            flush=True,
        )
        if z == 704:
            for f in (
                (204853720644603, -101831257944640),
                (3275010783074691, 235417929111488),
            ):
                result = least_cost(S, f)
                out[-1].setdefault('known_powers', []).append(result)
                print('known pure', result, flush=True)
    return out


def random_checks():
    rng = Random(4317)
    counts = 0
    for _ in range(60):
        z = rng.randrange(2, 30)
        kap = rng.randrange(1, 100)
        F = [rng.randrange(-50, 51) for _ in range(2)]
        G = [rng.randrange(-50, 51) for _ in range(2)]
        if F[0] * G[1] == F[1] * G[0]:
            continue
        S = setup([F, G, [kap, -z * kap]], z)
        for f, cost in brute_directions(S, 6).items():
            R = least_cost(S, f)
            if not R['cost'] == cost:
                raise AssertionError((S, f, cost, R))
            counts += 1
    return counts
