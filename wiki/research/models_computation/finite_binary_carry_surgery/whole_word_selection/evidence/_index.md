---
name: research/models_computation/finite_binary_carry_surgery/whole_word_selection/evidence
desc: "Executable whole-word, window, valuation and bounded-orbit certificates with the exact controls and counterexamples retained as inputs."
tags: []
sources: []
created: 2026-10-28T03:18:55Z
updated: 2026-10-28T03:18:55Z
---

# research/models_computation/finite_binary_carry_surgery/whole_word_selection/evidence

[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/_index|..]]

[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/evidence/main.py|main.py]]: ...

***

Run `main.py` from the repository root with `uv run --no-sync python`
and the complete repository-relative path. The default run performs all
18 named checks; `--details` prints the reconstructed witnesses and
finite search counts. There is no reduced-range mode or cached premise.

`util/word_checks.py` contains exact affine arithmetic, source fixtures,
actual half-word joins, the complete offset-13 graph, and the valuation
decoder. `util/continuation_checks.py` checks native trajectories, decoder
semantics, backward integrality and continuation failures. Every failed
requirement raises explicitly, including when Python optimization is on.

The finite scopes and their mathematical implications are stated on the
[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/_index|owning research page]]
and its child pages. These are author checks, not independent verification
and not a proof of the open universal selector. The analytic size theorem
has its own entry point under
[[theory/models_computation/L9583_positive_unit_word_size_bounds/_index|L9583]].
