"""Exact finite evidence for L11817; the proof supplies the infinite scope.
Default and --quick have identical coverage, typically within one minute
and 1 GiB. Requires tools and the retained affine_returns evidence.
Run from the repository root with uv run --no-sync python and this path.
"""
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
from tools import evidence_parser


def main():
    evidence_parser(__doc__ or "").parse_args()
    path = Path(__file__).resolve().parents[4] / "research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/paid_bank_selection/source_conditioned_joins/costed_selection/whole_source_selection/affine_returns/evidence/main.py"
    spec = spec_from_file_location("retained_affine_return_evidence", path)
    if spec is None or spec.loader is None:
        raise RuntimeError("retained evidence unavailable")
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.run(parts=('terminal_power_families', 'two_offset_counterexample', 'finite_old_depth_family', 'native_controls'))


if __name__ == "__main__":
    raise SystemExit(main())
