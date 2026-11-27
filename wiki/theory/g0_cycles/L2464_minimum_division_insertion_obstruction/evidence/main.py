"""Exact checks for L2464. Default and --quick have identical declared scope."""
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
    import closure_alternatives as work
    result = work.minimum_period_cell()
    insertions = work.added_divisions()
    common.require(insertions['zero_insertion_examples'] == 128, 'division-insertion sample domain')
    print({'finite_counts': result, 'insertions': insertions})
    for multiplier, sign, start in ((3,-1,5),(3,-1,17),(5,1,13),(5,1,17)):
        common.native_cycle(multiplier, sign, start)
    return common.CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
