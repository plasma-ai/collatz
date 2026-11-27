"""Check retained projective lifts, complete prefix prices and precision controls."""

import importlib.util
import json
from fractions import Fraction as F
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
AREA = HERE.parents[1]
spec = importlib.util.spec_from_file_location(
    'projective_quotient', HERE / 'util/quotient.py'
)
q = importlib.util.module_from_spec(spec)
spec.loader.exec_module(q)


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker(quiet=True)
    q.CHECKER = q.ex.CHECKER = checker
    realizer = json.loads(
        (
            AREA / 'L3456_integral_lift_phase_bound/evidence/assets/realizers.json'
        ).read_text()
    )['burst_realization']
    q.ex.realize(realizer['depths'], realizer['gaps'], realizer)
    source = q.ex.prefix_series(realizer['depths'], realizer['gaps'], 306)
    checker.check(
        'retained source is the exact burst prefix', source == q.ex.burst(306)
    )

    depths, gaps = realizer['depths'], realizer['gaps']
    index = depths.index(33)
    S = T = E = 0
    for j in range(index):
        E = 3 ** depths[j] * E + (2 ** gaps[j] - 1) * 2**T
        S += depths[j]
        T += gaps[j] + depths[j + 1]
    checker.check(
        'complete original prefix retained', (S, T, E) == (37, 77, 16809932868825737)
    )
    moving_bank = F(3**S * realizer['M'] + E, 2**T)
    checker.check(
        'one original bank gives the moving integer', moving_bank.denominator == 1
    )
    tail = q.ex.prefix_series(
        depths[index:], gaps[index:], sum(depths[index + 1 :]) - 1
    )
    tail_map = (2**T, 3**33 * E, 3 ** (S + 33))

    images = json.loads((HERE / 'assets/images.json').read_text())
    checker.check('complete finite witness family', len(images) == 22)
    kernels = {}
    clearing_sizes = {
        'obstructed_image_0': (2646, 6),
        'obstructed_image_1': (2644, 4),
        'quotient_image_0': (2646, 6),
        'quotient_image_1': (2644, 6),
    }
    for witness in images:
        is_tail = witness['clock'] != 0
        bank_map = tail_map if is_tail else (1, 0, 27)
        clock = T if is_tail else 0
        checker.check(
            'witness has the declared original bank map',
            tuple(witness['bank_map']) == bank_map,
        )
        checker.check(
            'witness has the declared original clock', witness['clock'] == clock
        )
        key = (witness['D'], witness['L'], is_tail)
        if key not in kernels:
            kernels[key] = q.Quotient(
                tail if is_tail else source,
                witness['D'],
                witness['L'],
                bank_map[0],
                bank_map[1] + bank_map[2],
                3,
                bank_map,
                clock,
            )
        result = q.bank_certificate(
            kernels[key], witness['v'], witness['label'], realizer['M']
        )
        checker.check(
            'independent image precision matches witness',
            result['exact_row_precision_before_clearing']
            == witness['exact_row_precision_before_clearing'],
        )
        checker.check(
            'exact declared paid margin',
            result['gain_ratio'] > F(2) ** witness['exact_gain_floor'],
        )
        checker.check('positive-integer root guard', result['root_free'])
        if witness['label'] in clearing_sizes:
            checker.check(
                'declared exact clearing size',
                (result['multiplier_bits'], result['multiplier_v2'])
                == clearing_sizes[witness['label']],
            )
        if witness['label'].startswith('window_'):
            checker.check(
                'elementary guard fails on the retained renewal window',
                not kernels[key].geometry(kernels[key].common_precision)[
                    'uniform_root_guard'
                ],
            )

    geometry = kernels[(80, 153, False)].geometry(179)
    checker.check(
        'unguarded quotient size margin exceeds 56 bits',
        geometry['unguarded_size_gain_floor'] >= 56,
    )
    checker.check(
        'elementary uniform cone guard fails', not geometry['uniform_root_guard']
    )
    controls = q.controls()
    checker.check('three cycles and the bounded-digit control', len(controls) == 8)
    for first, second in zip(controls[::2], controls[1::2]):
        checker.check('first control row is captured', first['exact_capture'])
        checker.check(
            'second control row is usable but has no positive gain',
            second['root_free'] and second['gain_ratio'] <= 1,
        )
    checker.check(
        'size-only counterexample has more than seven bits',
        controls[-2]['geometry']['unguarded_size_gain_floor'] >= 7,
    )
    unit = q.precision_control()
    checker.check(
        'unit control loses all primitive precision',
        unit[0]['guaranteed_primitive_precision'] == 0,
    )
    checker.check(
        'unit clearing valuation is not a precision bonus',
        unit[0]['multiplier_v2'] == 185,
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
