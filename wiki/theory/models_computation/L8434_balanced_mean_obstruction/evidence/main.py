"""Run the public exact checks for the owning overlapping-mean claim.

The evidence index states finite scope and limitations. Default and --quick
coincide; runtime under ten seconds. Checks remain active under python -O.
"""

from __future__ import annotations

import importlib.util
from pathlib import Path

from tools import evidence_parser


def main() -> int:
    """Run the public checker for this claim and propagate failure."""
    evidence_parser(__doc__).parse_args()
    root = Path(__file__).resolve().parents[5]
    entry = (
        root
        / 'wiki/research/models_computation/finite_binary_carry_surgery/negative_template_returns/source_selection/overlapping_means/evidence/main.py'
    )
    spec = importlib.util.spec_from_file_location('overlapping_mean_evidence', entry)
    if spec is None or spec.loader is None:
        raise RuntimeError('public overlapping-mean evidence is unavailable')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.main()


if __name__ == '__main__':
    raise SystemExit(main())
