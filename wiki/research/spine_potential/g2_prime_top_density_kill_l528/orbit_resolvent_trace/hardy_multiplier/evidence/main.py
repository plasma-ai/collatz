"""Exact finite controls and numerical fits for fixed-source Hardy multipliers.

From the repository root run:
uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/evidence/main.py

The declared integer/rational domains check complete basin pd witnesses,
filtered-Hankel identities, exact determinant factors, finite 110 products,
transfer/projector formulas, and the source-21 omitted-coordinate witness.
Numpy fits are numerical diagnostics with all product coefficients retained;
they certify neither an infinite bound nor interval enclosures. Mpmath's
interval arithmetic, with an analytic midpoint error, certifies the separate
logarithmic-transfer counterexample. Dependencies are the repository's tools,
numpy, mpmath and sympy. The spatial-projection and fixed-anchor controls are
exact rational and algebraic checks. Phase-identity residuals are separate
floating diagnostics, not a proof of that identity. No private files,
cached outputs or external inputs are read.
Exact rational controls also check the two-row Schur formula, infinite-tail
companion enclosures, path signs and two compressed non-orbit stages.
Symbolic three-row factor identities are separate from FFT phase and width
diagnostics. The infinite proofs are retained on the claim pages.
Exact source-mass controls check sparse reset counts, fourth moments,
complete secondary-depth witnesses, finite dyadic transfer identities,
least seed residues and formal rational-place bounds. Their finite domains
do not replace the all-stage arguments of L4412-L4414.
Expected runtime: a few seconds. --quick uses the same finite domain.
Optional --outdir writes recomputed witnesses and fits to explicit working
storage. No finite quinary history establishes divergence or infinite H2.
"""
from __future__ import annotations

import json
from collections import Counter
from pathlib import Path

from util import (
    analytic_controls,
    graph_controls,
    hardy_controls,
    kernel_controls,
    projection_controls,
    scope_controls,
    source_mass_controls,
)

from tools import Checker, evidence_parser


def cycle_energy_controls() -> int:
    """Check exact full products and the stated preperiods, including endpoints."""
    cases = ((3, 1, 4, 2), (21, 1, 5, 2), (27, 1, 69, 2), (5, -1, 0, 3))
    count = 0
    for seed, sign, expected_k, expected_p in cases:
        xs = kernel_controls.orbit(seed, 260, c=sign)
        seen = {}
        for t, x in enumerate(xs):
            if x in seen:
                k, p = seen[x], t-seen[x]
                break
            seen[x] = t
        else:
            raise RuntimeError("declared cycle was not found")
        kernel_controls.require(
            (k, p) == (expected_k, expected_p), "declared minimal preperiod or period"
        )
        for n in (1, 2, 3, 8, 16, 32, 64, 128):
            product = Counter()
            for t, x in enumerate(xs[:n]):
                product[(t, x)] += 1
                product[(t+p, x)] -= 1
            energy = 2 + sum(v*v for v in product.values())
            kernel_controls.require(energy <= 2+2*k+2*p, "full cycle-product bound")
            count += 1
    return count


def main() -> int:
    """Run the finite evidence domain and return its explicit check status."""
    parser = evidence_parser(__doc__)
    parser.add_argument("--outdir", type=Path, help="explicit disposable report directory")
    args = parser.parse_args()
    checker = Checker()
    try:
        first = kernel_controls.run_checks()
        checker.check("eleven exact complete-basin shallow-pd kernel witnesses",
                      len(first["pd_kernel_exact"]) == 11)
        checker.check("time-averaging loses the original parity observation",
                      first["averaged_kernel_exact"]["anchored_observation"] == -2
                      and first["averaged_kernel_exact"]["averaged_norm_sq"] == 0)
        checker.check("twenty exact two-sided filter and determinant identities",
                      first["polynomial_filter_identities"]["checked_matrices"] == 20)
        checker.check("twelve exact integer 110-product prefixes",
                      len(first["return_product_exact"]) == 12)
        checker.check("twenty-eight full-product direct-coordinate numerical fits",
                      sum(map(len, first["finite_multiplier_fits"].values())) == 28)
        second = hardy_controls.run_checks(first["finite_multiplier_fits"])
        counts = second["bezout_exact_and_numerical"]
        checker.check("385 exact bilinear entries and 35 polynomial determinants",
                      counts["bezout_entries"] == 385 and counts["determinants"] == 35)
        checker.check("105 numerical nuclear-norm comparisons",
                      counts["nuclear_bounds"] == 105)
        checker.check("all 28 direct fits obey the coefficient-l1 dual test",
                      second["l1_dual_fit_checks"] == 28)
        checker.check("24 exact shifted-transfer identities and 24 projector witnesses",
                      second["even_translation_transfer_exact"] == 24
                      and len(second["projector_commutation_counterexamples"]) == 24)
        witness = second["direct_coordinate_counterexample_exact"]
        checker.check("source 21 exact omitted-coordinate improvement",
                      witness["half_derivative"] == "-19/90"
                      and witness["energy_improvement"] == "361/72900")
        checker.check("seven finite translation-component extension controls",
                      len(second["complete_component_exhaustion_fits"]) == 7)
        checker.check("declared seven-source six-horizon overlap and moment domain",
                      len(second["translation_dual_and_entropy"]) == 7
                      and all(len(rows) == 6 for rows in
                              second["translation_dual_and_entropy"].values()))
        checker.check("interval-certified logarithmic transfer increase above one tenth",
                      second["entropy_transfer_counterexample"]["mesh"] == 256)
        checker.check("32 exact bounded-orbit full-product energy controls",
                      cycle_energy_controls() == 32)
        third = projection_controls.run_checks()
        counts = third["checks"]
        checker.check("195 exact parity-split backward-shift formulas",
                      counts["branch_formula"] == 195)
        checker.check("1365 exact full-projector commutators",
                      counts["projector_formula"] == 1365)
        checker.check("393 Laurent-projection and 18 exact source identities",
                      counts["Laurent_projection"] == 393
                      and counts["source_identity"] == 18)
        checker.check("source-4 nonzero outer leakage is invisible to every selected projector",
                      third["outer_source_4"]["all_selected_projectors_zero"])
        checker.check("five exact shifted-anchor controls and the source-4 correction",
                      len(third["shifted_schur_control"]) == 5
                      and third["actual_source_4_shifted_energy"] == "8/3")
        fourth = scope_controls.run_checks()
        checker.check("exact source mismatch, source-3 Schur improvement and place counterexample",
                      fourth["source_scope"]["forcing_mismatch"] == 2
                      and fourth["source_schur"]["trial_energy"] == "8/3"
                      and fourth["false_place_lower_bound"]["valuation"] == 0)
        checker.check("28 exact Gaussian determinants and 486 exact source-height comparisons",
                      len(fourth["prime_power_diagnostic"]) == 28
                      and fourth["source_height_grid_checks"] == 486)
        checker.check("144 numerical phase identities, signed dispersion and reset diagnostics",
                      fourth["phase_identity"]["checks"] == 144)
        checker.check("four exact cyclic lifting counterexamples with full products",
                      len(fourth["cyclic_lift_obstruction"]) == 4)
        fifth = analytic_controls.run_checks()
        depths = fifth["quinary_depth"]
        checker.check("literal and odd-run quinary depths are different observables",
                      depths["different_depth_count"] == 1485
                      and depths["literal_window"]["count"] == 879
                      and depths["run_window"]["count"] == 1383
                      and depths["first_literal_depth"] == 3
                      and depths["first_run_depth"] == 1)
        checker.check("four exact two-adic path values, including the signed value 19",
                      len(fifth["path_values"]) == 4
                      and fifth["path_values"]["a=3,c=-1,n=5"]["expected_integer"] == 19)
        checker.check("three rational infinite-tail companion counterexamples",
                      len(fifth["companion_offsets"]) == 3)
        checker.check("thirteen exact two-row Schur complements and positive defects",
                      len(fifth["two_row_schur"]) == 13)
        sixth = graph_controls.run_checks()
        checker.check("four symbolic three-row factor and branch-point identities",
                      sixth["exact_three_row_factor"]["symbolic_identities"] == 4)
        checker.check("three-row phase and six width comparisons are floating diagnostics",
                      sixth["phase_and_factor_diagnostic"]["positive_rhs_error"] < 1e-13
                      and len(sixth["width_diagnostics"]) == 6)
        tape = sixth["compressed_support_tape"]
        checker.check("two compressed shallow-support stages retain the wrong forcing",
                      len(tape["rows"]) == 2 and tape["first_next"] == 269
                      and tape["actual_collatz_successor"] == 302)
        seventh = source_mass_controls.run_checks()
        checker.check("fixed seed 20 and both sparse-defect counting conventions",
                      seventh["kick_quantifiers"]["fixed_seed"] == 20
                      and len(seventh["kick_quantifiers"]["cuts"]) == 5)
        smooth = seventh["continuity_and_dyadic_quadrature"]
        checker.check("four exact quadratic-tape moments and the explicit forcing mismatch",
                      len(smooth["exact_moments"]) == 4
                      and smooth["wrong_successor"] == 145
                      and smooth["actual_successor"] == 152)
        checker.check("four complete secondary-depth witnesses with power-of-two tails",
                      [r["secondary_depth_at_4"] for r in seventh["secondary_depth"]]
                      == [2, 3, 4, 5])
        checker.check("thirty exact dyadic transfer identities with both endpoints",
                      seventh["dyadic_transfer_identities"] == 30)
        residues = seventh["reconstruction_and_places"]
        checker.check("three formal residue and place tests with five actual-source reconstructions",
                      len(residues["formal"]) == 3
                      and len(residues["complete_actual_reconstruction_tests"]) == 5)
        if args.outdir is not None:
            args.outdir.mkdir(parents=True, exist_ok=True)
            (args.outdir / "controls.json").write_text(
                json.dumps({"kernel": first, "hardy": second,
                            "projection": third, "source_scope": fourth,
                            "analytic_scope": fifth, "graph_projection": sixth,
                            "source_mass": seventh},
                           indent=2, sort_keys=True)
                + "\n"
            )
    except (RuntimeError, ValueError, ArithmeticError, KeyError) as error:
        checker.check(str(error), False)
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
