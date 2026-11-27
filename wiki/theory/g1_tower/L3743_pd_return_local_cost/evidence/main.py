"""Exact global-pd certificates for two literal positive integer sources.

Default and --quick agree; standard library and tools; writes nothing.
A rational tail envelope certifies the entire future after the finite scan.
Both examples reach one and are not divergent H1 counterexamples.
"""

from tools import Checker, evidence_parser

checker = Checker(quiet=True)
evidence_parser(__doc__).parse_args()


def check(name, condition):
    checker.check(name, condition)
    if not condition:
        raise ValueError(name)


from fractions import Fraction as F


def depth(n):
    return (n + 1 & -(n + 1)).bit_length() - 1


def envelope(n, t, sigma):
    lhs = (n + 1) ** 3 * 27**t
    rhs = 32**t
    if sigma >= 0:
        rhs *= 2**sigma
    else:
        lhs *= 2 ** (-sigma)
    return lhs <= rhs


out = []
for D in (16, 64):
    mod = 2 ** (D + 2)
    m = (2 ** (D + 1) - 1) * pow(3**D, -1, mod) % mod
    n = 2**D * m - 1
    t1 = D + 1
    cutoff = 32 * D + 128
    xs = []
    x = n
    for t in range(cutoff):
        xs.append(x)
        x = x // 2 if x % 2 == 0 else (3 * x + 1) // 2
    check('depth(n) == D', depth(n) == D)
    check('all((xs[t] % 2 for t in range(D)))', all((xs[t] % 2 for t in range(D))))
    check(
        'xs[D] % 2 == 0 and xs[D] // 2 == xs[t1]',
        xs[D] % 2 == 0 and xs[D] // 2 == xs[t1],
    )
    check('depth(xs[t1]) == D', depth(xs[t1]) == D)
    sigma0 = 3 * D
    sigma1 = 3 * D - 2 * t1
    finite0 = max((3 * depth(xs[t]) - 2 * t for t in range(cutoff)))
    finite1 = max((3 * depth(xs[t]) - 2 * t for t in range(t1, cutoff)))
    check('finite0 == sigma0', finite0 == sigma0)
    check('finite1 == sigma1', finite1 == sigma1)
    check('envelope(n, cutoff, sigma1)', envelope(n, cutoff, sigma1))
    curvature = xs[2] - 2 * xs[1] + xs[0]
    check('curvature == 2 ** (D - 2) * m > 0', curvature == 2 ** (D - 2) * m > 0)
    out.append(
        dict(
            depth=D,
            source=n,
            core=m,
            first_pd_time=0,
            next_pd_time=t1,
            first_complete_cut=1,
            next_complete_cut=t1 + 1,
            gap=1,
            clearance=3 * D - 2,
            next_sigma=sigma1,
            checked_until=cutoff - 1,
            tail_envelope_from=cutoff,
            pd_certified_for_entire_future=True,
            curvature=curvature,
            next_state=xs[t1],
            first_states=xs[:3],
            mass_increment_lower='log((15+sqrt(221))/20)',
            first_visit_to_one=xs.index(1) if 1 in xs else None,
        )
    )
xs = [3, 5, 8]
h = {(0, 0): 209, (0, 1): 12, (1, 2): -45, (1, 3): -48, (2, 5): -29}
g = {}
for (t, x), v in h.items():
    for j, y in enumerate(xs):
        k = (t + j, x + y)
        g[k] = g.get(k, 0) + v
energy = F(sum((v * v for v in h.values())) + sum((v * v for v in g.values())), 209**2)
check('energy == F(714, 209) < F(24, 7)', energy == F(714, 209) < F(24, 7))
check('F(12, 209) < 1', F(12, 209) < 1)
G = [[F(4), F(0), F(1)], [F(0), F(4), F(1)], [F(1), F(1), F(4)]]
v = [F(3, 14), F(3, 14), F(1, 7)]
check(
    'all((sum((a * b for a, b in zip(row, v))) == 1 for row in G))',
    all((sum((a * b for a, b in zip(row, v))) == 1 for row in G)),
)
check('4 - sum(v) == F(24, 7)', 4 - sum(v) == F(24, 7))
G[1][1] -= F(1, 4)
v = [F(45, 209), F(48, 209), F(29, 209)]
check(
    'all((sum((a * b for a, b in zip(row, v))) == 1 for row in G))',
    all((sum((a * b for a, b in zip(row, v))) == 1 for row in G)),
)
check('4 - sum(v) == F(714, 209)', 4 - sum(v) == F(714, 209))
check(
    "[(r['source'], r['first_visit_to_one']) for r in out] == [(9785245695, 268), (28421783759099645432693444557934690303, 1193)]",
    [(r['source'], r['first_visit_to_one']) for r in out]
    == [(9785245695, 268), (28421783759099645432693444557934690303, 1193)],
)
check(
    "[r['core'] for r in out] == [149311, 1540747984876453119]",
    [r['core'] for r in out] == [149311, 1540747984876453119],
)
check('F(18, 49) > F(1, 3)', F(18, 49) > F(1, 3))
check('14 ** 2 < 221', 14**2 < 221)


def pmul(p, q):
    result = {}
    for i, a in p.items():
        for j, b in q.items():
            result[i + j] = result.get(i + j, 0) + a * b
    return {i: a for i, a in result.items() if a}


def padd(*ps):
    result = {}
    for p in ps:
        for i, a in p.items():
            result[i] = result.get(i, 0) + a
    return {i: a for i, a in result.items() if a}


def square(p):
    return pmul(p, {-i: a for i, a in p.items()})


h1 = {0: F(-2, 5), 1: F(-1, 5)}
h2 = {0: F(1, 5), 1: F(-2, 5)}
causal = padd(
    {0: F(2)},
    square(h1),
    square(h2),
    square(padd(h1, {0: F(1)})),
    square(padd(h2, h1, {1: F(1)})),
)
check(
    'causal == {0: F(3), -1: F(-1, 5), 1: F(-1, 5)}',
    causal == {0: F(3), -1: F(-1, 5), 1: F(-1, 5)},
)
check(
    'padd(pmul({0: 3}, h1), h2, {0: 1, 1: 1}) == {}',
    padd(pmul({0: 3}, h1), h2, {0: 1, 1: 1}) == {},
)
check(
    'padd(h1, pmul({0: 2}, h2), {1: 1}) == {}', padd(h1, pmul({0: 2}, h2), {1: 1}) == {}
)
raise SystemExit(checker.finish())
