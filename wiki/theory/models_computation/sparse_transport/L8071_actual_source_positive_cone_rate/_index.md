---
name: theory/models_computation/sparse_transport/L8071_actual_source_positive_cone_rate
title: "L8071: All-height positive-cone selection on an actual source"
desc: "All-height positive-cone selection on an actual source."
tags: []
sources: []
id: "L8071"
statement: "Fix one original positive integer n in the complete reserve-nine progression of L8060/L8064, with R=n+1, companion m=(3n+11)/4 and mass 4/R^2. If its actual balanced-pair orbit continues infinitely, let E be its binary code and M_r the least ||P||_1+||Q||_1 over integer P,Q of degree <=2r, formal contact QE-P=O(X^(3r+1)), and P(q),Q(q)>0 at q=2^63/3^40; put M_r=infinity for an empty set. The proposed estimate is limsup_r [63(3r+1)-2r log_2(3^40)-log_2 M_r]=infinity. This assertion is open; its universal quantifier concerns one fixed original at a time, not unrelated finite realizations."
status: "open"
depends_on: ["L8060", "L8064", "L8069"]
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T17:43:34Z
---

# L8071: All-height positive-cone selection on an actual source

[[theory/models_computation/sparse_transport/_index|..]]

[[theory/models_computation/sparse_transport/L8071_actual_source_positive_cone_rate/approach|approach]]: All-height positive-cone selection on an actual source.

***

Fix one original positive integer n in the complete reserve-nine progression of L8060/L8064, with R=n+1, companion m=(3n+11)/4 and mass 4/R^2. If its actual balanced-pair orbit continues infinitely, let E be its binary code and M_r the least ||P||_1+||Q||_1 over integer P,Q of degree <=2r, formal contact QE-P=O(X^(3r+1)), and P(q),Q(q)>0 at q=2^63/3^40; put M_r=infinity for an empty set. The proposed estimate is limsup_r [63(3r+1)-2r log_2(3^40)-log_2 M_r]=infinity. This assertion is open; its universal quantifier concerns one fixed original at a time, not unrelated finite realizations.

**Dependency roles.** [[theory/models_computation/sparse_transport/L8060_mixed_renewal_source_diagonal/_index|L8060 specifies complete originals and positive source atoms]]. [[theory/models_computation/sparse_transport/L8064_balanced_pair_finite_height_bound/_index|L8064 supplies the balanced recurrence and its fixed negative rational target]]. [[theory/models_computation/sparse_transport/L8069_positive_contact_cone/_index|L8069 supplies qualitative forms and the nonzero integer inequality]].

## Standing and verification

The claim is open. Qualitative existence and finite examples do not supply its quantitative conclusion. The [open argument](approach.md) states the full scope. [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/selection/_index|The exact evidence reconstructs the sources, polynomial forms and control witnesses]].

## Roadmap

[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/arithmetic_selection|The selection sketch keeps the quantitative source estimate and full positive exit occupation open]]. Prove or refute the stated rate on one fixed actual original; the general bounded-alphabet extension fails.
