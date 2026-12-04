---
name: theory/models_computation/weak_proper_interpretations/L5301_natural_weak_properness_obstruction
desc: "The guarded natural fixed-value family excludes unguarded weak proper natural automata."
tags: []
sources: []
id: L5301
statement: |
  Assume the guarded natural growth result of L1202 and the base U/W fixed-configuration argument in Sections 7--10 of L1205, with its L1201 arithmetic inputs. No finite ordinary sum-product automaton with nonnegative integer digit and boundary weights can have V(b(Tn)) <= V(b(n)) for every n >= 2 and min_{w in {f,t}^m} V(w) tending to positive infinity. Here b(n) is the binary expansion below its leading 1.
status: proved
tier: 0
depends_on: ["L1201", "L1202", "L1205"]
created: 2026-10-26T16:30:00Z
updated: 2026-12-04T02:20:51Z
---

# theory/models_computation/weak_proper_interpretations/L5301_natural_weak_properness_obstruction

[[theory/models_computation/weak_proper_interpretations/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L5301_natural_weak_properness_obstruction/_proof|_proof]]: The mod-three mask preserves all required unit-source weak inequalities and exposes a fixed-value family.

***

## Scope and dependency roles

The unguarded binary value is masked by the residue reader for 3 not dividing n.
[[theory/models_computation/guarded_mod8/L1202_guarded_natural_automaton_growth/_index|L1202 supplies growth classification for that masked value]].
[[theory/models_computation/guarded_mod8/L1205_natural_live_label_small_value_comparison/_index|L1205 supplies a constant-value unit configuration on arbitrarily long starts]],
using only its base U/W argument, whose positive integral family comes from
[[theory/models_computation/guarded_mod8/L1201_sparse_arctic_rule_removal_obstruction/_index|L1201's arithmetic construction]].
The selected live-copy pairs of L1204 are not required for this specialization.

## Standing

Author-recorded conditional proof, tier 0. The named corpus premises retain
their own standing. The unrefereed source behind those premises is not used
as a theorem. The result does not assert that the unmasked value has polynomial
growth or is globally constant. One adversarial reading of the proof,
charged to break it, found no fault. It was not a review under the
verification rules, no record of it is filed, and it gives no tier.

## How to verify

Read the [masking proof](_proof.md), then the specified base-pair sections of
the dependencies. No finite search is used to warrant the quantified result.

## Roadmap

The transport is complete conditional on the stated premises. Their
independent verification remains separate. The
[[research/models_computation/weak_proper_interpretations/_index|surviving signed-series route]]
avoids nonnegative path-sum coefficients.
