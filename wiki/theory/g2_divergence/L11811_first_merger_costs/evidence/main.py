"""Check the exact finite evidence supporting L11811.
Run from the repository root with uv run --no-sync python and this path.
Default and --quick have identical coverage, normally below one minute and
1 GiB. Requires tools.Checker and the retained costed_selection evidence.
The corresponding prose proof defines the infinite or complete scope.
"""
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
from tools import evidence_parser


def main():
    evidence_parser(__doc__ or "").parse_args()
    root = Path(__file__).resolve().parents[4]
    path = root / "research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/paid_bank_selection/source_conditioned_joins/costed_selection/evidence/main.py"
    spec = spec_from_file_location("retained_source_costs", path)
    if spec is None or spec.loader is None:
        raise RuntimeError("retained evidence unavailable")
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.run(("mergers",))


if __name__ == "__main__":
    raise SystemExit(main())
