---
name: theory/g1_tower/L12294_bounded_digits_same_order_repair
title: Bounded evaluation digits leave a same-order integral contact repair
desc: "Each original image coordinate has an explicit short integral digit section, and native membership is exactly its capped mixed residual repair."
tags: []
sources: []
id: L12294
statement: |
  For integers D>=d>=0 and I in 3^(D-d)Z, there is b(z) in Z[z]
  of degree at most d with 3^D b(2/3)=I, coefficients b_1,...,b_d
  in {-1,0,1}, and |b_0|<|I|/3^D+2. Thus ||b||_1<d+|I|/3^D+2.
  Apply this separately to a five-coordinate native image with D=n-1,
  caps d_0=n-1 and d_j=n-2 for j>=1, obtaining B_j.
  An integral contact lift Q at order N exists exactly when there are
  integral R_j of caps n-2,n-3,...,n-3 such that
  sum R_j F^j=-sum B_j F^j/(3z-2) mod z^N.
  Every lift is Q_j=B_j+(3z-2)R_j; N is unchanged.
  The digit bound alone supplies no bound for this integral repair.
status: proved
tier: 0
depends_on: [L12290]
created: 2026-10-29T15:55:00Z
updated: 2026-10-29T16:01:43Z
---

# Bounded evaluation digits leave a same-order integral contact repair

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12294_bounded_digits_same_order_repair/_proof|_proof]]: Each original image coordinate has an explicit short integral digit section, and native membership is exactly its capped mixed residual repair.

***

The individual evaluation maps admit a simple integral section. Their
coupled contact constraint remains the
[[theory/g1_tower/L12290_native_image_jet_cokernel/_index|same-order mixed-jet membership problem of L12290]].
This separates the part with an explicit coefficient bound from the
integral residual system whose price must still be controlled.

The [proof](_proof.md) gives the complete argument. [[theory/g1_tower/L12295_filtered_native_image_witness/evidence/_index|The retained exact evidence]] checks its finite witnesses.

**Standing.** Author-recorded proof, tier 0. No independent verification or solution of L527 is asserted.

## Roadmap

The stated result is established at author standing. The remaining joint integral price on one actual positive H1 source is recorded in [[research/spine_potential/g1_tower_kill_l527/native_image_fibers|the complete native-image argument]].
