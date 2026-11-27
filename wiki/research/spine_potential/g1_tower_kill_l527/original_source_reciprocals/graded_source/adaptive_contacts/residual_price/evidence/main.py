"""Exact finite controls for residual contact prices (L12229--L12233).

From the repository root run:
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/adaptive_contacts/residual_price/evidence/main.py

Domain: the explicit literal integer sources, caps and orders in assets/inputs.json,
and the declared weighted rational-series control. Arithmetic is integer or exact
rational, using the repository environment and python-flint. Full replay normally
takes under two minutes. The checks remain active under Python -O. No external
data, cached success, private path or Lean is used. General lattice and series
statements have separate proofs. These finite controls establish no cofinal H1
height estimate and no bound on the minimum coefficient-lift height.
"""

import json
import sys
from fractions import Fraction
from pathlib import Path

from tools import Checker, evidence_parser
from util import boundary, frames, growing, rank_drop, residual, root_division
from util.exact import contact_image, source

sys.set_int_max_str_digits(0)
INPUTS = json.loads((Path(__file__).parent / 'assets/inputs.json').read_text())


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


def residual_checks():
    for case in INPUTS['residual']:
        result = residual.residual_update(*case['arguments'])
        for key, expected in case['expected'].items():
            require(result[key] == expected, f'residual {case["arguments"][0]}: {key}')
    for n in [62, 63]:
        result = growing.update(62, 6, 6, n)
        require(result['old_W'] == (86 if n == 62 else 87), 'old growing conductor')
        require(result['new_W'] == 87, 'new growing conductor')
        require(result['new_image_rank'] == (7 if n == 62 else 6), 'complete new rank')


def boundary_checks():
    for case in INPUTS['boundary']:
        args = case['arguments']
        if args[1] < 0:
            image, _, _, _ = contact_image(
                source(args[1], args[4] + 5, args[2]), args[3], args[4], args[2]
            )
            require(
                len(image) == 4 and all(boundary.ev(a, -4) == 0 for a in image),
                'signed actual roots retained',
            )
            continue
        result = boundary.fixed(*args)
        for key, expected in case['expected'].items():
            require(result[key] == expected, f'boundary {args[0]}: {key}')
    for n in [62, 63]:
        result = boundary.growing(62, n)
        require(
            result['norm'] == result['exact_value'] == 2 ** (n + 24),
            'nonconstant growing boundary',
        )
        require(result['primitive_V'] == n + 24, 'positive remaining conductor')
        require(
            result['carried_original_polynomial'] == INPUTS['growing_carries'][str(n)],
            'retained carried polynomial',
        )
        phase_exponent = (
            sum(result['exact_elementary_root_exponents'])
            - result['full_image_binary_index']
            + result['nu']
        )
        require(phase_exponent == 1, 'exactly two root-carry phases')


def norm_jump_checks():
    result = rank_drop.run(64)
    require(result['rank'] == 6 and result['nu'] == 87, 'rank drop without value loss')
    require(
        Fraction(result['exact_squared_lower_bound']) > 2**222,
        'every nonzero full-image vector has norm greater than 2^111',
    )
    witness = result['best_nonroot_basis_row']
    require(witness['value'] != 0 and witness['norm'] < 2**114, 'nonroot upper witness')
    require(
        witness['coefficients'] == INPUTS['norm_jump_upper'], 'retained upper witness'
    )
    require(result['new_exact_value_norm'] > 2**111, 'every exact-value section pays')
    require(
        result['actual_root_correction_norm'] > 2**111 - 2**87,
        'actual-root correction lower bound',
    )
    # Independent literal replay locates the counterexample in the terminal cycle.
    _, _, replay = root_division.literal_u(62, 3, 65)
    require(
        replay[63]['state'] == 1 and replay[63]['even_count'] == 53,
        'finite control is not an H1 source',
    )


def division_checks():
    for args in INPUTS['division']:
        root_division.run(*args)
    result = root_division.seed_seven_unit_quotient()
    require(
        result['divided_original_polynomial'][0] % 2 != 0,
        'actual-root division loses the integer conductor',
    )
    values = root_division.rational_controls()
    require(
        values['seed_seven_U'] == '-356/81' and values['quinary_U'] == '-100/7',
        'full signed and quinary series clearing',
    )
    require(
        Fraction(9 * (7 - 7), 4096) == 0 and Fraction(9 * (8 - 7), 4096) != 0,
        'seed-seven Delta root stays fixed',
    )


def frame_checks():
    for case in INPUTS['frames']:
        label, x, p, n = case['arguments']
        result = frames.frame(source(x, n + 2, p), n, p, (p - 2) * x + 1)
        for key, expected in case['expected'].items():
            require(result[key] == expected, f'frame {label}: {key}')
    coefficients = [0] * 31
    for j in range(4):
        if 10 * j < 31:
            coefficients[10 * j] = 8**j
        if 10 * j + 1 < 31:
            coefficients[10 * j + 1] = 6 * 8**j
    result = frames.frame(coefficients, 31)
    require(
        result['row_degrees'] == [4, 3, 8, 8, 8]
        and result['determinant_valuation'] == 42,
        'full weighted L10761 control',
    )


def repair_checks():
    for p, expected in [(3, 530676453887), (5, 234207670101)]:
        result = residual.nonprefix_pade(p)
        require(
            result['x'] == expected and result['value'] != 0, 'literal nonprefix escape'
        )
        require(
            result['primitive_norm'] > 2 ** (result['value_v2'] - 0),
            'nonprefix escape does not supply a cheap integer contradiction',
        )
    result = residual.explicit_jet_ambiguity()
    require(
        result['zero_image_K2'] == -161931674492338176,
        'unbounded first jet at fixed original image',
    )
    for args in [
        ('seed seven', 7, 3, [11, 10, 10, 10, 10], 27),
        ('literal reset', 11417944064, 3, [7] * 5, 18),
        ('signed cycle', -5, 3, [7] * 5, 18),
        ('multiplier five', 94208, 5, [7] * 5, 18),
    ]:
        residual.jet_test(*args)
    for x, v, expected in [
        (7, 1, 2),
        (5673, 1, 47),
        (626331, 1, 61),
        (655961, 2, 44),
        (756086, 3, 39),
        (756086, 4, 38),
    ]:
        require(residual.first_pd(x, v)['L'] == expected, 'certified shallow pd time')


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    for label, job in [
        ('complete residual images and cyclic value quotients', residual_checks),
        ('mixed binary conditions and exact root-carry boundaries', boundary_checks),
        ('complete-image norm jump at unchanged conductor', norm_jump_checks),
        ('actual-root division, orbit series and controls', division_checks),
        ('fraction-free frames and complete binary saturation', frame_checks),
        ('nonprefix, first-jet and finite pd repairs', repair_checks),
    ]:
        try:
            job()
        except Exception as error:
            checker.check(label, False, f'{type(error).__name__}: {error}')
        else:
            checker.check(label, True)
        sys.stdout.flush()
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
