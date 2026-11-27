"""Finite controls for the coupled resolvent construction and its repairs.

From the repository root run:
uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/coupled_operator/evidence/main.py

Exact Fraction and Gaussian-rational arithmetic checks the finite pair
identity, polynomial error identity, dyadic phases and projectors, and
spatial circle inequalities. Deterministic mpmath quadrature at 40 or
45 digits tests radial and contour examples; it is not interval-certified
evidence for an infinite estimate. The analytic proofs establish those
estimates. Inputs are explicit in util/, with L4401's retained generator
used for its sparse-error construction. No private files or caches enter.
Expected runtime: several minutes. --quick runs the same finite domain.
No quinary divergence, independent review, or proof of L528 is asserted.
"""

from tools import Checker, evidence_parser
from util import analytic_controls, operator_controls


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    try:
        first = analytic_controls.run_checks()
        checker.check("finite pair identity on the declared Gaussian-rational grid",
                      first["finite_pair"]["checks"] == 306)
        checker.check("nonzero terminal contribution is exercised",
                      first["finite_pair"]["nonzero_terminal_checks"] == 251)
        checker.check("split-source prefix distinguishes the two sources",
                      first["model"]["dyadic_seed_mod_8"] == 7
                      and first["model"]["radial_seed"] == 3)
        checker.check("contour and endpoint numerical first tests",
                      len(first["contour"]) == 18
                      and len(first["zero_mass_polynomials"]) == 5)
        print("Exact pair and source controls passed; contour values are numerical tests.",
              flush=True)
        second = operator_controls.run_checks()
        checker.check("integer-support circle and radial controls",
                      second["dilation"]["exact_checks"] == 45
                      and second["dilation"]["radial_checks"] == 180)
        blend = second["fixed_source_blend"]
        checker.check("exact scalar-blend identity and finite projector restrictions",
                      blend["states"] == 1204 and blend["resets"] == 402
                      and blend["baseline_cycle_entry"] == 39
                      and blend["finite_projector_anchors"] == 10)
        checker.check("corrected transfer for multipliers three and five",
                      second["transfer_space"]["normalized_transfer_identity_checks"] == 186)
        checker.check("exact coupled-grid phases and finite projector bounds",
                      second["coupled_grid"]["exact_phase_checks"] == 70
                      and second["coupled_grid"]["exact_projector_checks"] == 8)
        clusters = second["filter_clusters"]
        checker.check("specified filter-cluster grammar",
                      clusters["stages"] == 256 and clusters["time_length"] == 280832
                      and clusters["clusters"] == 1535
                      and clusters["maximum_cluster_width"] == 3
                      and clusters["pattern_count"] == 4
                      and clusters["half_step_clusters"] == 255)
        checker.check("radial growth and endpoint first-test domains",
                      len(second["radial_atoms"]) == 10
                      and len(second["endpoint_polynomials"]) == 5
                      and len(second["damping_costs"]) == 4)
        checker.check("proper-distance and bare-commutator test domains",
                      len(second["coupled_grid"]["proper_distance_examples"]) == 4
                      and len(second["transfer_space"]["bare_commutator_failures"]) == 4)
    except (RuntimeError, ValueError, ZeroDivisionError, KeyError) as error:
        checker.check(str(error), False)
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
