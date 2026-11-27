---
name: theory/models_computation/weak_proper_interpretations/L5985_three_counter_support_reduction
desc: "Autonomous auxiliaries and fixed three-level chains reduce the specified three-counter single-min class to 385 support profiles."
tags: []
sources: []
id: L5985
statement: |
  Consider three constant-free floored counters with nonempty supports,
  finite real weights, and a fixed nonnegative initial state. The zero
  readout is a max containing self, the one readout is a min with at least
  two arguments, and the four auxiliary rows are max rows. After removing
  supports of readout-relevant minimum Boolean rank at most three, exactly
  649 of the 38416 labelled support profiles remain. Every profile with
  autonomous auxiliaries and every remaining rank-four chain profile has
  a fixed finite-state uniform fair-word readout rate, so cannot yield a
  weak shortcut Collatz value W(n)=floor(log_2 n)+p_0(n). Their union with
  the low-rank exclusions leaves exactly 385 profiles: 73 complementary
  diamonds, 108 noncomplementary diamonds, and 204 rank-five images.
  No exclusion or construction is asserted for these 385 profiles.
status: proved
tier: 0
depends_on: ["L5983", "L5984", "L5348"]
created: 2026-10-27T11:50:49Z
updated: 2026-11-17T00:21:39Z
---

# theory/models_computation/weak_proper_interpretations/L5985_three_counter_support_reduction

[[theory/models_computation/weak_proper_interpretations/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L5985_three_counter_support_reduction/_proof|_proof]]: A complete support census combines low-rank, autonomous, and fixed-chain rate arguments.

[[theory/models_computation/weak_proper_interpretations/L5985_three_counter_support_reduction/autonomous_auxiliaries|autonomous_auxiliaries]]: Two autonomous max counters and an exact clipped scalar recurrence have finite-state rates.

[[theory/models_computation/weak_proper_interpretations/L5985_three_counter_support_reduction/evidence/_index|evidence/]]: Exact finite interfaces and retained mathematical inputs; asymptotic proofs remain author-recorded.

[[theory/models_computation/weak_proper_interpretations/L5985_three_counter_support_reduction/feedback|feedback]]: Anchored feedback, a three-cycle, and a forced two-counter block yield rate obstructions.

[[theory/models_computation/weak_proper_interpretations/L5985_three_counter_support_reduction/fixed_chains|fixed_chains]]: Forward cascades, lower-pair collapse, and a moving ceiling cover the two lowest-readout chain families.

[[theory/models_computation/weak_proper_interpretations/L5985_three_counter_support_reduction/ordered_lanes|ordered_lanes]]: Ordered intrinsic lane drifts give rates on a finite chain-phase automaton.

***

## Scope and argument

The [proof](_proof.md) specifies the support enumeration and the disjoint
coverage of its rate arguments. Weights and initialization have no
magnitude bound. Supports are labelled; auxiliary permutations are not
quotiented out. The support reduction is an obstruction to this format,
not a proof or refutation of Collatz boundedness.

**Dependency roles.** [[theory/models_computation/weak_proper_interpretations/L5983_finite_state_fair_word_transfer/_index|L5983]] transfers finite-state additive and
envelope rates on uniformly fair words. [[theory/models_computation/weak_proper_interpretations/L5984_low_boolean_rank_counter_obstruction/_index|L5984]] supplies the low-rank
exclusion, restricted two-group rates, and explicit floor comparisons.
[[theory/models_computation/weak_proper_interpretations/L5348_closed_endpoint_support/_index|L5348]] supplies the qualified author arithmetic consumer: closed
support among actual expanding integer endpoint pairs. The rate arguments
alone say nothing about integer orbits without that consumer.

## Standing and verification

Author-recorded, tier 0. No independent whole-statement examination is
retained. The finite evidence tests the stated interfaces and exact inputs;
it does not certify the universal asymptotic argument or Collatz boundedness.
The proof and every consumed author result retain that qualification.

Run `uv run --no-sync python wiki/theory/models_computation/weak_proper_interpretations/L5985_three_counter_support_reduction/evidence/main.py`
from the repository root. It recomputes the entire support census and all
reductions, checks weighted proof interfaces, and replays five failed
rational fits and their actual four-row comparison tuples. The retained
87-comparison necessary problem is unresolved; a solver timeout is not
infeasibility. Its optional producer is separate from the exact checker.

## Roadmap

[[theory/models_computation/weak_proper_interpretations/L8281_floored_lattice_length_obstruction/_index|The floored lattice obstruction]]
excludes the
[[research/models_computation/weak_proper_interpretations/counter_construction|universal four-set construction]]
on the residual profiles and in every dimension and support of the floored
min/max format, so those profiles need no further reduction. The
[[research/models_computation/weak_proper_interpretations/sparse_support_geometry|two-lane diamond test]]
identifies the weighted-selection input this support route would need.
Bounded control-map cycles remain allowed; finite growing control segments
prove no divergence.
