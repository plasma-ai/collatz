---
name: research/models_computation/relational_induction/paired_refill/evidence
desc: "Exact word, carry, guard, price, CRT, bounded-detour and ternary-lift certificates for the paired-refill results."
created: 2026-10-28T01:11:29Z
updated: 2026-10-28T01:11:29Z
---

# research/models_computation/relational_induction/paired_refill/evidence

[[research/models_computation/relational_induction/paired_refill/_index|..]]

[[research/models_computation/relational_induction/paired_refill/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/research/models_computation/relational_induction/paired_refill/evidence/main.py
```

The default run checks all declared obligations using exact Python
integers and rational arithmetic, with the repository `Checker` and
`evidence_parser`. It normally takes a few seconds on one CPU.
`--quick` runs the same coverage. Failed obligations give a nonzero
exit even under Python optimization. No saved output or search log is
an input, and no output files are required.

The only asset, `assets/words.json`, contains author-constructed literal
word witnesses, indexing parameters, and the compact ternary lift. The
checker reconstructs native residues and affine maps from the words;
recorded success summaries are not certificates. Its obligations are:

- `pair_merger` and `first_blocks`: the guarded merger and all seven
  full transitions of [[theory/models_computation/relational_induction/L8242_paired_refill_run_merger/_index|L8242's unbounded run]].
  Exact base inequalities and fifteen literal CRT calibrations accompany
  the proof's induction in r and block count.
- `bank` and `suppliers`: all transitions and original-head five-block
  continuations of [[theory/models_computation/relational_induction/L8243_seven_head_refill_bank/_index|L8243's complete phase supply]].
  Checks compare coefficients, carries, full guards and both r-parity
  base prices. Twenty actual source/head replays calibrate the uniform proof.
- `separation_words`: seven native 168-letter positive base words for
  [[theory/models_computation/relational_induction/L8244_unbounded_bank_separation/_index|L8244's unbounded separation family]].
  Their formulas and full base inequalities extend algebraically to all
  s>=84. Four CRT sources at s=84,85,134,284 are literal calibrations.
- Every cancellation valuation for even detour lengths 2 through 4096
  is regenerated. This complete finite check supports
  [[theory/models_computation/relational_induction/L8245_bounded_inverse_detour_exclusion/_index|L8245's single-block exclusion]],
  whose proof supplies the unbounded remaining parameters.
- `detour`: the source residue, 273 ternary lift digits and finite
  exponents of [[theory/models_computation/relational_induction/L8246_deep_guard_inverse_clause/_index|L8246's deep guarded repair]].
  The checker verifies every lift up to 3^274. The larger final modulus
  and native word are proved symbolically, not expanded or literally replayed.
- The exact J return words, two rank examples and three disjoint-cycle
  controls calibrate [[theory/models_computation/relational_induction/L8247_exit_weighted_rank_obstruction/_index|L8247's rank obstruction]].
  Its universal exclusion of real weights is the proof's CRT argument.
- `early_merger`: the full affine identity and both native guards of
  [[theory/models_computation/relational_induction/L8248_early_ternary_merger/_index|L8248's early clause]].
- `formal_pumps`: the two finite seeds for
  [[theory/models_computation/relational_induction/L8249_phase_offset_mergers/_index|L8249's phase-offset families]].
  `second_blocks` also checks the twelve-state companion continuation
  described there. No conjecture about another rational signed orbit is used.

The proofs explain how these finite obligations establish their displayed
infinite families. They do not establish complete exit coverage, a global
decreasing trace, convergence of all positive integers, or independent
verification standing. The
[[research/models_computation/relational_induction/paired_refill/_index|research sketch]]
retains those gaps.
