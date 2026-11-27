"""Exact complete mixed-coset certificates and declared-class scope tests.

Run: uv run --no-sync python -O wiki/theory/g1_tower/L3740_mixed_conditional_grams/evidence/main.py
Default and --quick agree. Standard library and tools only; under ten seconds
and 100 MiB. Writes nothing. Checks fixed rational witnesses from assets,
complete Fourier norms in Q(gamma), gamma^2=6gamma-1, direct full polynomial
convolutions, the causal three-row calculation and the exact deep-return
incidence Gram. No floating search, sampled Haar integral or infinite H1
conclusion is part of this checker. Analytic proofs are in _proof.md.
"""

import json
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations_with_replacement
from pathlib import Path
from tools import Checker, evidence_parser

checker = Checker(quiet=True)
evidence_parser(__doc__).parse_args()


class Q:
    def __init__(self, a=0, b=0):
        self.a, self.b = (F(a), F(b))

    def __add__(self, other):
        other = other if isinstance(other, Q) else Q(other)
        return Q(self.a + other.a, self.b + other.b)

    __radd__ = __add__

    def __neg__(self):
        return Q(-self.a, -self.b)

    def __sub__(self, other):
        return self + -other if isinstance(other, Q) else self + Q(-other)

    def __rsub__(self, other):
        return Q(other) + -self

    def __mul__(self, other):
        other = other if isinstance(other, Q) else Q(other)
        return Q(
            self.a * other.a - self.b * other.b,
            self.a * other.b + self.b * other.a + 6 * self.b * other.b,
        )

    __rmul__ = __mul__

    def inverse(self):
        den = self.a**2 + 6 * self.a * self.b + self.b**2
        return Q((self.a + 6 * self.b) / den, -self.b / den)

    def __truediv__(self, other):
        return self * (other if isinstance(other, Q) else Q(other)).inverse()

    def __pow__(self, k):
        checker.check('k >= 0', k >= 0)
        out, base = (Q(1), self)
        while k:
            if k % 2:
                out *= base
            base *= base
            k //= 2
        return out

    def __eq__(self, other):
        other = other if isinstance(other, Q) else Q(other)
        return (self.a, self.b) == (other.a, other.b)

    def interval(self):
        left, right = (self.a + self.b * GAMMA_LO, self.a + self.b * GAMMA_HI)
        return (min(left, right), max(left, right))


GAMMA_LO = F(171572875253809902396, 10**21)
GAMMA_HI = F(171572875253809902397, 10**21)
checker.check('0 < GAMMA_LO < GAMMA_HI < 1', 0 < GAMMA_LO < GAMMA_HI < 1)
checker.check(
    'GAMMA_LO ** 2 - 6 * GAMMA_LO + 1 > 0', GAMMA_LO**2 - 6 * GAMMA_LO + 1 > 0
)
checker.check(
    'GAMMA_HI ** 2 - 6 * GAMMA_HI + 1 < 0', GAMMA_HI**2 - 6 * GAMMA_HI + 1 < 0
)
gamma, lam = (Q(0, 1), Q(6, -1))
checker.check('gamma * lam == 1', gamma * lam == 1)
checker.check('gamma * gamma == 6 * gamma - 1', gamma * gamma == 6 * gamma - 1)


def orbit(n, count, a=3, c=1):
    result = []
    for _ in range(count):
        result.append(n)
        n = n // 2 if n % 2 == 0 else (a * n + c) // 2
    return result


def weight(xs):
    out = Counter({(0, 0): 1})
    for i, x in enumerate(xs):
        for j, y in enumerate(xs):
            out[i - j, x - y] += 1
    return dict(out)


def occupied(xs, q):
    return len({x % q for x in xs})


xs = orbit(3, 5)
checker.check('xs == [3, 5, 8, 4, 2]', xs == [3, 5, 8, 4, 2])
w = weight(xs)
checker.check('occupied(xs, 4) == 4', occupied(xs, 4) == 4)
checker.check(
    '{key: value for key, value in w.items() if key[1] % 4 == 0} == {(0, 0): 6, (1, -4): 1, (-1, 4): 1}',
    {key: value for key, value in w.items() if key[1] % 4 == 0}
    == {(0, 0): 6, (1, -4): 1, (-1, 4): 1},
)


@lru_cache(None)
def zcoeff(time, space):
    result = Q()
    for (t, x), value in w.items():
        j = time - t
        if space - x == -4 * j:
            result += value * (-gamma) ** abs(j)
    return result / (1 - gamma * gamma)


checker.check('zcoeff(0, 0) == lam', zcoeff(0, 0) == lam)
for t in range(-9, 10):
    for x in range(-48, 49):
        checker.check('zcoeff(t, x) == zcoeff(-t, -x)', zcoeff(t, x) == zcoeff(-t, -x))
        if x % 4 == 0 and (t, x) != (0, 0):
            checker.check('zcoeff(t, x) == 0', zcoeff(t, x) == 0)


def exact_trial(terms):
    result = Q()
    for (t, x), coeff in terms.items():
        for (v, y), other in terms.items():
            result += coeff * other * zcoeff(t - v, x - y)
    return result


simple = {
    (0, 0): F(1),
    (1, -4): F(2, 64),
    (1, -2): F(-8, 64),
    (1, 2): F(-9, 64),
    (1, 3): F(-8, 64),
    (2, -6): F(-8, 64),
    (2, -1): F(-8, 64),
    (2, 5): F(-6, 64),
    (3, -3): F(-6, 64),
    (3, 1): F(-7, 64),
    (4, -1): F(-4, 64),
}
simple_energy = exact_trial(simple)
checker.check(
    'simple_energy == Q(F(10409, 2048), F(-3535, 4096))',
    simple_energy == Q(F(10409, 2048), F(-3535, 4096)),
)
checker.check(
    'simple energy is below 4.935 and five',
    simple_energy.interval()[1] < F(987, 200) < 5,
)


def full_polynomial_energy(terms, states):
    product = Counter()
    for (p, d), coefficient in terms.items():
        for t, x in enumerate(states):
            product[p + t, d + x] += coefficient
    return sum((c * c for c in terms.values())) + sum((c * c for c in product.values()))


short_inverse = {(0, 0): F(1), (1, -4): F(-11, 64), (2, -8): F(121, 4096)}
polynomial = Counter()
for (t, x), a in simple.items():
    for (v, y), b in short_inverse.items():
        polynomial[t + v, x + y] += a * b
polynomial = {key: value for key, value in polynomial.items() if value}
polynomial_energy = full_polynomial_energy(polynomial, xs)
checker.check(
    'polynomial_energy == F(169546140211, 34359738368)',
    polynomial_energy == F(169546140211, 34359738368),
)
checker.check(
    'polynomial energy is below 4.935 and five', polynomial_energy < F(987, 200) < 5
)
checker.check(
    '{key: value for key, value in polynomial.items() if key[0] == 0} == {(0, 0): 1}',
    {key: value for key, value in polynomial.items() if key[0] == 0} == {(0, 0): 1},
)
checker.check(
    'max((t for t, x in polynomial)) == 6', max((t for t, x in polynomial)) == 6
)
data = json.loads((Path(__file__).parent / 'assets/mixed_trials.json').read_text())
checker.check(
    'fixed source and full cut',
    data['source'] == 3 and data['cut'] == 5 and (data['states'] == xs),
)


def parse_trial(rows, name):
    domain = all(
        (
            len(row) == 3
            and isinstance(row[0], int)
            and isinstance(row[1], int)
            and isinstance(row[2], str)
            for row in rows
        )
    )
    checker.check(name + ': integer exponent domain', domain)
    if not domain:
        raise ValueError('invalid trial domain')
    terms = {(t, x): F(value) for t, x, value in rows}
    checker.check(
        name + ': distinct support and retained time-zero row',
        len(terms) == len(rows)
        and terms.get((0, 0)) == 1
        and all((t > 0 or (t, x) == (0, 0) for t, x in terms)),
    )
    return terms


simple_input = data['simple_mixed_repair']
checker.check(
    'fixed simple trial agrees with displayed construction',
    parse_trial(simple_input['trial'], 'simple') == simple
    and Q(F(simple_input['energy']['a']), F(simple_input['energy']['b']))
    == simple_energy,
)
poly_input = data['rational_polynomial_repair']
checker.check(
    'fixed polynomial witness, exact energy and complete terminal degree',
    parse_trial(poly_input['polynomial'], 'polynomial') == polynomial
    and F(poly_input['energy']) == polynomial_energy
    and (poly_input['time_degree'] == 6)
    and (poly_input['last_product_time'] == 10),
)
atoms = {(t, x) for t, x in w if t > 0}
front, allowed = ({(0, 0)}, {(0, 0)})
checker.check(
    'all three growing-support certificates retained', len(data['mixed_trials']) == 3
)
for depth, directions, upper, trial in zip(
    (1, 2, 3),
    (10, 50, 145),
    (F(4934, 1000), F(4737, 1000), F(4672, 1000)),
    data['mixed_trials'],
):
    front = {(t + v, x + y) for t, x in front for v, y in atoms}
    allowed |= front
    terms = parse_trial(trial['trial'], f'mixed depth {depth}')
    energy = exact_trial(terms)
    checker.check(
        f'complete mixed support and exact energy at depth {depth}',
        trial['depth'] == depth
        and trial['directions'] == directions
        and (set(terms) == allowed)
        and (len(terms) == directions + 1)
        and (energy == Q(F(trial['energy']['a']), F(trial['energy']['b'])))
        and (energy.interval()[1] < upper),
    )
deep = data['complete_deep_return_test']
deep_states = orbit(65535, 23)
checker.check(
    'complete deep source including even return and next odd state',
    deep['source'] == 65535
    and deep['cut'] == 23
    and (deep['states'] == deep_states)
    and all((x % 2 for x in deep_states[:16]))
    and all((x % 2 == 0 for x in deep_states[16:22]))
    and (deep_states[22] % 2 == 1),
)
deep_trial = parse_trial(deep['trial'], 'deep return')
deep_weight = weight(deep_states)
deep_support = {key for key in deep_weight if key[0] > 0}
deep_energy = full_polynomial_energy(deep_trial, deep_states)
checker.check(
    'all full deep-return directions, residue floor and exact polynomial norm',
    set(deep_trial) == deep_support | {(0, 0)}
    and len(deep_support) == 253
    and (deep['directions'] == 253)
    and (occupied(deep_states, 65536) == 23)
    and (deep_energy == F(23796585862173137, 1250000000000000))
    and (F(deep['complete_energy']) == deep_energy)
    and (deep_energy < F(9519, 500))
    and (max((t for t, x in deep_trial)) + len(deep_states) - 1 == 44),
)
triple_keys = {}
collisions = []
for inds in combinations_with_replacement(range(23), 3):
    key = (sum(inds), sum((deep_states[i] for i in inds)))
    if key in triple_keys:
        collisions.append((triple_keys[key], inds))
    triple_keys[key] = inds
checker.check('the specified timed graph is three-sum-free', not collisions)
pair_indices = {
    (i - j, deep_states[i] - deep_states[j]): (i, j)
    for i in range(23)
    for j in range(i)
}
checker.check('all 253 timed pair differences are distinct', len(pair_indices) == 253)
mismatches = 0
for key, (i, j) in pair_indices.items():
    for other, (k, ell) in pair_indices.items():
        actual = deep_weight.get((key[0] - other[0], key[1] - other[1]), 0)
        expected = 22 * (key == other) + (i == k) + (j == ell)
        mismatches += actual != expected
checker.check('every full incidence Gram entry', mismatches == 0)


def pmul(p, q):
    out = Counter()
    for i, a in p.items():
        for j, b in q.items():
            out[i + j] += a * b
    return {i: a for i, a in out.items() if a}


def padd(*ps):
    out = Counter()
    for p in ps:
        for i, a in p.items():
            out[i] += a
    return {i: a for i, a in out.items() if a}


def square(p):
    return pmul(p, {-i: a for i, a in p.items()})


h1 = {0: F(-2, 5), 1: F(-1, 5)}
h2 = {0: F(1, 5), 1: F(-2, 5)}
causal_energy = padd(
    {0: F(2)},
    square(h1),
    square(h2),
    square(padd(h1, {0: F(1)})),
    square(padd(h2, h1, {1: F(1)})),
)
checker.check(
    'causal_energy == {0: F(3), -1: F(-1, 5), 1: F(-1, 5)}',
    causal_energy == {0: F(3), -1: F(-1, 5), 1: F(-1, 5)},
)
checker.check('xs[2] - 2 * xs[1] + xs[0] == 1', xs[2] - 2 * xs[1] + xs[0] == 1)
checker.check('F(14) ** 2 < 221', F(14) ** 2 < 221)
checker.check('F(14, 5) ** 2 > 5', F(14, 5) ** 2 > 5)
depth_cases = []
for d in (2, 3, 6, 16):
    n = 2**d - 1
    run = orbit(n, d + 1)
    checker.check('occupied(run, 2 ** d) == d + 1', occupied(run, 2**d) == d + 1)
    for r in range(1, d + 1):
        checker.check('occupied(run, 2 ** r) == r + 1', occupied(run, 2**r) == r + 1)
    depth_cases.append({'source': n, 'depth': d, 'occupied_full_depth': d + 1})
raise SystemExit(checker.finish())
