"""Exact independent-head, full-energy and finite-fibre certificates.

Uses integer/Fraction arithmetic and SymPy integer Hermite bases. Default
and --quick have the same finite coverage. No numerical Haar integration,
large-integer factorization, external file, or discovery search is needed.
"""

from fractions import Fraction as F
from functools import reduce
import json
from math import gcd, lcm, prod
from pathlib import Path

from sympy import Matrix
from sympy.matrices.normalforms import hermite_normal_form

from tools import Checker, evidence_parser
from util.characters import (
    ONE,
    block_residual,
    combine,
    complete_energy,
    factor_integer,
    graphs,
    multiply,
    norm,
    orbit,
    positive_covariance,
    unpack,
)

ASSETS = Path(__file__).parent / 'assets'


def read(name):
    return json.loads((ASSETS / name).read_text())


def check_sources(check):
    data = read('heads.json')
    n = int(data['source'])
    states = orbit(n, 225)
    _, _, residual, blocks = graphs(states, 225)
    check.check(
        'nine exact complete block lengths',
        [b[2] for b in blocks] == list(range(9, 42, 4)),
    )
    check.check('private certificate count', len(blocks) == len(data['blocks']) == 9)
    heads = [int(b[1]) for b in blocks]
    for j, ((t, y, length), row) in enumerate(zip(blocks, data['blocks'])):
        witness = int(row['private_factor'])
        check.check(
            f'head {j} identity',
            (t, str(y), length) == (row['time'], row['y'], row['length']),
        )
        check.check(
            f'head {j} private divisor',
            witness > 1
            and int(y) % witness == 0
            and gcd(witness, 6 * prod(v for i, v in enumerate(heads) if i != j)) == 1,
        )
    check.check('actual independent second moment', norm(residual) == 18)
    check.check(
        'actual independent fourth moment', norm(multiply(residual, residual)) == 630
    )
    for j, row in enumerate(data['varying_finite_realizers']):
        values = orbit(int(row['source']), row['N'])
        check.check(
            f'CRT {j} parity word',
            ''.join(str(x % 2) for x in values[:-1]) == row['word'],
        )
        starts, t = [], 0
        for depth in row['depths']:
            starts.append(t)
            t += depth + 1
        check.check(f'CRT {j} full word coverage', t == row['N'])
        ys = [values[t] + 1 for t in starts]
        check.check(f'CRT {j} recorded heads', list(map(str, ys)) == row['heads'])
        for i, p in enumerate(row['private_primes']):
            check.check(
                f'CRT {j} prime {i}', factor_integer(p) == {p: 1} and p not in (2, 3)
            )
            check.check(
                f'CRT {j} private {i}',
                ys[i] % p == 0 and all(y % p for k, y in enumerate(ys) if k != i),
            )
    return n


def check_polynomials(check, n):
    data = read('polynomials.json')
    check.check('same original polynomial source', int(data['source']) == n)
    states, cache = orbit(n, 225), {}
    for length in {
        r['N'] for r in data['coordinate'] + data['transport'] + data['squares']
    }:
        _, factor, residual, blocks = graphs(states, length)
        check.check(f'block identity {length}', residual == block_residual(blocks))
        check.check(
            f'complete residual norm {length}',
            norm(factor) + norm(residual) == 2 + 2 * len(blocks),
        )
        cache[length] = (factor, residual)
    for j, row in enumerate(data['coordinate']):
        factor, residual = cache[row['N']]
        for label, trial in row['trials'].items():
            k = unpack(trial)
            check.check(
                f'coordinate row {j} {label} normalization',
                {p: v for p, v in k.items() if p[0] == 0} == {ONE: 1}
                and all(p[0] >= 0 and p[1] > 0 for p in k),
            )
            expected = F(
                int(trial['energy_numerator']), int(trial['energy_denominator'])
            )
            check.check(
                f'coordinate row {j} {label} full energy',
                complete_energy(k, factor, residual) == expected,
            )
    previous = None
    for j, row in enumerate(data['transport']):
        factor, residual = cache[row['N']]
        if previous is not None:
            check.check(
                f'literal old transport {j}',
                complete_energy(previous, factor, residual)
                == F(row['old_energy_exact']),
            )
        k, trial = unpack(row['new_trial']), row['new_trial']
        check.check(
            f'transport normalization {j}',
            {p: v for p, v in k.items() if p[0] == 0} == {ONE: 1},
        )
        check.check(
            f'transport full energy {j}',
            complete_energy(k, factor, residual)
            == F(int(trial['energy_numerator']), int(trial['energy_denominator'])),
        )
        previous = k
    for j, row in enumerate(data['squares']):
        factor, residual = cache[row['N']]
        positive = positive_covariance(factor, residual)
        bases = [{ONE: 1}, positive, multiply(positive, positive)]
        coefficients = list(map(F, row['basis_coefficients']))
        k = combine(coefficients, bases)
        check.check(f'covariance square support {j}', len(k) == row['support'])
        check.check(
            f'covariance square normalization {j}',
            {p: v for p, v in k.items() if p[0] == 0} == {ONE: 1},
        )
        expected = F(int(row['numerator']), int(row['denominator']))
        check.check(
            f'covariance square complete energy {j}',
            complete_energy(k, factor, residual) == expected,
        )
        products = [(multiply(b, factor), multiply(b, residual)) for b in bases]
        gram = [
            [
                sum(v * g.get(p, 0) for f, g in zip(left, right) for p, v in f.items())
                for right in products
            ]
            for left in products
        ]
        check.check(
            f'covariance square stationary {j}',
            all(
                sum(gram[i][r] * coefficients[r] for r in range(3)) == 0 for i in (1, 2)
            ),
        )
    _, factor, residual, blocks = graphs(states, 224)
    heads = [{(t, y / blocks[0][1]): 1} for t, y, length in blocks]
    products = [(multiply(b, factor), multiply(b, residual)) for b in heads]
    gram = [
        [
            sum(v * g.get(p, 0) for f, g in zip(left, right) for p, v in f.items())
            for right in products
        ]
        for left in products
    ]
    check.check(
        'exact linear-head Gram',
        all(gram[i][j] == (20 if i == j else 1) for i in range(9) for j in range(9)),
    )
    optimum = combine([F(1)] + [F(-1, 27)] * 8, heads)
    check.check(
        'exact linear-head optimum energy',
        complete_energy(optimum, factor, residual) == F(532, 27),
    )


def check_fibres(check):
    data = read('fibres.json')
    for case in data['cases']:
        n, a, c = case['n'], case['a'], case['c']
        states = orbit(n, 1000, a, c)
        starts = [0] + [t + 1 for t in range(999) if states[t] % 2 == 0]
        starts = starts[: len(case['orders']) + 2]
        blocks = [
            (t, (a - 2) * states[t] + c, end - t) for t, end in zip(starts, starts[1:])
        ]
        check.check(
            f'control blocks {n, a, c}', blocks == [tuple(b) for b in case['blocks']]
        )
        facts = [factor_integer(v) for t, v, length in blocks]
        primes = sorted({2, *factor_integer(a), *(p for f in facts for p in f)})
        w = Matrix([1] + [factor_integer(a).get(p, 0) - (p == 2) for p in primes])
        H = hermite_normal_form(w)
        for j, ((t, value, length), expected) in enumerate(
            zip(blocks[1:], case['orders']), 1
        ):
            col = Matrix(
                [t] + [facts[j].get(p, 0) - facts[0].get(p, 0) for p in primes]
            )
            try:
                coordinates, free = H.gauss_jordan_solve(col)
                m = reduce(lcm, (int(v.q) for v in coordinates), 1)
                check.check(
                    f'lattice coordinates {n, a, c, j}',
                    free.rows == 0
                    and H * Matrix([int(m * v) for v in coordinates]) == m * col,
                )
            except ValueError:
                m = None
                check.check(
                    f'lattice independence {n, a, c, j}',
                    Matrix.hstack(H, col).rank() == H.cols + 1,
                )
            check.check(f'joint fibre order {n, a, c, j}', m == expected)
            if (n, a, c, t) == (27, 3, 1, 63):
                cert = data['order_27']
                functional = Matrix([cert['mod_27_weights']])
                check.check('order-27 old index', H.det() == 54)
                check.check(
                    'order-27 new index',
                    hermite_normal_form(Matrix.hstack(H, col)).det() == 2,
                )
                check.check(
                    'order-27 annihilator',
                    all(int(x) % 27 == 0 for x in functional * H),
                )
                check.check(
                    'order-27 primitive obstruction',
                    int((functional * col)[0]) % 27 == 8,
                )
                bound = F(2, 27) * F(5, 12) ** 27 / (1 - F(5, 12) ** 27)
                check.check(
                    'order-27 uniform saving bound',
                    bound == F(cert['uniform_absolute_kappa_bound'])
                    and bound < F(1, 10**11),
                )
                check.check('order-27 new block length', length == 1)
            H = hermite_normal_form(Matrix.hstack(H, col))
        if n != 27:
            period = {(1, 3, 1): 2, (5, 3, -1): 3, (13, 5, 1): 7}[(n, a, c)]
            check.check(f'cycle closure {n, a, c}', states[period] == n)
            h = {ONE: 1, (period, F(1)): -1}
            for length in (1, period, period + 1, 4 * period + 2):
                graph, _, _, _ = graphs(states, length, a, c)
                check.check(
                    f'complete periodic norm {n, a, c, length}',
                    norm(h) + norm(multiply(h, graph)) <= 2 + 2 * period,
                )


def check_scopes(check, n):
    data = read('scopes.json')
    for j, row in enumerate(data['varying_finite_realizers']):
        length = row['N']
        states = orbit(int(row['source']), length)
        check.check(
            f'varying parity word {j}',
            ''.join(str(x % 2) for x in states[:-1]) == row['parity_word'],
        )
        _, factor, residual, blocks = graphs(states, length)
        check.check(f'varying blocks {j}', len(blocks) == row['B'])
        check.check(
            f'varying seed energy {j}',
            norm(factor) + norm(residual) == row['seed_energy'],
        )
        trial = row['w_trial']
        k = unpack(trial)
        value = complete_energy(k, factor, residual)
        check.check(
            f'varying normalized run-variable support {j}',
            k.get(ONE) == 1 and all(q == F(3, 2) ** t and t >= 0 for t, q in k),
        )
        check.check(
            f'varying complete energy {j}',
            value
            == F(int(trial['energy_numerator']), int(trial['energy_denominator'])),
        )
        check.check(
            f'varying class bound {j}',
            value >= len(blocks) + 1 == row['class_lower_bound'],
        )
        check.check(
            f'varying signed fourth moment {j}',
            norm(multiply(residual, residual)) == row['signed_fourth'],
        )
        unsigned = {p: abs(c) for p, c in residual.items()}
        check.check(
            f'varying unsigned fourth moment {j}',
            norm(multiply(unsigned, unsigned)) == row['unsigned_fourth'],
        )
    for row in data['count_only_nonorbit']:
        length = row['N']
        graph = {
            (t, F(2 ** (t + 1 + (t + 1).bit_length() - 1))): 1 for t in range(length)
        }
        residual = multiply({ONE: 1, (1, F(3, 2)): -1}, graph)
        fourth = norm(multiply(graph, graph))
        check.check(
            f'nonorbit moments {length}',
            fourth == row['fourth_Z']
            and norm(multiply(residual, residual)) == row['fourth_R'] == 6 * fourth,
        )
        check.check(
            f'nonorbit excess {length}',
            (fourth - 2 * length * length + length) // 2 == row['excess_Z']
            and len(residual) == row['R_terms'],
        )
    factor = {ONE: 1, (1, F(2)): -1}
    graph = {(t, F(2 ** (t + 1))): 1 for t in range(32)}
    check.check(
        'geometric nonorbit bounded correction',
        norm(factor) + norm(multiply(factor, graph))
        == data['geometric_nonorbit_complete_energy']
        == 4,
    )
    states = orbit(n, 224)
    for length in (10, 23, 40, 86, 148, 185, 224):
        shifted, odd, _, _ = graphs(states, length)
        unshifted = {(t, F(x)): 1 for t, x in enumerate(states[:length])}
        even = {ONE: 1, (1, F(1, 2)): -1}
        common = multiply(odd, even)
        check.check(
            f'two-chart common full cost {length}',
            norm(common)
            + norm(multiply(common, shifted))
            + norm(multiply(common, unshifted))
            == 4 * length + 8,
        )
        if length == 224:
            check.check(
                'separate-channel cost is not common cost',
                norm(odd)
                + norm(even)
                + norm(multiply(odd, shifted))
                + norm(multiply(even, unshifted))
                == 454,
            )
    cycle = orbit(1, 40)
    check.check(
        'frozen-coordinate cycle divergence identity',
        all(
            F(2 ** (2 * k), 3**k) * (cycle[2 * k] + 1) == 2 * F(4, 3) ** k
            for k in range(21)
        ),
    )


def main():
    evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    n = check_sources(check)
    check_polynomials(check, n)
    check_fibres(check)
    check_scopes(check, n)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
