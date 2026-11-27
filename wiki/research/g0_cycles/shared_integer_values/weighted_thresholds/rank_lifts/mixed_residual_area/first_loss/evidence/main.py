"""Exact first-loss alternatives, controls and bounded repair tests.

From the repository root:
uv run --no-sync python -B wiki/research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/mixed_residual_area/first_loss/evidence/main.py

Replays the terminal K<=8, e<=4 box; 101 surviving dependence states;
392 equal-profile sources at 65 scales; 11,333 primitive clearings; and
the seed-bounded offset search documented in evidence/_index.md. Checks
both literal congruent offset witnesses. Standard-library exact arithmetic,
tools.Checker and the retained rank-lift ledger; no private inputs or cached
success. Normally a few minutes, less than 4 GiB. Finite checks do not prove
unit positivity propagation or the primitive-content proposal.
"""

from util import dependence, equal_profile, offset_search, primitive_control, terminal

from tools import Checker, evidence_parser


def main() -> int:
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker()
    try:
        data = terminal.main()
        for pair, count in (((3, 1), 1), ((3, -1), 3), ((5, 1), 2), ((5, -1), 1)):
            stats = data['bounded']['stats'][str(pair)]
            terminal.L.need(stats['words'] == 11590 and stats['integer'] == count,
                            'terminal word-box coverage and integer closure count')
        expected = {'minus5': (1, 0), 'minus17': (8, -1), 'five13': (16, -3),
                    'five17': (4, 0), 'offset5_19': (8, 2),
                    'offset5_187': (128, -3), 'offset59': (64, 4)}
        for rec in data['controls']:
            if rec['name'] in expected:
                scale, total = expected[rec['name']]
                row = next(r for r in rec['rows'] if r['d'] == scale)
                terminal.L.need(row['total'] == total, 'displayed terminal row total')
        check.check('terminal identities, literal controls and complete bounded box', True)

        data = dependence.main()
        terminal.L.need(data['bounded_sources'] == 392 and data['tested'] == 101,
                        'dependence test coverage')
        terminal.L.need(data['counts'] == {'independent': 40, 'zero': 57, 'noncentral': 4},
                        'dependence branch counts')
        check.check('dependence alternatives and offset-1225 first-loss witness', True)

        data = equal_profile.main()
        terminal.L.need((data['sources'], data['equal_profiles'], data['negative'],
                         data['positive'], data['zero']) == (392, 6, 6, 0, 0),
                        'equal-profile coverage and certified deficit signs')
        terminal.L.need(all(r['floor_failure'] is not None for r in data['cases']),
                        'all tested equal-profile unit sources fail a floor')
        check.check('equal profiles, exact deficit intervals and large offset witness', True)

        data = primitive_control.main()
        for field, value in {'tested': 11333, 'above_forcing': 392, 'central': 756,
                             'central_above': 9, 'unit_congruent': 0,
                             'eligible': 2156, 'eligible_above': 78}.items():
            terminal.L.need(data[field] == value, f'primitive-clearing coverage: {field}')
        check.check('primitive-clearing central and unit-congruent domains', True)

        data = offset_search.main()
        terminal.L.need((data['primitive_cycles'], data['above_forcing'],
                         data['eligible_states'], data['truncated']) == (110, 2, 5, 0),
                        'seed-bounded offset coverage with no reached guard')
        terminal.L.need(not data['counterexamples'], 'no central counterexample in bounded search')
        check.check('seed-bounded primitive offset search', True)
    except (ValueError, TypeError, KeyError, IndexError, OSError, ZeroDivisionError, StopIteration) as exc:
        check.check('finite evidence obligation', False, str(exc))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
