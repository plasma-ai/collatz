"""Exact author evidence for annular gluing and correction obstructions.

Default: all finite screens, roughly tens of seconds and below 1 GiB.
Integer and Fraction arithmetic only. Required witnesses are explicit in util/.
Finite checks do not prove convergence or the universal implications in prose.
Run from the repository root with uv run --no-sync python and this file path.
All failed obligations exit nonzero, also under python -O.
"""

from pathlib import Path
import json
import sys

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from util import annular, centers, checks


def run(group=None):
    parser = evidence_parser(__doc__, quick=False)
    if group is None:
        parser.add_argument('--select', default='all', choices=['all'] + ['L500' + str(i) for i in range(7)])
    parser.add_argument('--outdir', type=Path, default=HERE / 'output')
    args = parser.parse_args()
    chosen = group if group is not None else args.select
    outer = Checker()
    try:
        if chosen == 'all':
            data = {'annular': annular.collect(), 'centers': centers.collect()}
        elif chosen == 'L5000':
            data = annular.cardinality_escrow_tests()
        elif chosen == 'L5001':
            data = annular.envelope_tests()
        elif chosen == 'L5002':
            data = {'formula': centers.direct_formula_check(),
                    'steps': centers.single_step_tests(), 'returns': centers.return_tests()}
        elif chosen == 'L5003':
            data = centers.unbounded_logarithmic_excess()
        elif chosen == 'L5004':
            data = {'arbitrary_unbounded_rebate': centers.every_unbounded_rebate_pole(),
                    'full_rebate': centers.full_rebate_pole()}
        elif chosen == 'L5005':
            data = centers.regularized_center_test()
        elif chosen == 'L5006':
            data = {'fixed_price': annular.nonreturn_failure(8, 1 << 18),
                    'dwell': [annular.arbitrary_dwell(L) for L in (1, 4, 8, 16, 32, 64, 128)]}
        else:
            raise ValueError(chosen)
        outer.check('all exact obligations in the selected scope', checks.checker.passed)
    except Exception as exc:
        outer.check('selected evidence completes without a failed obligation', False,
                    type(exc).__name__ + ': ' + str(exc))
        return outer.finish()
    args.outdir.mkdir(parents=True, exist_ok=True)
    (args.outdir / (chosen + '.json')).write_text(json.dumps(data, indent=2) + '\n')
    return outer.finish()


if __name__ == '__main__':
    raise SystemExit(run())
