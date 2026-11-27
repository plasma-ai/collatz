"""Recompute exact adaptive-packet evidence from definitions.

Full mode checks all declared searches, including all forty affordable
envelopes of the five-reset ramp. Quick mode checks the initial fixtures,
quadratic enumeration, signed merging inequalities, and displayed repairs;
it does not certify the exhaustive three-correction absence or path optima.
"""
import json
import sys
from tools import evidence_parser
from util import enumeration, fixture_graphs, ordered_paths, shifted_search, support_search
from util.validation import CHECKER, OUTPUT, require

def main():
    args = evidence_parser(__doc__).parse_args()
    OUTPUT.mkdir(exist_ok=True)
    support_search.main()
    if args.quick:
        enumeration.self_checks()
        ordered_paths.merging_barrier_tests()
        for C, a, D, K, terms, P in (
            (735784441, 20, 14, 22, ((17,0,16),(-35,3,6),(1,22,0)), 595),
            (265058387, 19, 13, 21, ((41,0,3),(-1,10,9),(17,24,0)), 697),
        ):
            require(sum(support_search.value(t) for t in terms) == C, 'displayed signed repair')
            require(P**3 < 1 << (2*K-D), 'displayed repair gains')
            require(support_search.nonzero_subsums(terms), 'displayed repair correction subsums')
        print('QUICK: exhaustive three-correction searches and ordered optima omitted.')
        return CHECKER.finish()
    enumeration.main()
    ordered_paths.main()
    fixture_graphs.main()
    shifted_search.main()
    enum = json.loads((OUTPUT / 'enumeration.json').read_text())
    paths = json.loads((OUTPUT / 'ordered_paths.json').read_text())
    graphs = json.loads((OUTPUT / 'fixture_graphs.json').read_text())
    shifted = json.loads((OUTPUT / 'shifted_search.json').read_text())
    require([len(row['states']) for row in enum['three']] == [1,1,0], 'strict original three-correction counts')
    require(all(not row['states'] for row in enum['shifted']), 'all eight strict shifted two-correction classes empty')
    require(len(enum['longer_slacks']) == 40 and all(not row['states'] for row in enum['longer_slacks']), 'all forty affordable envelopes exhausted and empty')
    expected = [[1,4,18,110,1], [1,13,22,110,1], [0,0,3,9,76,1]]
    require([[row['count'] for row in s['states']] for s in enum['suffixes']] == expected, 'complete suffix counts')
    require([row.get('exact_debt_factor') for row in paths['ordered']] == ['1','42875/42592',None], 'ordered minimum debt factors')
    require(paths['width_five']['least_loss']['exact_debt_factor'] == '1', 'width five zero-loss repair')
    require([len(row['strict_states']) for row in enum['actual_seven']] == [0,62,159,174,117,167,66,46], 'fixed-bank seed-seven counts')
    require([len(row['three'].get('ancestry_zero_exclusions',[])) for row in enum['actual_seven']] == [0,8,38,68,102,164,236,387], 'seed-seven bank-containing zero exclusions')
    require([row['least_loss']['exact_debt_factor'] for row in graphs] == ['1','125/32','1','117649/32768','1','1'], 'other fixture graph debt factors')
    varying = next(row for row in graphs if row['name'] == 'varying3322')
    require([row['count'] for row in varying['suffix']['states']] == [73,127,63,1], 'varying 3322 complete support lists')
    require(shifted['tested'] == 13446048 and not shifted['states'], 'bounded shifted three-correction construction count and failure')
    longer = enumeration.pole_fixture('ladder_five', list(range(2,8)), [1]*5)
    short = support_search.exact_short_gain_search(longer['C'],longer['a'],longer['K'],longer['D'],longer['N'])
    require(short['count'] == 0, 'five-reset ramp all-envelope one/two-correction absence')
    (OUTPUT / 'longer_short.json').write_text(json.dumps(short, indent=2) + '\n')
    return CHECKER.finish()

if __name__ == '__main__':
    sys.exit(main())
