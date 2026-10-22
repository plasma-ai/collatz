"""L884 exact source-window and cell-construction controls.

From the repository root: uv run --no-sync python <this path>.
Executes the maintained in-tree research functions, not cached output.
Full mode uses 79 small unimodular transport pairs, 34 cell pairs, the
published-bound specialization controls and the large integer certificate.
Quick mode reduces the grids and omits only the large certificate.
The imported BL96 theorem and uniform growth rest on the written proof.
No files are written; stdlib exact arithmetic and tools.Checker only.
"""

from __future__ import annotations

import json
from pathlib import Path
import runpy
import sys
from time import perf_counter

from tools import Checker, evidence_parser


def main() -> int:
    args = evidence_parser(__doc__).parse_args()
    checks, started = Checker(), perf_counter()
    directory = (
        Path(__file__).resolve().parents[4]
        / 'research/g2_divergence/coset_minimum_reduction_l568/leads'
        / 'number_wall_certificates/state_reopen/evidence/source_windows'
    )
    try:
        sys.path.insert(0, str(directory))
        code = runpy.run_path(str(directory / 'main.py'))
        data = json.loads((directory / 'assets/cases.json').read_text())
        code['cell_first_collision']()
        checks.check('prescribed original collision before larger tests', True)
        code['first_transport'](data)
        checks.check('first signed physical anchors, boundaries and covers', True)
        pair_count, address_count = code['transport_grid'](8 if args.quick else 12)
        checks.check('quotient, exact Wronskians and physical phase transport', True)
        cell_pairs, cell_addresses = code['cell_transport_grid'](
            5 if args.quick else 8, data
        )
        checks.check('fixed-cell signed shifts and bilateral cover construction', True)
        valuation_counts = code['valuation_controls']()
        checks.check('independent/dependent valuation cases and exact zeros', True)
        growth_count = code['growth_controls']()
        checks.check('finite exact controls of the growth estimates', True)
        if not args.quick:
            code['large_certificate'](data)
            checks.check('large integer source-window certificate', True)
        print(
            {
                'transport_pairs': pair_count,
                'addresses': address_count,
                'cell_pairs': cell_pairs,
                'cell_addresses': cell_addresses,
                'valuation_counts': valuation_counts,
                'growth_cases': growth_count,
            }
        )
    except (ArithmeticError, ValueError, KeyError, TypeError, OSError) as error:
        checks.check('L884 evidence complete', False, str(error))
    print(f'Elapsed seconds: {perf_counter() - started:.3f}')
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
