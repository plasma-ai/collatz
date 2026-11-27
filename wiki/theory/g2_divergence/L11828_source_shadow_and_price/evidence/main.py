"""Scoped exact checks; the accompanying proof supplies infinite scope.

Default and --quick have identical coverage. Requires tools and the retained
completed-coordinate evidence. Run from the repository root with
uv run --no-sync python -O and this path. No cached output is consumed.
"""
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
from tools import evidence_parser


def main():
    evidence_parser(__doc__ or '').parse_args()
    path = (Path(__file__).resolve().parents[4] /
            'research/g2_completed_coordinate_selection/evidence/main.py')
    spec = spec_from_file_location('completed_coordinate_evidence', path)
    if spec is None or spec.loader is None:
        raise RuntimeError('retained evidence unavailable')
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.run(parts=('source_restrictions', 'selection'))


if __name__ == '__main__':
    raise SystemExit(main())
