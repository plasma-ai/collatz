"""Replay normalized full-norm positive-real graph corrections.

From the repository root: uv run --no-sync python
wiki/theory/g1_tower/L3714_positive_real_graph_corrections/evidence/main.py

Uses exact Python integers and fractions, no circle samples. The full domain
is assets/finite_cases.json; --quick retains degrees at most 32. Both modes
check normalization, all product rows, the weighted positive certificate,
the N=2 identity and the polynomial interior-zero witness. Allow a few
minutes, one thread and 4 GiB for the full replay. Nothing is written.
Finite witnesses do not establish the open cofinal H1 energy estimate.
"""

import json
from pathlib import Path
import sys

from tools import evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))

from complete_pair import checker, elementary_checks, require, trial


def main():
    args = evidence_parser(__doc__).parse_args()
    cases = json.loads((HERE / 'assets' / 'finite_cases.json').read_text())
    if args.quick:
        cases = [case for case in cases if case['degree'] <= 32]
    require(bool(cases), 'nonempty declared finite domain')
    print('Reduced coverage.' if args.quick else 'Full retained coverage.')
    elementary_checks()
    for case in cases:
        result = trial(case)
        require(result == case['expected'], 'exact retained witness: ' + case['name'])
        print(case['name'], 'complete coefficients and energy checked', flush=True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
