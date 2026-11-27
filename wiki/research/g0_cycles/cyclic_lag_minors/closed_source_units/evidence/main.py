"""Check the closed-source phase algebra, unit bounds and interleaving controls.

From the repository root:
  uv run --no-sync python wiki/research/g0_cycles/cyclic_lag_minors/closed_source_units/evidence/main.py

The full deterministic check reconstructs all rational cycles from committed
words, both seams, declared finite minor families, literal offset clearings,
singular full-algebra examples, the two targeted prefix edits and every short
interleaving control. Integer/Fraction arithmetic, SymPy and single-threaded
python-flint are used. Decimal displays and the height-bound numerical sanity
checks are not premises of any general proof. General statements use the
written arguments. This is author evidence, not an independent review.
Expected runtime: a few minutes. No cached success is read. Intermediate data
are recreated in a fresh directory inside ignored output/ and removed on exit.
All obligations remain active under python -O. --quick uses the same coverage.
"""

import contextlib
import io
import json
import sys
from fractions import Fraction as F
from pathlib import Path
from tempfile import TemporaryDirectory

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))
import paths
from paths import require


def retained_obligations():
    def read(name):
        return json.loads((paths.OUTPUT / (name + '.json')).read_text())

    controls = json.loads((HERE / 'assets/controls.json').read_text())
    residues = read('height_residues')
    cancellation = residues['modular_cancellation']
    require(cancellation['word'] == controls['modular_cancellation_word'],
            'retained complete 929-cancelling word')
    require(list(cancellation['changed_prefixes']) == controls['modular_cancellation_edits']
            and cancellation['gcd_D_S'] == 929 and cancellation['order_mod_prime'] == 928,
            'two-prefix chosen-prime counterexample')
    census = read('record_census')['total']
    expected = {'primitive_necklaces': 156331, 'ballot': 17612,
                'interior': 138719, 'first_rung_pass': 0,
                'ballot_with_up': 13493, 'ballot_with_short_up': 13489}
    require(all(census[k] == v for k, v in expected.items()), 'declared record census')
    adaptive = read('adaptive_minors')
    for name, counts in [('original 306', (63565, 5285, 0)),
                         ('modified 306', (63569, 5281, 0)),
                         ('third 306', (66410, 2440, 1255)),
                         ('929-cancelling 306', (63537, 5313, 2))]:
        require(tuple(adaptive[name][k] for k in ('nonzero', 'zero', 'subunit')) == counts,
                'declared adaptive mask domain: ' + name)
    selector = read('small_selectors')
    require(selector['candidates'] == 141 and selector['first_rooted_failure'] is None,
            'complete small all-minor scope')
    unit = read('units')
    for name, count in [('original 306', 2), ('modified 306', 2),
                        ('third 306', 606), ('929-cancelling 306', 2)]:
        require(unit[name]['subunit'] == count, 'declared unit family: ' + name)
        for key, value in controls['selected_unit_masks'][name].items():
            require(unit[name]['best'][key] == value, 'retained selected unit mask')
    edit = read('edited_source')
    require(edit['word'] == controls['edited_word'] and edit['subunit'] == 0
            and F(edit['best']['norm']) == 1, 'bounded unit selector counterexample')
    pivots = read('unit_pivots')
    pivot = pivots['edited_pivot']
    require(F(pivot['literal_a']) == 0 and F(pivot['literal_b']) == F(1, 2**39),
            'exact forcing-only quadratic pivot')
    border = pivots['pivot_repair']['targeted edit2']
    require(border['nonzero'] == 92416 and border['zero'] == border['subunit'] == 0,
            'every declared cubic pivot border')
    cond = read('condensation')
    require(cond['nonzero'] == 91809 and cond['zero'] == cond['subunit'] == 0,
            'every declared fraction-free quartic border')
    require(all(z['subunit'] == 0 for z in read('polynomial_units').values()),
            'declared signed and inverse-unit repairs')
    inter = read('interleaving')
    short = inter['short_interleaved']
    require([z['word'] for z in short] == controls['short_interleaved_words']
            and len(short) == 18 and all(z['strict_gap_certificate'] for z in short),
            'all eighteen retained nonbalanced interleavings')
    high = inter['specified_high_control']
    require(all(high[k] == v for k, v in controls['high_control'].items()),
            'native high-minimum offset input')
    require(high['cofactor_content'] == 1 and high['alpha'] == 5077565
            and high['beta'] == 528284879
            and F(high['least_unit_normalized_gap_norm']) == F(2083, 5077565),
            'all indices in high-minimum gap certificate')
    large = read('interleaving_large')
    for name, count in [('original 306', 0), ('modified 306', 0),
                        ('third 306', 2), ('targeted edit2', 0)]:
        require(large[name]['count'] == 485 and large[name]['subunit'] == count,
                'complete shortcut source and adjacent gaps')
        triangles = large[name]['rank_triangles']
        require(triangles['2']['subunit'] == (6 if name == 'third 306' else 0)
                and triangles['3']['subunit'] == 0, 'declared mixed-rank triangles')


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    (HERE / 'output').mkdir(exist_ok=True)
    with TemporaryDirectory(prefix='exact_', dir=HERE / 'output') as directory:
        paths.OUTPUT = Path(directory)
        # Imports occur after assigning a fresh output directory: no helper can
        # consume a cached JSON result left by an earlier check.
        import phase_tests
        import unit_tests
        import interleaving
        checks = [
            ('record identities, modular controls and charged phase minors', phase_tests.main),
            ('full algebra, unit heights, valuations and bounded repairs', unit_tests.main),
            ('complete interleaving kernels and native controls', interleaving.main),
            ('retained witnesses and exact declared finite scopes', retained_obligations),
        ]
        for label, check in checks:
            print('Checking ' + label + ' ...', flush=True)
            transcript = io.StringIO()
            try:
                with contextlib.redirect_stdout(transcript):
                    check()
            except Exception as error:
                checker.check(label, False, str(error))
                print(transcript.getvalue())
                break
            else:
                checker.check(label, True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
