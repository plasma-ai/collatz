"""Exact checks for L2465. Default and --quick have identical declared scope."""
from pathlib import Path
import sys
from tools import evidence_parser


def main():
    evidence_parser(__doc__).parse_args()
    here = Path(__file__).resolve().parent
    root = here.parents[4]
    sys.path.insert(0, str(root/'wiki/research/g0_cycles/integral_return_folding/evidence/util'))
    sys.path.insert(0, str(here/'util'))
    import closure_calculus as common
    import pointwise_surgery as work
    words = ('BBBABBBABABBBABB', 'BAABBBBBBAABAABBBABBBBBAAB', 'BABBAAAABAABBABABBAAABBBBAAAABAABBAB')
    expected = ((1204,8,14,2,1), (2924,0,44,9,20), (4664,0,153,59,52))
    for word, wanted in zip(words, expected):
        row = work.surgery(word)
        actual = tuple(row[key] for key in ('single_transfers','admitted_single_transfers','admitted_disjoint_double_transfers','strict_exit_savings','equal_exit_minimum_savings'))
        common.require(actual == wanted, 'complete surgery domains and savings')
        print({key: row[key] for key in ('K','A','g','single_transfers','admitted_single_transfers','admitted_disjoint_double_transfers','strict_exit_savings')})
    trap = work.coprime_rank_trap()
    common.require(trap['two_exit_presentations'] == 480 and trap['two_exit_presentations_divisible_by_23'] == 20, 'complete two-exit trap domain')
    work.native_controls()
    common.formal_target_failure()
    print({'large_rank_trap': trap['analytic_large_rank_trap']})
    for multiplier, sign, start in ((3,-1,5),(3,-1,17),(5,1,13),(5,1,17)):
        common.native_cycle(multiplier, sign, start)
    return common.CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
