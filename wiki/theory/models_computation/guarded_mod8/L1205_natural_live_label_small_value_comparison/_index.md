---
name: theory/models_computation/guarded_mod8/L1205_natural_live_label_small_value_comparison
desc: "Natural automata become small on a matched live-label family."
tags: []
sources: []
id: L1205
statement: |
  Let V be a finite nonnegative integer weighted automaton on binary numerals,
  zero on multiples of 3 and weak on all sufficiently large T-steps from
  n prime to 3 and not congruent to 7 modulo 8. For a selected B rule use the base U/W pair;
  for a selected live D copy use its X/Y pair from L1204. Then there are
  arbitrarily long positive finite canonical segments, with parity blocks
  from that pair, with starting integer prime to 3, both endpoints matched modulo a fixed sufficiently large
  power of 2, and every point outside E4, such that V at the start is less
  than the number of uses of the selected rule. The matched power and fixed
  prefix may depend on V and the selected rule; all points can exceed any
  prescribed cutoff. [map: shortcut T; arithmetic: ordinary sum-product]
status: proved
tier: 0
depends_on: ["L1201", "L1202", "L1204"]
created: 2026-10-24T11:22:40Z
updated: 2026-12-09T09:10:34Z
---

# theory/models_computation/guarded_mod8/L1205_natural_live_label_small_value_comparison

[[theory/models_computation/guarded_mod8/_index|..]]

[[theory/models_computation/guarded_mod8/L1205_natural_live_label_small_value_comparison/_proof|_proof]]: Nonnegative detour coefficients, conditional marker tails and a minimum-configuration comparison.

[[theory/models_computation/guarded_mod8/L1205_natural_live_label_small_value_comparison/diagnostics|diagnostics]]: Counterexamples to shortcut comparisons and finite stress tests of the exact detour partition.

***

[[theory/models_computation/guarded_mod8/L1202_guarded_natural_automaton_growth/_index|Guarded growth classification]]
gives 0/1 internal products after the required masks.
[[theory/models_computation/guarded_mod8/L1204_live_label_mask_and_block_pairs/_index|The live-label construction]]
supplies each target pair and the remaining-rule invariant.
The [proof](_proof.md) combines a nonnegative detour decomposition with the
conditional arithmetic smoothing in
[[theory/models_computation/guarded_mod8/L1201_sparse_arctic_rule_removal_obstruction/_proof|L1201]].
It finds a reachable configuration of exact constant value on arbitrarily
long segments of each required family.

## Standing

Author-recorded, tier 0. The complete written argument is the warrant;
no independent review or formal verification is asserted. Killed and
transient contributions are counted as detours rather than discarded.
The proof includes the long-tail estimate, finite configuration steering,
and all 50 target-pair transfers. The source mechanism is identified in
[[../library/nashida_2026_arctic_interpretation_barriers/guarded_mod8_reading|the reading record]];
the unrefereed source's reported formal checks are not premises.

The output segment starts prime to 3, so a masked value there is the
original interpretation value. Otherwise zeroing multiples of 3 could
make a comparison vacuous. The weak-step hypothesis applies only to
sources prime to 3, because zeroing multiples of 3 does not preserve
descent along odd steps from multiples to nonmultiples.

## How to verify

Read the [proof](_proof.md), particularly its exact path partition,
conditional packet restart, zero-coefficient implication and event
intersection. The [diagnostics](diagnostics.md) give explicit failures
of two tempting shortcuts and finite tests of the repaired partition.
From the repository root run
`uv run --no-sync python wiki/research/models_computation/guarded_mod8_termination/evidence/main.py`.
The executable checks do not verify the quantified asymptotic theorem.

## Consequence and remaining gap

The [[theory/models_computation/guarded_mod8/L1207_natural_live_rule_removal_obstruction/_index|natural rule-removal obstruction]]
uses this comparison with the E4 invariant.
Conjecture 4.13 remains open; certificate nonexistence is not a proof of
termination. The relation of this comparison's strict strength to that
conjecture has not been independently confirmed.

## Roadmap

The stated natural-automaton small-value comparison is closed at author standing (tier 0; no independent review or Lean formalization). Resolving Conjecture 4.13 and termination of the guarded labelled system beyond natural scalar rule removal ([[theory/models_computation/guarded_mod8/L1207_natural_live_rule_removal_obstruction/_index|L1207]]) remains open.
