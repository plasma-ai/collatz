"""Exact finite evidence for one-drop sources, prime tails and canonical gaps.

Rebuilds five retained literal words; checks coefficient classification,
primitive gluing, the finite repunit proof leg, two false universal claims,
full cyclic responses, four finite cylinders, wrap polynomials, matched-top
identities, local projection and four native control cycles. The asymptotic
probability arguments remain author proofs, not computation certificates.
"""
import json
from pathlib import Path
import subprocess
import sys

from tools import Checker, evidence_parser

HOME = Path(__file__).resolve().parent
OUTPUT = HOME / 'output'
CHECKER = Checker()


def require(ok, message):
    if not CHECKER.check(message, bool(ok)):
        raise ArithmeticError(message)


def run(name):
    product = OUTPUT / (name + '.json')
    product.unlink(missing_ok=True)
    print('Rebuilding ' + name, flush=True)
    with (OUTPUT / (name + '.log')).open('w') as stream:
        process = subprocess.run(
            [sys.executable, '-O', str(HOME / 'util' / (name + '.py'))],
            stdout=stream, stderr=subprocess.STDOUT, check=False)
    require(process.returncode == 0, name + ': fresh optimized exact replay')
    require(product.is_file(), name + ': new result exists')
    return json.loads(product.read_text())


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    OUTPUT.mkdir(exist_ok=True)
    top = run('top_coefficients')
    require(len(top['sources']) == 5 and top['classification']['limit'] == 160,
            'five retained source words and the full width-160 coefficient domain')
    gluing = run('gluing')
    require(len(gluing['sources']) == 2, 'both declared gluing and local slope inputs')
    witness = run('height_witness')
    require(witness['common_labels'] == [231] and witness['J'] == 39,
            'pinned sole common label and top height in the uniqueness counterexample')
    require(witness['first']['branch'] == [1, 4] and witness['second']['branch'] == [1, 4],
            'actual equal units of the lower-height counterexample')
    require(witness['first']['vector'] == [[139, 21], [162, -85], [231, 64]] and
            witness['second']['vector'] == [[148, 9], [169, -73], [231, 64]] and
            witness['first']['heights'] == [31, 33, 39] and
            witness['second']['heights'] == [30, 33, 39] and
            witness['first']['sign'] == witness['second']['sign'] == 1,
            'pinned canonical coefficients, unequal lower heights and positive signs')
    repunits = run('repunits')
    require(repunits['finite_proof']['limit'] == 63 and
            repunits['finite_proof']['pairs'] == 42 and
            repunits['finite_proof']['max_ternary_difference'] == 2,
            'complete finite repunit proof domain and quotient exponent')
    identities = run('identities')
    require(len(identities['constants']) == 5 and len(identities['response']) == 3 and
            identities['virtual_checks'] == 4060 and len(identities['controls']) == 4,
            'retained affine constants, complete responses, virtual values and native cycles')
    cylinders = run('cylinders')
    require(len(cylinders['checks']) == 2, 'both single-prime cylinder directions')
    reset = run('binary_reset')
    require(len(reset) == 2 and all(r['completions'] == 64 and
            r['form_residues'] == 64 and r['forced_state_residues'] == 64 for r in reset),
            'both internal binary cylinders, all completions and pinned later labels')
    shifted = run('shifted_value')
    require(shifted['continued_fraction_index'] == 339 and
            shifted['v3_x3_plus_one'] == 8 and shifted['K_digits'] == 175,
            'exact rational logarithm and modular proof of the shifted-value counterexample')
    wrap = run('wrap_polynomials')
    require([r['stats'] for r in wrap['sources']] == [
            {'gcd_degree_0': 11712, 'gcd_degree_1': 1536},
            {'gcd_degree_0': 11736, 'gcd_degree_1': 1512}] and
            all(not r['non_dyadic_unit_or_quadratic'] for r in wrap['sources']),
            'both full literal wrap domains and their actual reduced common factors')
    roots = run('wrap_roots')
    require(roots['counts'] == {'arcs': 23260, 'coefficient_content_root': 53} and
            not roots['witnesses'] and len(roots['unrestricted']) == 4,
            'declared local affine root domain and unrestricted-weight counterexamples')
    matched = run('matched_top')
    sums = {key: sum(r['stats'].get(key, 0) for r in matched['sources'])
            for key in ('forms', 'matched_comparisons', 'separated_middle_bound', 'lower_pencils')}
    require(sums == {'forms': 79540, 'matched_comparisons': 73936,
                     'separated_middle_bound': 3028, 'lower_pencils': 537964},
            'full declared matched-top and lower-pencil finite domains')
    projection = run('projection')
    require(sum(r['stats']['literal_remainders'] for r in projection['sources']) == 7040 and
            sum(r['stats']['top_factor_identities'] for r in projection['sources']) == 28160 and
            sum(r['stats']['nonunit_entry_templates'] for r in projection['sources']) == 2860,
            'all local norm projections including nonunit clearing denominators')
    require(81**10 * 24 > 3 * 64**10 * 54,
            'response spacing includes unequal conditioned coin sizes')
    return CHECKER.finish()


if __name__ == '__main__':
    sys.exit(main())
