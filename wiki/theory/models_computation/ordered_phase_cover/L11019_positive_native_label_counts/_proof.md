---
name: theory/models_computation/ordered_phase_cover/L11019_positive_native_label_counts/_proof
desc: "Complete author argument with original-unit integrality and exact limits."
tags: []
sources: []
created: 2026-10-29T08:05:00Z
updated: 2026-10-29T08:05:00Z
---

# theory/models_computation/ordered_phase_cover/L11019_positive_native_label_counts/_proof

***

Positions with b_i=1 are nonconsecutive because t/r>1/2: after a
nonwrapping addition of t, the next addition wraps. Thus the B edges
in the statement have disjoint endpoints. On each, the only forbidden
binary choice is (k_i,k_(i+1))=(0,1), leaving three choices. All other
eligible vertices have at most two choices. Additional restrictions
caused by a forced-zero vertex can only reduce the count. Passing from
label paths to native words can identify words, so it cannot increase it.
If a path revisits a cyclic rank, treating its two labels independently
enlarges the family and does not assert realizability by one common vector.

The [[research/models_computation/ordered_phase_cover/languages|language
argument]] states the asymptotic consequences, the discrepancy bound,
first tests and remaining full-conductor obligation. The exact evidence
compares arc representatives with every rank for the declared 9950
signatures and computes the number of positive paths by an independent
level-transition recurrence. The identity is combinatorial; the specific
positive-offset height estimate enters only in its ordinary-cycle consumer.
