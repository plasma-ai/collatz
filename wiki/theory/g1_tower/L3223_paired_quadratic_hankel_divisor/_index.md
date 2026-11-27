---
name: theory/g1_tower/L3223_paired_quadratic_hankel_divisor
desc: "All-order prime-to-six divisors of the paired quadratic moment rectangles."
tags: []
sources: []
id: L3223
statement: |
  Put q=2/3, r=q^3, e_k=k(k+1)/2+floor(k/2)ceil(k/2),
  f_k=q^e_k, and D_h=product_(1<=j<h/2)(3^(3j)-2^(3j))^(h-2j),
  with D_0=D_1=D_2=1. For every h>=1 and w>=h+1,
  the maximal-minor ideal of (f_(1+i+j))_(0<=i<h,0<=j<w)
  is (D_h) over Z[1/6]. For the integer contact image of L3222,
  0<=c<=N-2 and D>=1, the cleared lattice L has determinant
  2^P 3^e_(N-c) R_c, where
  R_c=product_(1<=j<=floor(c/2))(3^(3j)-2^(3j)).
  This odd-prime product is specific to these exact moments.
status: proved
tier: 0
depends_on: [L3221, L3222]
created: 2026-10-27T21:00:00Z
updated: 2026-10-27T21:16:40Z
---

# theory/g1_tower/L3223_paired_quadratic_hankel_divisor

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3223_paired_quadratic_hankel_divisor/_proof|_proof]]: All-order prime-to-six divisors of the paired quadratic moment rectangles. Proof.

***

**Standing.** Author-recorded, tier 0. The proof has not received
independent whole-statement review. No conclusion of L527 is asserted.

The [proof](_proof.md) supplies the argument. The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/_index|evaluated-kernel sketch explains its role and the remaining source-height problem]].

**How to verify.** Read the proof and its exact hypotheses. Run the
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/evidence/_index|portable exact checks for the image identities, finite forms and controls]].
The finite calculations test the argument; the all-order conclusions rely
on the written proof.

## Roadmap

This claim supplies the stated algebraic or countermodel input. The
source-dependent cofinal primitive-height estimate and selection on one
arbitrary H1 orbit remain open; neither is a consequence of finite tests.
