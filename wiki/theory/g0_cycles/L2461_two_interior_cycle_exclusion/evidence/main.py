"""Exact checks for L2461. Default and --quick have identical declared scope."""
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
    import two_segments as work
    import simple_pair_checks
    sep = work.count_separation()
    counts = work.census()
    common.require(counts['presentations'] == 3599043 and counts['positive_conductor_presentations'] == 1785504, 'complete two-interior domain')
    common.require(counts['positive_with_a_repeated_segment'] == 1007448 and counts['positive_with_both_segments_repeated'] == 204506, 'repetition subdomains')
    samples = simple_pair_checks.main()
    common.require(samples['examples'] == {'expanding': 192, 'contracting': 384}, 'ordinary segment sample domain')
    common.segment_failures()
    print({'separation_S_max': sep['S_max'], 'census': counts, 'ordinary_segments': samples})
    for multiplier, sign, start in ((3,-1,5),(3,-1,17),(5,1,13),(5,1,17)):
        common.native_cycle(multiplier, sign, start)
    return common.CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
