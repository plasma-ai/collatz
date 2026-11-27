---
name: research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence
desc: "Exact finite source identities, guarded packet witnesses and inverse-cut regressions."
tags: []
sources: []
created: 2026-10-26T17:30:00Z
updated: 2026-10-30T02:24:45Z
---

# research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/_index|..]]

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/arithmetic_repairs/_index|arithmetic_repairs/]]: Exact native words, composable input offsets, restricted cost and prefix obstructions, rational entry and control cycles.

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/carry_lifting/_index|carry_lifting/]]: Exact ordinary admission, original-price tests, coordinated transfers, prescribed-depth counts and complete control cycles, with bounded search scope explicit.

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/coupled_suffix_selection/_index|coupled_suffix_selection/]]: Recomputes the repaired joint-lift panels and the ordinary first-merger comparison.

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/exit_selection/_index|exit_selection/]]: Exact finite decoder checks, positive size-potential counterexamples, actual carry failures, scoped prefix and donor tests, and control cycles.

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/fractional/_index|fractional/]]: Exact fractional-head, inverse-selector and packet-recursion evidence with retained input recipes.

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/guarded_words/_index|guarded_words/]]: Exact finite checks for complete rank branches, ghost bounds, affine-word decoders and endpoint-cone obstructions.

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/interacting_words/_index|interacting_words/]]: Replays the constant-fiber decoder, native quarter phase obstruction, two expanding paired returns, and finite recharge certificates with full source guards.

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/inverse_minima/_index|inverse_minima/]]: Exact inverse recurrences, adaptive pruning, literal transport, complete fiber parents, native controls and finite-horizon witnesses.

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/inverse_words/_index|inverse_words/]]: Exact finite word, affine-family and scoped-obstruction evidence for L5264-L5267.

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/late_boundary/_index|late_boundary/]]: Complete exceptional templates, bounded endpoint decisions and literal paying controls for the two late-boundary claims.

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/late_donors/_index|late_donors/]]: Exact native long-donor words, ordinary source lifts, canonical clock bounds and complete finite donor-price panels.

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/main.py|main.py]]: ...

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/native_exit/_index|native_exit/]]: Rebuilt exact native words, original-price certificates, finite exit obstructions and binary-code first tests.

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/native_templates/_index|native_templates/]]: Exact source-relative native guards, unbounded-template cutoff certificates, moving-cut prices and control fixtures.

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/numerical_completion/_index|numerical_completion/]]: Shared exact arithmetic for L12436-L12440 and reproducible finite tests of the remaining coupled-wait construction.

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/paired_arithmetic/_index|paired_arithmetic/]]: Deterministic exact checks for the finite-height bound and its scoped arithmetic-to-word limitations.

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/paired_payments/_index|paired_payments/]]: Exact native payment fixtures, finite complete inverse searches and original-rank controls.

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/priced_words/_index|priced_words/]]: Exact counted-grammar checks, original-price identities, native edit witnesses, finite charge certificates and control shadows.

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/primitive/_index|primitive/]]: Exact cut and clock obstructions, complete canonical-source census, and guarded paired-packet and primitive fractional word certificates.

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/source_conditioned_completion/_index|source_conditioned_completion/]]: Exact ordinary charge, numerical merger, nonzero-root and lifted-delay fixtures, with complete control cycles.

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/source_selected/_index|source_selected/]]: Exact anchor frontiers, growing native payments, ordinary-anchor lower bounds and CRT coverage tests.

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/terminal_arithmetic/_index|terminal_arithmetic/]]: Recompute native terminal witnesses, the full three-odd finite reduction and fixed-original calibrations with their precise scopes.

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/terminal_transport/_index|terminal_transport/]]: Exact native-word, original-price, terminal and finite-corridor checks with retained input guards and explicit finite limits.

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/word_surgery/_index|word_surgery/]]: Complete finite source searches, symbolic guarded quarter absorption, template progression certificates and literal control paths, with optimization-safe checks.

***

From the repository root, run:

    uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/main.py

This is a full deterministic check using Python integers and fractions,
the shared Checker, and the exact sparse-core implementation at
`wiki/research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/util/core.py`.
The entry-point docstring states every finite range. Expected runtime is
a few seconds, depending on the machine. All obligations remain active
under `python -O`; there is no quick mode and no output written into the tree.

The file `assets/adaptive_guards.json` retains both complete six-extra-bit
binary guard trees for packet lengths 3 and 4, including every unresolved
word, modulus and residue. The checker regenerates the trees, verifies
each word against its residue, and checks the exact partition weight.
Forward-rank exits in this tree apply for sufficiently large ternary
exponent. They are not an all-exponent certificate, and binary partition
weight is not the fixed source mass. The other inputs are exact embedded
parameters and formulas, including the two lifted packet exponents.

The finite grids corroborate the displayed proofs in
[[theory/models_computation/source_elimination/L5250_finite_source_stages/_index|L5250]],
[[theory/models_computation/source_elimination/L5251_ternary_power_incoming_barriers/_index|L5251]],
[[theory/models_computation/source_elimination/L5252_expanding_packet_families/_index|L5252]] and
[[theory/models_computation/source_elimination/L5253_packet_exit_inverse_reserve/_index|L5253]].
Their universal conclusions are established by those mathematical
arguments, not by extrapolating these runs. The
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/experiments|experiment account]]
states the bounded search failures, surviving alternatives and controls.
No global termination or residual extinction check is claimed.
