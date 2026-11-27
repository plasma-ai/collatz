"""Scoped exact evidence; the accompanying proof supplies the infinite scope.
Default and --quick have identical coverage. Uses tools and the retained
pointwise-return evidence; typically under ten seconds and 1 GiB.
Run from the repository root with uv run --no-sync python -O and this path.
"""
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
from tools import evidence_parser


def main():
    evidence_parser(__doc__ or "").parse_args()
    path = Path(__file__).resolve().parents[4] / "research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/paid_bank_selection/source_conditioned_joins/costed_selection/whole_source_selection/affine_returns/pointwise_returns/evidence/main.py"
    spec = spec_from_file_location("pointwise_return_evidence", path)
    if spec is None or spec.loader is None:
        raise RuntimeError("retained evidence unavailable")
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.run(parts=('reciprocal_products', 'finite_exception_census'))


if __name__ == "__main__":
    raise SystemExit(main())
