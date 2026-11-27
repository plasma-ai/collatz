"""Exact finite evidence for L11818; the proof supplies the infinite scope.
Also checks four finite identity-edge fixtures and pure output bursts r=1..200.
Default and --quick have identical coverage, typically within one minute
and 1 GiB. Requires tools, identity_edges.py, assets/identity_edges.json,
and the retained affine_returns evidence.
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
    result = module.run(parts=('half_one_recoding', 'half_five_recoding', 'complete_return_dictionary', 'native_controls'))
    edge_path = Path(__file__).resolve().with_name("identity_edges.py")
    edge_spec = spec_from_file_location("retained_identity_edges", edge_path)
    if edge_spec is None or edge_spec.loader is None:
        raise RuntimeError("identity-edge evidence unavailable")
    edges = module_from_spec(edge_spec)
    edge_spec.loader.exec_module(edges)
    edge_result = edges.run()
    return result or edge_result


if __name__ == "__main__":
    raise SystemExit(main())
