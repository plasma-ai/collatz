---
name: theory/models_computation/L1008_quadratic_branch_supplier
title: "L1008: Quadratic two-height supplier"
desc: "The eventual four-fifths weighted two-height bound at exponent 32 is open and would supply a positive uniform phase rate."
tags: []
sources: []
id: L1008
statement: "For n>=3 define A_n=K_n[lift F_(n-2)] and B_n=K_n[cos(2*pi*r/3^n)*lift F_(n-2)] using the original field of L1006. There exists n_0 such that for every n>=n_0, sum_units A_n^30 B_n^2 <= (4/5) sum_units F_(n-2)^32."
status: open
depends_on: [L1006]
created: 2026-10-25T02:30:00Z
updated: 2026-12-09T08:08:24Z
---

# L1008: Quadratic two-height supplier

[[theory/models_computation/_index|..]]

***

## Statement

For n>=3 define A_n=K_n[lift F_(n-2)] and B_n=K_n[cos(2*pi*r/3^n)*lift F_(n-2)] using the original field of L1006. There exists n_0 such that for every n>=n_0, sum_units A_n^30 B_n^2 <= (4/5) sum_units F_(n-2)^32.

This is **H-Q2**, an open sufficient input. The exact n=4 ratio is
0.7574784765265917..., below four fifths. The branch inequality would then
give an eventual moment factor below 7/8. Dropping the coarse cosines or
using separate branch norms fails even at that finite cell. A nonpositive
height-three term and the proposed universal margin are false on actual
fields. The exact nine-lift identity retains the missing coarse correlation.

L1007 is a different sufficient input, at exponent 64, and is not claimed
to imply this fixed-exponent assertion. Necessity and strict weakness
relative to (H) or the conjecture are unknown.

**Definition and implication.**
[[theory/models_computation/L1006_generated_moment_smoothing/_index|L1006 defines the original field and proves the conditional moment inequality]].
Its [proof](../L1006_generated_moment_smoothing/_proof.md) and
[exact evidence](../L1006_generated_moment_smoothing/evidence/_index.md)
give the finite comparisons and the stated scope of the obstructions.

## Roadmap

- [ ] Prove the eventual four-fifths weighted two-height 32nd-moment bound (H-Q2) retaining the coarse cosine correlation in the exact nine-lift identity, or exhibit a counterexample.
- [ ] Combine a proof with [[theory/models_computation/L1006_generated_moment_smoothing/_index|L1006]] to obtain an eventual moment factor below $7/8$ and a positive uniform phase rate.
