---
name: research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/evidence
desc: "Portable exact constructors, complete finite native obstructions, counterexamples, and separate literal and source-bound replays."
created: 2026-10-28T21:01:12Z
updated: 2026-10-28T21:01:12Z
---

# research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/evidence

[[research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/_index|..]]

[[research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/evidence/main.py|main.py]]: ...

***

From the repository root run

    uv run --no-sync python -O wiki/research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/evidence/main.py

The repository Python environment supplies SymPy. All arithmetic is integer,
Fraction, or exact SymPy Rational arithmetic; every failed mathematical check
raises or records a failure under optimization. The entry point uses the
shared Checker and evidence_parser. Runtime is several minutes on a typical
workstation. There is no reduced quick mode.

Every source word, target word used for a counterexample, and finite search
bound is an exact literal in the modules under util/. No external data or
private path is required. The complete hard-instance census and all source-only
constructors are rerun, so no discovery log needs to be trusted or preserved.
Each invocation uses a fresh temporary directory under ignored output/,
regenerates all intermediate certificates there, replays them and discards
them at completion. The optional --outdir chooses explicit working storage.
Cached success and outputs from earlier invocations are never read.

| Module | Checked domain and role |
| --- | --- |
| rounding_graphs | Exact bands; nearest/floor/ceiling odd reclosure; six closed graph neighborhoods on retained, signed and complete native cell controls. A capped exploration reports its cap; it does not certify exclusion beyond it. |
| certificate_scope | The q5/q25 and fixed-count counterexamples; complete scalar termwise comparison over primitive classes3<=K<=9,3^K<2^A<4^K. |
| height_join | Full-D half-profile joins, radii1 and2, every band of the retained input and stated native cells; every accepted target is decoded exactly. |
| radius_census | All3506 primitive sources in the stated small slices; conditional same-count native coverage, including repeated shorter targets. |
| native_obstruction | Every odd integer below the two native maxima through187 and347; all smaller same-count classes, radius-one failure and radius-two repair. |
| replay_heights | Every reported branch target's actual numerator iteration, valuations, seam, conductor and original rank; negative controls and the scale-tolerance counterexample. |
| rotation_exchange | Every coordinate swap for distinct source-rotation pairs and relative shifts-2 through2, both positivity constraints and full-D admission. |
| rotation_envelope | Complete arbitrary-shift minimum membership and individual source-value domination for the generated targets and all17 hard-target rotations. |
| minimum_support | Minimal supports within the computed shifted-column covers; it is not an all-selector classification. |
| minimum_constructor | All nonempty subsets of balanced rotations on each retained/control input; full-D test before decoding, then literal rank and telescoped original-source coefficients. |
| positive_majorants | Rational primal/dual certificates at every phase of the three specified target inputs, with equality of exact objectives. |
| signed_majorants | Nonsingularity on those finite inputs, dyadic precisions0..32, correction by the all-one column, source forcing inequalities and clock rows. |
| certified_join | Source-only modular construction followed by signed rank bounds before target decoding; ten explicit input/radius tests. |
| replay_certificates | All55 minimum/combined target records and42 cover records; complete hard-instance census, all17 minimum and positive-cover obstructions, offset59 fold and negative controls. |

The main entry point additionally checks the quoted scope counts, the exact
four-original-phase root relation and all five target rows, the packet
sorting counterexample, the ordinary multiplier-five repair, and the
reported strict signed bounds. The primal/dual replay uses the exact
inequalities themselves, not the optimizer's status. The all-rotation
positive-cover obstruction has a direct one-coordinate dual certificate.

This evidence supports the finite clauses and examples of L10594-L10598
and the neighboring research scopes. The general minimum and signed-bound
statements have separate written proofs. It does not prove a universal
radius, nonsingularity, ordinary unit-source coverage or L526; it is
author evidence, not independent whole-statement verification.
