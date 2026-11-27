"""Exact checks for L2462. Default and --quick have identical declared scope."""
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
    result = common.finite_anchors()
    common.require(result['initial_states'] == 299, 'finite anchor sample domain')
    common.require(work.phase_normalizations() == 510, 'finite phase-word domain')
    ordinary = work.ordinary_escape_prefix()
    print({'finite_anchors': result, 'ordinary_prefix': ordinary})
    for multiplier, sign, start in ((3,-1,5),(3,-1,17),(5,1,13),(5,1,17)):
        common.native_cycle(multiplier, sign, start)
    return common.CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
