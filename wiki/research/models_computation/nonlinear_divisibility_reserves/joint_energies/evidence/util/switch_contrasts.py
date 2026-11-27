"""First tests of natural signed contrasts after a monotone cone fails."""

from __future__ import annotations

import json
from collections import defaultdict
from functools import lru_cache

from util.energies import require
from util.profile_switch import EV, cd, exit_odd, features, guard, transition

COEFFICIENTS = (1, 2, 3, 4, 8, 16)
KEYS = [
    (sigma, p, c, sign)
    for sigma in (-1, 0, 1)
    for p in range(3)
    for c in COEFFICIENTS
    for sign in (1, -1)
]


@lru_cache(maxsize=100000)
def vector(n: int) -> tuple[int, ...]:
    """Compute the declared 109 nonnegative guarded contrasts."""
    if n == 1:
        return (0,) * (len(KEYS) + 1)
    H, S0, *other = features(n)
    J = other[:3]
    sig = guard(n)[2]
    return (
        H,
        *(
            int(sigma == -1 or sig == sigma) * max(0, sign * (H**p * S0 - c * J[p]))
            for sigma, p, c, sign in KEYS
        ),
    )


def first_tests() -> dict[str, object]:
    """Test the original edges, bounded sources and long creations."""
    named = []
    coeff_index = KEYS.index((-1, 0, 3, 1)) + 1
    for n in (14, 20, 514, 560, 517, 523):
        y = cd.model.step(n)
        e, k = exit_odd(n)
        ey, ky = exit_odd(y)
        named.append(
            {
                'edge': [n, y],
                'rank_values': [
                    vector(e)[coeff_index] + k,
                    vector(ey)[coeff_index] + ky,
                ],
            }
        )
    first_failure = None
    first_domination = None
    violations = [0] * (len(KEYS) + 1)
    test_sources = [n for n in range(2, 65537, 2) if n % 3]
    for k in (31, 63, 95, 127, 191, 255):
        for u in (1, 3, 5, 7, 17, 65):
            n = (1 << k + 1) * u - 2
            if n % 3:
                test_sources.append(n)
    for n in test_sources:
        e, clock = transition(n)
        delta = [x - y for x, y in zip(vector(n), vector(e))]
        for i, d in enumerate(delta):
            violations[i] += d < clock
        if delta[coeff_index] < clock and first_failure is None:
            first_failure = {
                'source': n,
                'target': e,
                'clock': clock,
                'reserve_values': [vector(n)[coeff_index], vector(e)[coeff_index]],
                'features': [features(n), features(e)],
            }
        if max(delta) <= 0 and first_domination is None:
            first_domination = {
                'source': n,
                'target': e,
                'clock': clock,
                'feature_drops': delta,
            }
    return {
        'first_six': named,
        'simple_contrast_first_failure': first_failure,
        'nonnegative_cone_domination': first_domination,
        'tested_sources': len(test_sources),
        'features': len(KEYS) + 1,
        'minimum_single_feature_violations': min(violations),
    }


def boundary_repair() -> dict[str, object]:
    """Evaluate every directed-gradient column on the exact balance."""
    data = json.loads((EV / 'assets/separable_integer_groups.json').read_text())
    total = defaultdict(int)

    @lru_cache(maxsize=10000)
    def directed(n: int) -> tuple[int, ...]:
        P = [a - b for a, b in cd.table(n, 1)]
        H = n.bit_length()
        return tuple(
            sum(h**p * max(0, s * (P[h] - P[h + 1])) ** d for h in range(2, H))
            for p in range(3)
            for d in (1, 2, 3)
            for s in (-1, 1)
        )

    for weight, sources in data['groups']:
        w = int(weight)
        for n in sources:
            e, _ = transition(n)
            for i, (a, b) in enumerate(zip(directed(n), directed(e))):
                total[i] += w * (a - b)
    keys = [(p, d, s) for p in range(3) for d in (1, 2, 3) for s in (-1, 1)]
    return {
        'positive_columns': [keys[i] for i, v in total.items() if v > 0],
        'zero_columns': [keys[i] for i, v in total.items() if v == 0],
        'negative_columns': [keys[i] for i, v in total.items() if v < 0],
    }


def check() -> dict[str, object]:
    """Replay finite contrast payment, exact failures and directional signs."""
    result = first_tests()
    directional = boundary_repair()
    require(
        result['tested_sources'] == 21864 and result['features'] == 109,
        'complete declared finite contrast domain',
    )
    require(
        all((a > b for a, b in (x['rank_values'] for x in result['first_six']))),
        'six named native regressions are paid',
    )
    failure = result['simple_contrast_first_failure']
    require(
        (failure['source'], failure['target'], failure['reserve_values'])
        == (16, 8, [10, 13]),
        'contrast fails the literal halving',
    )
    bad = result['nonnegative_cone_domination']
    require(
        (bad['source'], bad['target'], bad['clock']) == (178, 134, 2)
        and len(bad['feature_drops']) == 109
        and (max(bad['feature_drops']) <= 0),
        'all 109 columns are dominated on a literal two-step path',
    )
    x = 178
    for _ in range(2):
        require(x > 1 and x % 3, 'native unit and halt guards')
        x = cd.model.step(x)
    require(x == 134, 'native target agrees with the compressed witness')
    escaped = [max(0, 17 * features(n)[2] - features(n)[1]) for n in (178, 134, 14, 26)]
    require(escaped == [8, 0, 0, 52], 'omitted threshold escape and separate failure')
    require(
        not directional['positive_columns']
        and (not directional['zero_columns'])
        and (len(directional['negative_columns']) == 18),
        'all directional columns have strictly negative exact weighted drops',
    )
    return {'contrasts': result, 'directional': directional, 'threshold_17': escaped}
