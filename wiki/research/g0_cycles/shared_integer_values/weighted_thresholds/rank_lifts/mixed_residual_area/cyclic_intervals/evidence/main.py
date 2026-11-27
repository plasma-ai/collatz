"""Exact replay of primitive counterexamples and cyclic-interval residual tests.

From the repository root:
uv run --no-sync python -B wiki/research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/mixed_residual_area/cyclic_intervals/evidence/main.py

Reconstructs literal control rows, all five primitive central counterexamples,
the new nonprimitive central family, finite profile boxes and the complete
central profile graphs at d=1,2,4,8,16. Replays the 911100-word search.
All arithmetic affecting a verdict is exact; checks survive python -O.
Standard library, tools.Checker and the retained rank-lift arithmetic only.
Normally a few minutes and less than 4 GiB. No independent tier is awarded.
"""

from util import central_graph, cuts, intervals, joint, witnesses
from util.checks import need

from tools import Checker, evidence_parser


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker()
    try:
        witnesses.main()
        check.check('primitive counterexamples, clearing identity and rank-few absorption', True)
        report = joint.main()
        need(report['abstract']['states'] == 33330 and
             report['abstract']['rational_states'] == 4500, 'joint profile coverage')
        need(report['new_joint_central_control']['m'] == 239, 'dyadic central clearing')
        check.check('full joint residual identities, dependence forms and literal controls', True)
        report = cuts.main()
        need(report['random']['tested'] == 51488 and report['unit_sources'] == 9,
             'cut and height coverage')
        need(cuts.descent_certificate()['checked'] == 52, 'small central descent instances')
        check.check('unit rank cuts, height, false two-block bound and central localization', True)
        report = intervals.main()
        need(report['abstract']['states'] == 22113 and
             report['abstract']['random_states'] == 8727, 'cyclic-interval coverage')
        need(report['abstract']['random_cut_height_pass'] == 45,
             'nonvacuous N0 cut-height samples')
        check.check('cyclic interval identities and noncentral scale restriction', True)
        for d, count, slack in ((1, 0, None), (2, 1, -4), (4, 2, -18),
                                (8, 13, -14), (16, 461, -44)):
            graph = central_graph.search(d)
            need(graph['complete'], 'no graph enumeration guard reached')
            need(graph.get('low_exponent_cycles', 0) == count and
                 graph.get('best_height_slack') == slack, 'complete graph coverage')
            need(not graph['primitive_hits'] and not graph['unit_floor_hits'] and
                 graph.get('height_pass', 0) == 0, 'no compressed central candidate')
        check.check('complete central profile graph at d=1,2,4,8,16', True)
        witnesses.word_box()
        check.check('complete primitive word box and stricter central repair', True)
    except (ValueError, TypeError, KeyError, IndexError, OSError,
            ZeroDivisionError, StopIteration) as exc:
        check.check('exact evidence obligation', False, str(exc))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
