---
name: theory/g1_tower/L3224_odd_saturated_primitive_images
desc: "Factorization-free odd saturation and full-prefix primitive image lifts."
tags: []
sources: []
id: L3224
statement: |
  For any full-rank integer lattice L in Z^2 and Q=2^v2(det L),
  OddSat(L)={v in Z^2: mv in L for some positive odd integer m}
  equals L+Q Z^2. If B_0 is an integer row basis of L, the least
  positive m with mv in L is the least common multiple of the
  denominators of v B_0^(-1); for v in OddSat(L) it is odd.
  For nonzero v, the primitive vector obtained by dividing mv by its full coordinate
  gcd is v/gcd(v). For a complete shortcut prefix x_D=(aM+b)/2^t
  and alpha_D=-3^D(x_D+1)/2^D, pulling back (U,V) gives
  (A,B)=(-3^D aU,-3^D(b+2^t)U+2^(t+D)V) and
  AM+B=2^(t+D)(U alpha_D+V). Odd division loses no dyadic
  precision, whereas any dyadic gcd loses its full valuation.
  The guard 3|A and 3 not|B excludes every integer root.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T21:00:00Z
updated: 2026-10-27T21:16:40Z
---

# theory/g1_tower/L3224_odd_saturated_primitive_images

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3224_odd_saturated_primitive_images/_proof|_proof]]: Factorization-free odd saturation and full-prefix primitive image lifts. Proof.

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
