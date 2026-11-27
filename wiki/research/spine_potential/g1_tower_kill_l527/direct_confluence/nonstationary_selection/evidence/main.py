# evidence: full
"""Rebuild the nonstationary polynomial and complete-class finite evidence.

Domain: three clean translated determinants, 768 cofactor tests, twelve
ternary controls, 75 row-operator tests, fifteen divided-derivative families,
24 complete primal/dual classes, twelve image-kernel splits, 27 geometric
and eighteen nongeometric basis tests, fifteen kernel equalities, one full
negative odd-dual witness and its wider-grade repair, three weighted bases
and retained affine witnesses, 144 full-prefix lifts, twelve integer shape
controls and nine exact weighted Schur transitions. Functional and ordinary
integer-chain controls are also rebuilt. Exact integer/rational arithmetic
uses python-flint and the declared in-tree helper modules. The generic
proofs are on the owning claim pages; this finite domain proves no H1
supplier. Default coverage is complete. Expected runtime: several minutes;
allow four GiB. No Lean, private file, network or held paper is needed.

Run from the repository root:
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/direct_confluence/nonstationary_selection/evidence/main.py
"""
from contextlib import redirect_stdout
from fractions import Fraction
from io import StringIO
import json
from pathlib import Path
import sys

ROOT = next(p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file())
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(HERE / 'util'))
sys.set_int_max_str_digits(0)
from tools import Checker, evidence_parser
import experiments as A
import selection as S
import obligations as O


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    expected = json.loads((HERE / 'assets/finite_cases.json').read_text())
    output = HERE / 'output'
    output.mkdir(exist_ok=True)
    normal_embed = S.H.embed

    def run(label, function, args=(), fast=False):
        print('CHECK', label, flush=True)
        previous = sys.argv
        sys.argv = [previous[0], label, *map(str, args)]
        S.H.embed = normal_embed
        S.common.kernel = S.fast_kernel if fast else S.H.checked_kernel
        stream = StringIO()
        try:
            with redirect_stdout(stream):
                result = function()
            if result is None:
                result = [json.loads(line) for line in stream.getvalue().splitlines() if line]
                result = [row for row in result if 'event' not in row]
            (output / f'{label}.json').write_text(json.dumps(result, indent=2) + '\n')
            return result
        finally:
            sys.argv = previous
            S.H.embed = normal_embed

    def compare(actual, wanted):
        return len(actual) == len(wanted) and all(
            all(row.get(key) == value for key, value in target.items())
            for row, target in zip(actual, wanted))

    try:
        translated = run('translations', O.translations)
        fields = ('M','h','deriv_margins','nu3_P','v2_t','v3_c','v2_W0_C2','v2_W0_at_C2minus_t')
        targets = [{k:r[k] for k in fields} for r in expected['translations']]
        A.require(compare(translated, targets), 'all exact translated obligations agree')
        A.require([r['primitive_margin'] for r in translated] == [-148,-996,-6061],
                  'full primitive translated margins')
        A.require([r['consuming_power'] for r in translated] == [1,2,4],
                  'identified ternary consuming powers')
        checker.check('complete translations, divided derivatives and all coefficient contents', True)

        rank = run('cofactor', A.rank_formula)
        A.require(rank == [dict(cases=768, odd_cofactor_cases=454, exact=True)], 'declared cofactor domain')
        ternary = run('cofactor_controls', O.cofactor_controls)
        A.require(len(ternary)==12, 'all ternary boundary controls run')
        checker.check('raw cofactor theorem and its even-cofactor boundary', True)

        rows = run('rows_zero', A.row_annihilator, [0]) + run('rows_one', A.row_annihilator, [1])
        A.require(compare(rows, expected['rows']), 'all paid row-operator prices agree')
        derivatives = run('derivatives', A.derivatives)
        A.require(len(derivatives)==15, 'all fifteen derivative families run')
        for family in derivatives:
            base = family['derivatives'][0]
            for row in family['derivatives']:
                A.require(row['margin']*base['degree'] <= base['margin']*row['degree'],
                          'undifferentiated polynomial has the largest conservative per-degree margin')
                if family['source'] != 'base':
                    A.require(row['margin']<=0, 'no tested perturbed derivative has positive surplus')
        checker.check('75 paid row operators and every retained divided derivative', True)

        contacts = run('contacts', A.full_contacts)
        contact_key = lambda row: (row['source'], row['n'], row['N'], row['t'])
        A.require(compare(sorted(contacts, key=contact_key), sorted(expected['contacts'], key=contact_key)),
                  'all full contact prices agree')
        A.require(all(r['exact_primal'] and r['exact_dual'] for r in contacts),
                  'every primal and dual enumeration completes')
        split = run('image_kernel', A.kernel_split)
        A.require(len(split)==12 and all(not r['minimizer_vanishes_on_image_kernel'] for r in split),
                  'all twelve full minimizers retain nonzero image-kernel restrictions')
        A.require(all(Fraction(r['full_mu2'])<Fraction(r['image_mu2']) for r in split),
                  'image quotient alone overstates every tested complete minimum')
        checker.check('24 complete classes and twelve full image-kernel comparisons', True)

        basis = run('basis', A.basis_sweep)
        variable = run('variable_clock', A.variable_clock)
        A.require(compare(basis,expected['basis']), 'all 27 geometric complete-basis certificates agree')
        A.require(compare(variable,expected['variable_clock']), 'all eighteen nongeometric certificates agree')
        kernel = run('kernel', S.check_kernel)
        A.require(len(kernel)==15 and all(r['same'] for r in kernel), 'fifteen full saturated-kernel equalities')
        checker.check('complete bases on geometric and nongeometric clocks', True)

        dual = run('negative_class', S.dual_witnesses, ['656:1302:1532'], fast=True)
        A.require(len(dual)==1 and Fraction(dual[0]['theta2'])<Fraction(1,2**68),
                  'explicit full odd dual proves Theta squared below two to minus68')
        A.require(dual[0]['every_basis_B_gt_2_to_tplus1'], 'exact Gram determinant obstructs every basis')
        wide = run('wider_grade', O.wider_grade_certificate, fast=True)
        A.require(wide['basis_theta_bits']>=339 and wide['rank']==21, 'paid wider-grade repair')
        checker.check('complete narrow-window failure and fully paid larger grade', True)

        weighted = run('weighted', S.weighted_tests, fast=True)
        A.require(compare(weighted,expected['weighted']), 'weighted complete-basis and primitive prices agree')
        realized = run('ordinary_witnesses', S.verify_weighted_witnesses, fast=True)
        A.require(len(realized)==3 and all(r['complete_contact'] and r['positive_single_prefix'] for r in realized),
                  'all retained coefficients have an independent literal positive-integer replay')
        prefix = run('prefix', S.prefix_tests, fast=True)
        A.require(len(prefix)==9 and sum(r['rank'] for r in prefix)==144, 'all144 complete prefix lifts run')
        checker.check('weighted original images, complete contents and all full-prefix lifts', True)

        shape = run('shape', S.integer_shape_controls, fast=True)
        A.require(len(shape)==12 and all(Fraction(r['integer_theta_upper2'])<=785 for r in shape),
                  'actual integer dual preserves every shape control ceiling')
        schur = run('schur', S.weighted_schur_tests, fast=True)
        A.require(compare(schur,expected['schur']), 'all weighted full-dual orders agree')
        A.require(all(r['old_exact'] and r['new_exact'] and r['uniform_debit_vacuous'] for r in schur),
                  'all nine full minima complete and every scalar debit is vacuous')
        checker.check('integer shape obstruction and full weighted Schur transitions', True)

        functional = run('functional', A.functional_tests)
        A.require(len(functional)==1, 'functional identity and digit-state controls run')
        integers = run('integer_chains', O.integer_chains)
        A.require([r['outside_core_bits'] for r in integers]==[339,338,339], 'ordinary values are not two-three units')
        checker.check('functional boundary and single-integer recurrence controls', True)
    except Exception as exc:
        checker.check('complete declared evidence domain', False, str(exc))
        return checker.finish()
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
