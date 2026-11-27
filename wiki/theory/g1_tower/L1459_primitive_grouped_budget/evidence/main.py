"""Re-run the exact witnesses and finite checks for L1458 through L1461.

The written proofs, not these finite ranges, establish the universal claims.
No external solver, cached output or private input is used.
"""

from __future__ import annotations

import json
from pathlib import Path

from tools import evidence_parser
from util import base, grouping, lattice, series


def main():
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument('--outdir', type=Path, help='optional directory for recomputed diagnostics')
    args = parser.parse_args()
    result = {
        'weighted_and_raw': base.run_checks(),
        'merge_family': grouping.parameter_family(),
        'fixed_bank': grouping.fixed_bank_case(),
        'normalization_partitions': grouping.normalization_checks(),
        'lattice': lattice.run_checks(),
        'period_two_identity': series.run_checks(),
    }
    result['checks'] = base.COUNT
    print('Raw partitions:', result['weighted_and_raw']['partitions'])
    print('Normalized partitions:', result['normalization_partitions'])
    print('Actual-chain lattice instances:', result['lattice']['group_instances'])
    print('All witness chains were also checked by direct shortcut iteration.')
    if args.outdir is not None:
        args.outdir.mkdir(parents=True, exist_ok=True)
        (args.outdir / 'diagnostics.json').write_text(json.dumps(result, indent=2) + '\n')
    return base.CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
