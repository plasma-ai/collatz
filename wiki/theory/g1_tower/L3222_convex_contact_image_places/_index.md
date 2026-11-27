---
name: theory/g1_tower/L3222_convex_contact_image_places
desc: "Exact dyadic source precision and triadic denominator for convex moments."
tags: []
sources: []
id: L3222
statement: |
  Let e_0=0 and let the positive integer increments e_(k+1)-e_k
  be strictly increasing. Put f_k=(2/3)^e_k and z=2(2/3)^D
  with integer D>=1. For N>=2 and 0<=c<=N-2 let K be the complete
  integer kernel of [BF]_k=0 for N+1<=k<=N+c, deg B<=N,
  and I={(B(z),-[BF]_(<=N)(z)):B in K}. Put g=N-c and
  P=(N+c+1)(D+1)+(c+1)e_(c+1)-c e_c.
  The image has rank two and I tensor Z_2 equals
  {(U,V) in Z_2^2: U F(z)+V=0 modulo 2^P}.
  The least common denominator of I is exactly 3^(DN+e_g);
  for L=3^(DN+e_g)I one has L tensor Z_3=3^e_g Z_3 x Z_3.
  The dyadic conclusion also holds for moments with the same dyadic
  valuations and arbitrary odd units, and for every nonzero rational
  z with delta=v2(z)>=1, replacing D+1 by delta in P.
  If f_k=(2/3)^e_k u_k
  with positive integers u_k coprime to six, both conclusions hold.
status: proved
tier: 0
depends_on: [L3221]
created: 2026-10-27T21:00:00Z
updated: 2026-10-27T21:16:40Z
---

# theory/g1_tower/L3222_convex_contact_image_places

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3222_convex_contact_image_places/_proof|_proof]]: Exact dyadic source precision and triadic denominator for convex moments. Proof.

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
