"""Rational re-evaluation of failed finite fits, separate from the solver."""

from fractions import Fraction as Q
from pathlib import Path
import json


def C(n):
    return (3 * n + 1) // 2 if n % 2 else n // 2


def reachable(x, y):
    for _ in range(1000):
        if x == y:
            return True
        x = C(x)
    return False


def run(require):
    assets = Path(__file__).resolve().parents[1] / 'assets'
    cases = json.loads((assets / 'sparse_cases.json').read_text())
    models = json.loads((assets / 'sparse_models.json').read_text())
    require(len(cases) == 30 and len(models) == 22, 'formula and model coverage')
    require(
        len(cases['weak_growth_genuine_min_three']['comparisons']) == 49,
        '49-comparison unresolved genuine-min formula',
    )
    for config in cases.values():
        pairs = config['comparisons']
        require(
            len({tuple(pair) for pair in pairs}) == len(pairs), 'distinct comparisons'
        )
        require(Q(config['zero_drift']) >= -1, 'structural even weakness')
        for x, y in pairs:
            require(
                isinstance(x, int) and x > 1 and isinstance(y, int) and y >= 1,
                'ordinary integer comparison endpoints',
            )
            require(reachable(x, y), 'every comparison is an actual orbit segment')
    for rec in models:
        config = cases[rec['case']]
        d = config['dimension']
        initial = list(map(Q, rec['initial']))
        weights = [[[Q(v) for v in row] for row in mat] for mat in rec['weights']]
        supports, types = rec['supports'], rec['types']
        require(
            len(initial) == d and all(v >= 0 for v in initial),
            'initial nonnegative state',
        )
        require(len(weights) == len(supports) == len(types) == 2, 'two digit maps')
        for b in range(2):
            require(
                len(weights[b]) == len(supports[b]) == len(types[b]) == d, 'row count'
            )
            for i in range(d):
                row = supports[b][i]
                require(len(weights[b][i]) == d, 'weight count')
                require(
                    row and len(set(row)) == len(row) and all(0 <= j < d for j in row),
                    'nonempty finite coordinate support',
                )
                require(types[b][i] in ['min', 'max'], 'row operation')
                if config['single_min'] and (b, i) != (1, 0):
                    require(types[b][i] == 'max', 'single-min class')
        require(
            types[0][0] == 'max' and types[1][0] == 'min' and 0 in supports[0][0],
            'readout row conditions',
        )
        require(weights[0][0][0] >= Q(config['zero_drift']), 'zero self drift')
        if config['genuine_odd_min']:
            require(len(supports[1][0]) >= 2, 'genuine minimizing readout')
        require(
            any(len(row) < d for mat in supports for row in mat),
            'genuine omitted argument',
        )
        cache = {1: initial}

        def state(n):
            if n not in cache:
                b, prev = n % 2, state(n // 2)
                cache[n] = [
                    max(
                        0,
                        (max if types[b][i] == 'max' else min)(
                            prev[j] + weights[b][i][j] for j in supports[b][i]
                        ),
                    )
                    for i in range(d)
                ]
            return cache[n]

        def value(n):
            return n.bit_length() - 1 + state(n)[0]

        require(
            any(a < b for a, b in zip(state(2), initial)), 'actual leading-state drop'
        )
        for x, y in rec['comparisons']:
            require(reachable(x, y), 'fitted comparison has actual trajectory')
            require(value(x) >= value(y), 'exact fit to every imposed comparison')
        require(bool(rec['failures']), 'every retained model has a counterexample')
        first = rec['failures'][0]['x']
        for n in range(3, first, 2):
            require(
                value(n) >= value(C(n)), 'no earlier odd failure in the stated scan'
            )
        for failure in rec['failures']:
            x, y = failure['x'], failure['y']
            require(x % 2 == 1 and x > 1 and C(x) == y, 'actual failed odd edge')
            require(
                value(x) - value(y) == Q(failure['slack']) < 0,
                'strict exact failed slack',
            )
            m = x // 2
            expected = [state(n) for n in [m, 3 * m, 3 * m + 1, 3 * m + 2]]
            observed = [[Q(v) for v in row] for row in failure['joint']]
            require(expected == observed, 'same-map actual four-row comparison tuple')
        if config['odd_growth']:
            certificate = rec['odd_growth_certificate']
            region, potential = (
                certificate['region'],
                list(map(Q, certificate['potential'])),
            )
            require(
                0 in region and len(set(region)) == len(region),
                'cycle region contains readout',
            )
            require(
                all(0 <= i < d for i in region) and len(potential) == d,
                'potential domain',
            )
            for i in region:
                good = [
                    j in region
                    and weights[1][i][j] + potential[j] >= potential[i] + Q(1, 2)
                    for j in supports[1][i]
                ]
                require(
                    any(good) if types[1][i] == 'max' else all(good),
                    'exact positive cycle-region inequality',
                )
