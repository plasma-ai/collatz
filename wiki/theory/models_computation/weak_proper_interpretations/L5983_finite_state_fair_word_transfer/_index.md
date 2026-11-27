---
name: theory/models_computation/weak_proper_interpretations/L5983_finite_state_fair_word_transfer
desc: "Uniformly fair words admit finite-state conditioning and graph-directed envelope transfer when expected width is sublinear."
tags: []
sources: []
id: L5983
statement: |
  Let a family of binary words of length N be uniformly fair on every
  macroscopic interval at every fixed block length. For any fixed finite
  deterministic automaton, transient states occupy an initial o(N) interval.
  In any bottom component C, the joint frequency of state q and the next
  J bits v tends uniformly to pi_C(q)*2^(-J), where pi_C is the stationary
  law of the fair-bit transition matrix. If graph-directed lower and upper
  scalar envelopes on C are respectively superadditive and subadditive,
  have absolute value at most B times length, are ordered, and have
  stationary expected width o(N), both have a common deterministic rate
  lambda_C on these words, uniformly on substrings with error o(N).
status: proved
tier: 0
depends_on: []
created: 2026-10-27T11:50:49Z
updated: 2026-10-27T12:00:59Z
---

# theory/models_computation/weak_proper_interpretations/L5983_finite_state_fair_word_transfer

[[theory/models_computation/weak_proper_interpretations/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L5983_finite_state_fair_word_transfer/_proof|_proof]]: Entropy proves finite-state conditioning; stationary envelope widths give deterministic rates.

[[theory/models_computation/weak_proper_interpretations/L5983_finite_state_fair_word_transfer/dependency_sandwich|dependency_sandwich]]: Exact dependency-set inequalities have no per-block defect, but do not imply equal floored and unfloored rates.

[[theory/models_computation/weak_proper_interpretations/L5983_finite_state_fair_word_transfer/evidence/_index|evidence/]]: Exact finite interfaces and retained mathematical inputs; asymptotic proofs remain author-recorded.

***

## Meaning and scope

The [proof](_proof.md) includes periodic components and explains why the
state cannot silently be treated as independent of its input. All fixed
block lengths are required; one-bit balance alone is insufficient.

The [dependency sandwich](dependency_sandwich.md) gives exact local and
iterated bounds for sparse counter maps. Its dependent states do not by
themselves supply the common-width hypothesis of this claim. The scalar
unfloored map x->x-1 with a zero floor has rates -1 and 0, so matching
unfloored and floored rates cannot be inferred from zero internal spread.

## Standing and verification

Author-recorded, tier 0. No independent whole-statement examination is
retained. The finite evidence tests the stated interfaces and exact inputs;
it does not certify the universal asymptotic argument or Collatz boundedness.
The proof and every consumed author result retain that qualification.

Run `uv run --no-sync python wiki/theory/models_computation/weak_proper_interpretations/L5983_finite_state_fair_word_transfer/evidence/main.py`
from the repository root. The evidence checks finite labelled paths,
block marginals, and the dependency inequalities with exact arithmetic.

## Roadmap

The lemma supplies conditioning, not general sparse-counter rate existence.
[[theory/models_computation/weak_proper_interpretations/L5984_low_boolean_rank_counter_obstruction/_index|L5984]] constructs the needed narrow envelopes at Boolean rank at most
three; [[theory/models_computation/weak_proper_interpretations/L5985_three_counter_support_reduction/_index|L5985]] treats further specific supports.
