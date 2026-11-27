"""Check literal tie families, complete fixed sources and scoped supplier tests.

Run from the repository root with uv run --no-sync python followed by this path.
Full deterministic exact-integer/Fraction coverage is stated in the evidence
index. Normally under thirty seconds and under 1 GiB. No scratch, discovery
output, external service or Lean build is needed. All checks survive python -O.
The all-parameter and infinite implications have separate written proofs.
"""

import json
from pathlib import Path

from tools import Checker, evidence_parser

from util.models import controls, digit_tests, failed_ge_companions, residue_moments
from util.selection import (
    complete_entries, critical_guards, forcing_bounds, prefix_scan, unchanged_histories,
)
from util.words import (
    affine, attach_ge, bits, family_fixture, family_words, odd_word, require,
)


def family_checks(inputs):
    parts = inputs['word_parts']
    prefix_x = affine(bits(parts['prefix_original']))
    prefix_y = affine(bits(parts['prefix_competitor']))
    suffix_x = affine(bits(parts['suffix_original']))
    suffix_y = affine(bits(parts['suffix_competitor']))
    require(prefix_x[:3] == (13, 15, 1648339) and prefix_y[:3] == (10, 15, 141901),
            'exact prefix affine coefficients')
    require(suffix_x[:3] == (8, 17, 18085) and suffix_y[:3] == (11, 17, 857893),
            'exact suffix affine coefficients')
    require(3**8*128+18085 == 857893, 'annihilation of the paired relation')
    require(18085-7*3**8 == 857893-5*3**11 == -27842, 'all-r coefficient cancellation')
    require(3**11*(141901+5*2**15)-3**8*(1648339+7*2**15) == 4*3**21,
            'all-r deposit difference coefficient')
    native_difference = (affine(bits(parts['suffix_competitor']), 5)[2]
                         -affine(bits(parts['suffix_original']), 5)[2])
    require(native_difference % 25 == 10, 'native quinary integrality obstruction')
    _, unpumped = family_words(parts, 0)
    k0, _, _, prices0 = affine(unpumped)
    require(k0 == 21 and prices0[26].numerator == 129140163
            and prices0[26].denominator == 134217728, 'unpumped contracting prefix')
    rows = [family_fixture(parts, r) for r in range(1, 14)]
    require(rows[0]['min_prices'] == ['3/2', '2187/2048'], 'base prefix inequalities')
    witness = inputs['odd_endpoint_witness']
    for source in ('original', 'competitor'):
        endpoint, word = odd_word(int(witness[source]), witness['odd'])
        require(endpoint == int(witness['endpoint']) and sum(word) == witness['steps'],
                'explicit positive odd-endpoint witness')
    for r in (1, 2, 3):
        w, v = family_words(parts, r)
        k, _, cw, _ = affine(w, sign=-1)
        cv = affine(v, sign=-1)[2]
        require(cv-cw == -4*3**k, 'native signed source difference')
    return rows


def finite_ge_checks(inputs):
    rows = [attach_ge(inputs['word_parts'], r, blocks, residue)
            for r, blocks in ((1, 12), (2, 24), (3, 36)) for residue in (0, 1)]
    require([r['first_one'] for r in rows] == [939, 843, 1300, 1387, 1951, 2119],
            'all six complete finite histories')
    return rows


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    here = Path(__file__).resolve().parent
    output = here/'output'
    output.mkdir(exist_ok=True)
    try:
        inputs = json.loads((here/'assets'/'inputs.json').read_text())
        require(len(inputs['originals']) == 3 and len(inputs['critical_guards']) == 3,
                'all required exact inputs')
    except (ValueError, KeyError, TypeError, OSError) as error:
        checker.check('required inputs', False, str(error))
        return checker.finish()
    legs = [
        ('literal_family', lambda: family_checks(inputs)),
        ('finite_GE_histories', lambda: finite_ge_checks(inputs)),
        ('forcing_bound', forcing_bounds),
        ('complete_entry_banks', lambda: complete_entries(inputs['originals'])),
        ('unchanged_histories', lambda: unchanged_histories(inputs['originals'])),
        ('critical_word_guards', lambda: critical_guards(inputs['critical_guards'])),
        ('finite_prefix_scan', prefix_scan),
        ('residue_moments', residue_moments),
        ('digit_operations', digit_tests),
        ('failed_GE_companions', lambda: failed_ge_companions(inputs['originals'])),
        ('native_controls', controls),
    ]
    for name, run in legs:
        try:
            value = run()
            (output/(name+'.json')).write_text(json.dumps(value, indent=2)+'\n')
            checker.check(name, True)
        except (ValueError, KeyError, IndexError, TypeError, ZeroDivisionError, OSError) as error:
            checker.check(name, False, str(error))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
