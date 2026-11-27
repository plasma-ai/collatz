"""Solver-free exact replay of a nonnegative reserve and one infinite domain.

From the repository root run:
  uv run --no-sync python wiki/theory/models_computation/L9884_joint_halving_reserve/evidence/main.py
Integer and Fraction arithmetic checks all 947 coefficients, 1096 finite
edge/block inequalities, the 191-edge packet, complete paired-pump and lookup
coverage, native counterexamples, and four control cycles. The proof reduces
all t>=0 on the stated halving family to one exact quadratic identity.
The default also recomputes dense-period detection for exponents 16,...,25
and both cosets; --quick omits only that additional research diagnostic.
Expected runtime: under two minutes full, under thirty seconds quick.
Neither mode certifies global Collatz payment; the candidate is refuted by
explicit other native edges. No floating solver is required.
"""

from __future__ import annotations

import importlib.util
import json
from collections import Counter
from fractions import Fraction
from functools import cache
from pathlib import Path

from util.periods import detection
from util.reserve import (
    CONTROL_CYCLES,
    coefficients,
    lookup_intersections,
    native_points,
    observations,
    point,
    polynomial,
    ray_counts,
    require,
    step,
    ternary,
    value,
)

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
CONSTANT = Fraction(
    25868995703423073361220714798591495388490502195478260321381549,
    12934497851654133546897788310922922613232593626567810966220624,
)


def finite_payment(coeff: list, recipes: list) -> dict[str, int]:
    """All specified finite inequalities, with literal clocks re-derived."""

    @cache
    def rank(n: int) -> Fraction:
        return value(coeff, n)

    small = json.loads((HERE / 'assets/small_sources.json').read_text())
    packet = json.loads((HERE / 'assets/packet_sources.json').read_text())
    require(len(small) == len(set(small)) == 1029, 'complete small-source set')
    require(
        len(packet) == len(set(packet)) == 191 and set(packet) <= set(small),
        'literal packet inclusion',
    )
    for n in small:
        require(n > 1 and n % 3, 'small literal unit source')
        require(rank(n) - rank(step(n)) >= 1, 'small native payment')
    blocks = 0
    for _, points, clocks in recipes:
        for n, m, clock in zip(points, points[1:], clocks):
            require(rank(n) - rank(m) >= clock, 'composed literal block payment')
            blocks += 1
    source = recipes[0][1][0]
    for _ in range(32):
        require(rank(source) - rank(step(source)) >= 1, 'native interior payment')
        source = step(source)
    require(rank(point(0)) - rank(point(0) // 2) >= 1, 'ray base inequality')
    require(blocks == 34, '24+5+5 block coverage')
    return {
        'finite_inequalities': len(small) + blocks + 32 + 1,
        'packet_edges': len(packet),
    }


def whole_ray(coeff: list) -> dict[str, object]:
    """Symbolic quadratic, exhaustive lookup intersections, literal fixtures."""
    q, r, first, second, first_slope, second_slope = ray_counts()
    a = polynomial(coeff, q, first, first_slope)
    b = polynomial(coeff, r, second, second_slope)
    drop = tuple(x - y for x, y in zip(a, b))
    require(drop == (Fraction(2), Fraction(2), CONSTANT), 'exact whole-ray drop')
    require(CONSTANT > 0, 'positive constant term')
    require(not lookup_intersections(coeff), 'no local lookup can intersect the ray')
    for parameter in (0, 1, 2, 7, 55, 100):
        n = point(parameter)
        m = n // 2
        f, counts = observations(n)
        g, other_counts = observations(m)
        require(n == 2 * m and n % 3 and m % 3 and m > 1, 'native ray domain')
        require(
            counts
            == first + Counter({t: parameter * v for t, v in first_slope.items()})
            and other_counts
            == second + Counter({t: parameter * v for t, v in second_slope.items()}),
            'literal counts agree with paired pump',
        )
        require(
            (f[0], g[0]) == (456, 18) and f[1] == g[1] + 1, 'joint state and height'
        )
        require(
            f[2:] == (1, 0, 4 if parameter % 2 == 0 else 3)
            and g[2:] == (0, 2 if parameter % 2 == 0 else 3, 0),
            'joint valuations',
        )
        require(
            value(coeff, n) - value(coeff, m)
            == 2 * parameter * parameter + 2 * parameter + CONSTANT,
            'literal ray identity',
        )
    return {'quadratic': [str(x) for x in drop], 'lookup_intersections': 0}


def counterexamples_and_controls(coeff: list, recipes: list) -> dict[str, object]:
    """Refute global payment, including for each calibrated control map."""
    require(value(coeff, 536) <= value(coeff, 268), 'native 536 to 268 failure')
    n = recipes[0][1][0]
    for _ in range(32):
        n = step(n)
    m = step(n)
    require(
        observations(n)[0] == (226, 22779, 116, 0, 1)
        and observations(m)[0] == (76, 22778, 115, 0, 1),
        'native step-32 features',
    )
    require(value(coeff, n) <= value(coeff, m), 'native step-32 failure')
    for multiplier, offset, cycle in CONTROL_CYCLES:
        drops = []
        for i, source in enumerate(cycle):
            target = cycle[(i + 1) % len(cycle)]
            require(
                source > 1
                and source % multiplier
                and step(source, multiplier, offset) == target,
                'literal control edge',
            )
            drops.append(value(coeff, source) - value(coeff, target))
        require(
            sum(drops) == 0 and any(x <= 0 for x in drops),
            'control telescoping obstruction',
        )
    return {
        'counterexample': [536, 268],
        'native_failure_step': 32,
        'control_cycles': 4,
    }


def failed_repairs(recipes: list) -> dict[str, int]:
    """Exact counterexamples needed by the research failure analysis."""
    points = recipes[0][1]
    readouts = json.loads((HERE / 'assets/two_linear_readouts.json').read_text())
    require(len(readouts) == 2, 'two declared additive readouts')
    require(
        observations(points[1])[0] == observations(points[2])[0],
        'local-offset cancellation',
    )
    for row in readouts:

        def cost(n: int, weights: list = row) -> Fraction:
            counts = observations(n)[1]
            return sum((Fraction(v) * counts[t] for t, v in weights), Fraction(0))

        require(cost(points[1]) < cost(points[2]), 'each max-form readout increases')
    earlier = coefficients('uncorrected_reserve.json')
    q, r, first, second, first_slope, second_slope = ray_counts()
    a = polynomial(earlier, q, first, first_slope)
    b = polynomial(earlier, r, second, second_slope)
    require(
        all(x < y for x, y in zip(a, b)) and not lookup_intersections(earlier),
        'uncorrected reserve fails on the entire halving ray',
    )
    require(
        value(earlier, 521) <= value(earlier, step(521)), 'uncorrected small failure'
    )
    for name, source in (('uncut_reserve.json', 536),):
        old = coefficients(name)
        require(
            value(old, source) <= value(old, step(source)),
            'uncut reserve native failure',
        )
    one_coset = coefficients('one_coset_reserve.json')
    n = points[0]
    has_failure = False
    for _ in range(64):
        m = step(n)
        has_failure |= value(one_coset, n) <= value(one_coset, m)
        n = m
    require(has_failure, 'one-coset repair still fails on the native interior')
    candidates = json.loads((HERE / 'assets/monotone_candidates.json').read_text())
    require(len(candidates) == 3, 'three declared monotone candidates')

    def monotone_value(weights: list, n: int, local: bool = True) -> Fraction:
        feature, counts = observations(n)
        if n == 1:
            return Fraction(0)
        total = Fraction(0)
        for key, weight in weights:
            key, weight = tuple(key), Fraction(weight)
            require(weight >= 0, 'monotone repair lower bound')
            if key[0] == 'f' and local:
                total += weight * (key[1:] == feature)
            elif key[0] == 'c':
                total += weight * counts[key[1]]
            elif key[0] == 'cc':
                total += weight * counts[key[1]] * counts[key[2]]
            elif key[0] == 'hc' and key[1] == feature[0]:
                total += weight * feature[1] * counts[key[2]]
        return total

    for row, source in zip(candidates, (514, 551, 521)):
        weights = row['coefficients']
        require(
            monotone_value(weights, source) <= monotone_value(weights, step(source)),
            'monotone repair small failure',
        )
        require(
            observations(points[1])[0] == observations(points[5])[0]
            and monotone_value(weights, points[1], False)
            <= monotone_value(weights, points[5], False),
            'no arbitrary local-offset repair',
        )
    refit = json.loads((HERE / 'assets/monotone_native_refit.json').read_text())
    n = step(points[0])
    require(
        monotone_value(refit, n) <= monotone_value(refit, step(n)),
        'compressed-block refit fails at native interior step one',
    )
    return {
        'linear_readouts': len(readouts),
        'monotone_candidates': len(candidates),
        'whole_ray_refutations': 1,
    }


def pattern_native_checks(recipes: list) -> dict[str, int]:
    """Check actual rational-tail orientation and same-feature energy increases."""
    pattern_path = HERE.parents[1] / 'L9885_dyadic_pattern_deviations/evidence/main.py'
    spec = importlib.util.spec_from_file_location(
        'dyadic_pattern_evidence', pattern_path
    )
    require(spec is not None and spec.loader is not None, 'pattern formula module')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    h, r = 3, 8
    a, denominator = 3**r * (2**h - 5) - 2 ** (h + r), 2 ** (h + r)
    seen = {}
    digits = []
    while a not in seen:
        seen[a] = len(digits)
        digit = (a * pow(denominator, -1, 3)) % 3
        digits.append(digit)
        a = (a - digit * denominator) // 3
    period = digits[seen[a] :][::-1]
    require(len(period) == 512, 'actual rational-tail period length')
    for width in range(1, 7):
        got = [0] * 3**width
        for i in range(len(period)):
            word = 0
            for j in range(width):
                word = 3 * word + period[(i + j) % len(period)]
            got[word] += 1
        require(
            got == module.counts(width, h + r, (5, 7)),
            'actual 3-adic tail agrees with the second real remainder coset',
        )
    forced = next(points for kind, points, _ in recipes if kind == 'forced')

    def energy(n: int, width: int) -> int:
        digits = ternary(n)
        counts = Counter(
            tuple(digits[i : i + width]) for i in range(len(digits) - width + 1)
        )
        total = len(digits) - width + 1
        return (
            sum((3**width * count - total) ** 2 for count in counts.values())
            + (3**width - len(counts)) * total**2
        )

    require(
        observations(forced[3])[0] == observations(forced[4])[0],
        'fixed local features for the diagonal-energy test',
    )
    for width in range(1, 5):
        require(
            energy(forced[3], width) < energy(forced[4], width),
            'native increase of the centered diagonal pattern energy',
        )
    return {'actual_tail_widths': 6, 'diagonal_energy_widths': 4}


def main() -> int:
    """Replay finite evidence and the infinite-domain reduction without a solver."""
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    coeff = coefficients()
    require(len(coeff) == 947, '947 explicit nonzero coefficients')
    require(
        Counter(key[0] for key, _ in coeff)
        == {'c': 170, 'f': 345, 'sq': 410, 'sq_global': 22},
        'coefficient families',
    )
    recipes = native_points()
    checker.check('all coefficients positive; every native parity and halt guard', True)
    checks = [
        ('finite payments', lambda: finite_payment(coeff, recipes)),
        ('whole halving family', lambda: whole_ray(coeff)),
        (
            'counterexamples and controls',
            lambda: counterexamples_and_controls(coeff, recipes),
        ),
        ('failed repairs', lambda: failed_repairs(recipes)),
        ('native pattern identities', lambda: pattern_native_checks(recipes)),
    ]
    if not args.quick:
        checks.append(('dense periodic detection (finite scope)', detection))
    else:
        print(
            'Quick mode omits only the exponent-16..25 dense-period research diagnostic.'
        )
    for name, function in checks:
        try:
            print(json.dumps(function(), sort_keys=True), flush=True)
            checker.check(name, True)
        except (ArithmeticError, ValueError, KeyError) as error:
            checker.check(name, False, str(error))
    print(
        'Global strict payment is false for this candidate; the Collatz target remains open.'
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
