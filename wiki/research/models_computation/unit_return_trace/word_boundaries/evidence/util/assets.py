"""Check retained formula inputs against freshly reconstructed exact results."""
from fractions import Fraction
import json
from pathlib import Path

from checks import require
from rotation_defect import mechanical

BASE = Path(__file__).resolve().parents[1]


def read(name):
    return json.loads((BASE / 'output' / (name + '.json')).read_text())


def main():
    inputs = json.loads((BASE / 'assets' / 'inputs.json').read_text())
    rotations = read('rotation_defect')
    require(rotations['primitive_binary_counterexample']['word'] == inputs['binary_word'],
            'binary-exponent witness is the retained exact word')
    small = rotations['one_edit_full_denominator_counterexample']
    small_input = inputs['one_edit']
    require(small['base'] == mechanical(small_input['r'], small_input['b']),
            'specified one-edit mechanical base')
    require(int(small['gcd']) == inputs['one_edit']['gcd'] and
            small['edit_position'] == inputs['one_edit']['position'], 'small one-edit witness')
    large = rotations['unbalanced_high_profile']
    large_input = inputs['eight_edits']
    expected_word = mechanical(large_input['r'], large_input['b'])
    for j in large_input['positions']:
        expected_word[j], expected_word[j+1] = expected_word[j+1], expected_word[j]
    require(large['word'] == expected_word and sum(expected_word) == large_input['A'],
            'specified eight-edit word and total exponent')
    require(large['adjacent_swaps'] == inputs['eight_edits']['positions'], 'eight prescribed edits')
    require(large['minimum_rotation_hamming'] == 34, 'no two-mismatch rotation pair')
    require(large['sparse_signed_flux']['term_count'] == 17 and
            large['sparse_signed_flux']['gcd_D_flux'] == '1', '17-term unit certificate')
    require(large['first_negative_ternary_tail'] == 11 and large['certified_exit_depth'] == 13,
            'large rational height boundary')
    require(read('signed_tests')['strong_pseudo']['phases'] == inputs['pseudo_phases'],
            'exact reduced-constraint counterexample')
    rows = read('strip_certificate')
    require([[r['width'], r['mu']] for r in rows[:6]] == inputs['strip_rows'], 'specified strip widths')
    for row in rows[:6]:
        require(int(row['upper_N'])**row['mu'] < 3**512, 'strict integer strip-rate comparison')
    coverage = read('phase_cover')
    require(coverage['best_n'] == 52, 'specified mantissa cover')
    require(Fraction(int(coverage['bound_numerator']), int(coverage['bound_denominator'])) > Fraction(97, 50),
            'strict rational spread bound')
    require([r['trace'] for r in read('joint_radix')['phase_label_repair'][:5]] == [1, 0, 0, 3, 3],
            'five required traces with phases retained')
    print('Retained inputs and displayed exact certificates checked.')


if __name__ == '__main__':
    main()
