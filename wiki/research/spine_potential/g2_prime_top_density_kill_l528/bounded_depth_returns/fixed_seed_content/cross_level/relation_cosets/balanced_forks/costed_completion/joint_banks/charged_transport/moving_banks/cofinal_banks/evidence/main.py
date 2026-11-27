"""Exact finite evidence for L4334--L4337 and their height scope controls."""
import importlib
import json
from fractions import Fraction
from pathlib import Path
import sys
from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))


def encode(value):
    if isinstance(value, Fraction):
        return [value.numerator, value.denominator]
    raise TypeError(type(value))


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker()
    report = {}
    names = ('transport', 'rank_forcing', 'four_exit', 'dominance', 'side_tests',
             'lattice_transport', 'output_transport', 'direction_transport',
             'delayed_failure', 'delayed_short', 'accounting')
    for name in names:
        try:
            report[name] = importlib.import_module(name).run()
        except Exception as exc:
            check.check(name, False, repr(exc))
            return check.finish()
        check.check(name, True)
    stats = report['transport']['stats']
    rank = report['rank_forcing']['stats']
    overlap = report['lattice_transport']['summary']
    checks = {
        'declared_triple_identity_coverage': sum(v for k, v in stats.items() if k.startswith('(')) == 9605 and stats['collinearity_identity'] == 1712 and report['transport']['mixed_tied_minimum_count'] == 3018 and stats['transport_banks'] == 2083 and stats['transport_shifts'] == 10415,
        'declared_rank_selections': rank == {'unique_minimum_banks': 32, 'dyadic_threshold_banks': 79, 'real_threshold_banks': 17},
        'declared_overlap_coverage': overlap['tested'] == 58 and overlap['controls'] == 15 and overlap['nontrivial_kernel_defects'] == 18 and overlap['nontrivial_image_defects'] == 5 and overlap['maximum_kernel_defect'] == 1309,
        'declared_delayed_constructions': len(report['delayed_failure']) == 36 and sum('verdict' not in r for r in report['delayed_failure']) == 35,
        'qualified_residue_bounds': report['side_tests']['residues']['qualified_lower_bound_cases'] == 144,
        'four_exit_complete_and_scoped_skips': len(report['four_exit']) == 77 and sum(r['verdict']=='complete' for r in report['four_exit']) == 32,
        'all_output_optimizations_complete': len(report['output_transport']) == 24 and all(r['overlap_minimum']['verdict'] == 'complete' for r in report['output_transport']),
        'all_direction_optimizations_complete': len(report['direction_transport']) == 24 and all(r['union_minimum']['verdict'] == r['overlap_minimum']['verdict'] == 'complete' for r in report['direction_transport']),
        'all_delayed_short_optimizations_complete': len(report['delayed_short']) == 15 and all(r['verdict']=='complete' and r['cheaper_than_every_odd_zero'] for r in report['delayed_short']),
        'all_accounting_shifts_reconstructed': len(report['accounting']) == 72,
    }
    for name, okay in checks.items():
        check.check(name, okay)
    witnesses = [r for r in report['direction_transport'] if r['z']==28 and r['times']==[2,8,10,13,17] and tuple(r['primitive']) == (-1287086810949, -1165754667124)]
    check.check('named_projective_price_counterexample', bool(witnesses) and all(r['union_minimum']['cost']==223683280136 and r['overlap_minimum']['cost']==2202201779720 for r in witnesses))
    output = HERE / 'output'
    output.mkdir(exist_ok=True)
    (output / 'replay.json').write_text(json.dumps(report, default=encode, indent=2) + '\n')
    return check.finish()


if __name__ == '__main__':
    sys.exit(main())
