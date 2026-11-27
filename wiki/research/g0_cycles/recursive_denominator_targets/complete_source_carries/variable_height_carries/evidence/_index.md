---
name: research/g0_cycles/recursive_denominator_targets/complete_source_carries/variable_height_carries/evidence
desc: "Exact finite replay of variable-height targets, original rank charges, binary pair obstruction, and native controls."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T05:57:06Z
---

# research/g0_cycles/recursive_denominator_targets/complete_source_carries/variable_height_carries/evidence

[[research/g0_cycles/recursive_denominator_targets/complete_source_carries/variable_height_carries/_index|..]]

[[research/g0_cycles/recursive_denominator_targets/complete_source_carries/variable_height_carries/evidence/main.py|main.py]]: ...

***

This is author evidence for
[[theory/g0_cycles/L9073_variable_height_divisor_transport/_index|full-divisor carry transport]],
[[theory/g0_cycles/L9074_complete_height_target_language/_index|the complete target language and its fixed-cut limitation]],
[[theory/g0_cycles/L9075_level_two_full_gcd_repairs/_index|the finite level-two repairs]],
[[theory/g0_cycles/L9076_unit_carry_repetition_rigidity/_index|the order lemma's controls]],
and [[theory/g0_cycles/L9077_strong_binary_pair_selector/_index|the strong binary pair counterexample]].
The uniform theorems require the displayed proofs; the code does not
prove ordinary-source selection or independently review those proofs.

From the repository root, run the full deterministic check:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/recursive_denominator_targets/complete_source_carries/variable_height_carries/evidence/main.py
```

The program uses Python integers and `fractions.Fraction`, the standard
library and the repository's `tools.Checker` and `evidence_parser`.
Every failed obligation exits nonzero even with optimization enabled.
There is no quick mode; expected runtime is a few minutes and memory
is below4GiB. It writes only derived products under ignored `output/`.
Neither output nor cached success is a premise of another run.

## Exact inputs and coverage

- `assets/carry_inputs.json` retains the two fixed full carry arrays,
  nine explicit rational calibration words and expected finite counts,
  the fixed-cut counterexample, complete nonbinary cell and control inputs.
  These words are exact witnesses selected by finite searches; their
  mathematical role is their literal content, not their discovery history.
- `assets/binary_pair_word.json` retains the exact306-step binary word,
  pair-minimum and four-value fractions. All values are reconstructed
  from the word on each run. No random generator is needed.
- `assets/four_density.json` retains the exact finite comparison target
  for the sorted-phase sufficient density test. The program checks all
  interval sizes and starts afresh.

The entry point scans all75842 smaller odd initial target labels at
each level one through six on the first source. A separate enumeration
matches the complete legal level-two height halves modulo the original
full $G$, for all nine specified words. It replays every admitted
target through the deterministic carry, checks all cyclic rows, exact
gcd factors, original rank charges and27 repeated presentations.

The complete nonbinary check enumerates all3003 positive compositions
of15 into9 parts. It recovers all504 admitted presentations in56
rotation classes at level six and retains their known lack of lower
rank. The fixed-cut counterexample is checked at every target rotation.

The pair check visits all46665 phase pairs, their maximal past/future
contexts and the full two- and three-adic valuations of their rational
differences. It also checks all pair sums, every sorted interval's
density charge, the literal91-row affine pullback, the adaptive12-window
identity and its ordinary zero controls. A full level-one pulse
enumeration verifies that freeing the initial bit on the fixed failure
only adds rotations and constants. Ten native signed or multiplier-five
cycles and the positive unit boundary are replayed with actual forcing.

These are complete finite domains for these exact words. They are not
a complete cycle census, do not cover denominator classes uniformly,
and do not turn rational native labels into ordinary unit-three inputs.
