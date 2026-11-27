---
name: research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/fractional
desc: Exact fractional-head, inverse-selector and packet-recursion evidence with retained input recipes.
tags: []
sources: []
created: '2026-10-26T20:00:00Z'
updated: 2026-10-26T20:14:32Z
---

# research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/fractional

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/_index|..]]

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/fractional/main.py|main.py]]: ...

***

This entry point checks the exact finite arithmetic supporting
[[theory/models_computation/source_elimination/L5254_bounded_fractional_excess/_index|L5254 at author standing]], [[theory/models_computation/source_elimination/L5255_two_fractional_head_families/_index|L5255 at author standing]], [[theory/models_computation/source_elimination/L5256_fractional_head_complement/_index|L5256 at author standing]], [[theory/models_computation/source_elimination/L5257_fixed_source_incoming_exclusions/_index|L5257 at author standing]], [[theory/models_computation/source_elimination/L5258_shifted_exit_inverse_reserve/_index|L5258 at author standing]], [[theory/models_computation/source_elimination/L5259_packet_recursion_no_scalar_descent/_index|L5259 at author standing]], [[theory/models_computation/source_elimination/L5260_shifted_reserve_crossing_heads/_index|L5260 at author standing]].
It does not confer independent verification or prove the infinite selection gap.

From the repository root, run:

    uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/fractional/main.py

The same command with python -O checks that optimized execution preserves
the obligations. Only Python integer/rational arithmetic and the repository
tools harness are used. The full check takes about one minute; there is no
reduced mode, network dependency, private path, or large retained binary.

The exact inputs are in `assets/cases.json`: twelve finite-shadow thresholds,
two large ternary exponents, four complementary source integers, the
fixed-packet and fuel-switch witnesses, and the short large-head recipe.
The latter is reconstructed by modular arithmetic, including all excluded
next digits; its 127065-letter word is checked by proved closed runs rather
than expanded. The required programs are in `util/`.

| Module | Mathematical scope |
| --- | --- |
| calibration | Shadows 1 through 648, all E=1 through 12 thresholds, fractional coordinates, bounded word checks and native controls. |
| incoming and trunk_branch | Seven and five compatible family members, original-rank contraction, exact unequal-clock mergers and native control failures. |
| parents | Complete one/two-Q-parent tests at d=5643,50443; modular selectors compared with small exhaustive sets. |
| trunk_selector | Every one-Q branch at every compressed X_j of both fixed sources, with an analytic tail cutoff. |
| later_meetings | The two new heads at later actual Q meetings; first ordinary contractions at clocks 6 and 8. |
| complement | Four exact compatible originals, every stated expanding induced return and later Q guard. |
| shifted_reserve | Exact original debt, nine actual exit cases, inverse shadows through clock 18 and the uniform inequality's finite grid. |
| exit_recursion and recursive_fuel | All e branches, five unchanged original inputs, fixed-r expansion, exact fuel depletion and a switch from 11 to 60. |
| crossing | Exact 134275-bit original, 127069-bit parent, quotient cost 6, rank ratio below 2^(-5293), and native word failure. |
| fixed_meetings | Every target-fiber root and admissible padding through incoming Q depth two at ten specified meetings. |

The full check regenerates every intermediate JSON before it is read by a
dependent module, verifies the fixed domains and failed-selection conclusions,
and exits nonzero on a failed obligation even with optimization. Generated
JSON and transcripts live only in ignored `output/`; cached success is never
read as a warrant. The all-clock and arbitrary-parameter deductions are in
the claim proofs, not inferred from these finite samples. Inputs are positive
integers, and the native cycles retain their correct sign and multiplier.
