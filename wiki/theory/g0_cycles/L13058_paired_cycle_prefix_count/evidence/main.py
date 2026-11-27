"""Check L13058's finite obligations using exact arithmetic.

From the repository root, run uv run --no-sync python -O followed by this
file's path. Both modes check band counts through mass 560, their direct
small-word reproduction, the uniform counting constants, 3000 certified
continued-fraction terms, and the maintained L13057 minimum and controls.
Runtime is seconds. Infinite conclusions use the separately written proof.
"""

import importlib.util
import json
import sys
from fractions import Fraction as Q
from pathlib import Path

from tools import Checker, evidence_parser
from util.band import HD, HN, counts
from util.continued_fraction import certify


def direct_counts(limit):
    """Explicit rational words, without combining exponent-pair states."""
    stops = [0] * (limit + 1)
    stack = [(0, Q(1), Q(1), Q(1))]
    while stack:
        mass, value, low, high = stack.pop()
        for i in range(3):
            next_mass = mass + 4 + i
            if next_mass > limit:
                continue
            next_value = value * Q(9, 16) * Q(3, 2) ** i
            next_low, next_high = min(low, next_value), max(high, next_value)
            if next_high / next_low > Q(HN, HD):
                continue
            for cut in range(mass + 1, next_mass + 1):
                stops[cut] += 1
            stack.append((next_mass, next_value, next_low, next_high))
    return stops


def native_dependency():
    path = (Path(__file__).resolve().parents[2]
            / 'L13057_paired_subcritical_height/evidence/main.py')
    spec = importlib.util.spec_from_file_location('paired_minimum_check', path)
    if spec is None or spec.loader is None:
        raise ValueError('native minimum checker could not be loaded')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    try:
        _, stops, maximum_states = counts(565)
        direct = direct_counts(45)
        if direct[1:41] != stops[1:41]:
            raise ValueError('direct rational word counts disagree')
        if any(a > b for a, b in zip(stops[1:560], stops[2:561])):
            raise ValueError('stopping counts decreased')
        if stops[264] != 2032:
            raise ValueError('mass-264 count differs')
        dyadic = []
        for b in range(11, 35):
            mass = 15 * b + 50
            count = stops[mass]
            if count >= 2**b:
                raise ValueError(('dyadic band not excluded', b, mass, count))
            dyadic.append({'b': b, 'mass': mass, 'count': count})
        if 99 * 35 <= 3454 or not stops[264] < 2**11:
            raise ValueError('uniform-tail constants fail')
        if not Q(238, 32 * 2**29) < Q(1, 1000001):
            raise ValueError('affine-forcing allowance fails')
        cf = certify()
        if (cf['certified_terms'] != 3000 or cf['largest_partial_quotient'] != 4878
                or cf['cutoff_q_bits'] != 5090):
            raise ValueError('continued-fraction certification differs')
        log2_low = int(cf['ln2_scaled_bounds'][0])
        scale = 2**cf['bits']
        if not log2_low * 10000 > 6931 * scale:
            raise ValueError('logarithm bound for the height constant fails')
        native = native_dependency()
        minima = native.minimum_check()
        controls = native.native_controls()
        rational = native.rational_control()
    except (ValueError, ArithmeticError) as error:
        checker.check('exact finite obligations', False, str(error))
        return checker.finish()
    checker.check('merged-state counts agree with explicit rational words',
                  direct[1:41] == stops[1:41])
    checker.check('every dyadic range before the uniform tail is excluded', len(dyadic) == 24)
    checker.check('the fixed-mass bound is strictly below its power-of-two majorant',
                  stops[264] == 2032 < 2**11)
    checker.check('3000 continued-fraction terms have integer interval certificates',
                  cf['certified_terms'] == 3000)
    checker.check('all ordinary minimum candidates are rejected in two native implementations',
                  minima['tested_minima'] == 475695)
    checker.check('native controls preserve the base and signed and multiplier-five cycles',
                  len(controls) == 8
                  and [c['start'] for c in controls if c['cyclic_paired']] == [1])
    checker.check('the positive rational paired control is retained',
                  Q(rational['minimum']).denominator != 1)
    output = Path(__file__).resolve().parent / 'output'
    output.mkdir(exist_ok=True)
    (output / 'checks.json').write_text(json.dumps(
        {'band': [HN, HD], 'stopping_counts': stops[:561],
         'maximum_states': maximum_states, 'dyadic_checks': dyadic,
         'continued_fraction': cf, 'minima': minima,
         'native_controls': controls, 'rational_control': rational}, indent=2) + '\n')
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
