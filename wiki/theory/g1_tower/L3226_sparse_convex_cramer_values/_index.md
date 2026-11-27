---
name: theory/g1_tower/L3226_sparse_convex_cramer_values
desc: "Exact two-place valuations of sparse convex contact columns and their bounded-degree height obstruction."
tags: []
sources: []
id: L3226
statement: |
  Let e_0=0 have positive strictly increasing integer increments delta_k,
  f_k=(2/3)^e_k, F(X)=sum f_k X^k, z=2(2/3)^D with D>=1, and
  0=i_0<i_1<...<i_c=J<=N with c>=1. The uniquely normalized contact
  polynomial B supported on these indices, with b_0=1 and [BF]_k=0
  for N+1<=k<=N+c, gives a primitive pair (U,V) proportional to
  (B(z),-[BF]_(<=N)(z)). Both entries are odd,
  v2(U F(z)+V)=(N+c+1)(D+1)+e_(N+1)+sum_(r=1..c)delta_(N+r+1-i_r),
  v3(U)=D(N-J)+e_(N-J), and v3(V)=0.
  For complete gap-one words with d_0>=1 and 1<=d_(i+1)-d_i<=h,
  the original-prefix surplus of the columns i_r=r tends to minus
  infinity for each fixed c as anchor plus numerator degree tends
  to infinity. This conclusion concerns those columns, not arbitrary
  directions in the complete contact image.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T23:20:00Z
updated: 2026-10-27T23:27:00Z
---

# theory/g1_tower/L3226_sparse_convex_cramer_values

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3226_sparse_convex_cramer_values/_proof|_proof]]: Unique extreme matchings give actual valuations; the complete prefix gives a negative quadratic height bound.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) includes
the complete original-prefix calculation and its quantitative bound.
This is a failure theorem for a specified family, not an upper bound
on the full evaluated image or a solution of L527.

**How to verify.** Read the proof and run the
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/evidence/_index|exact reconstruction of 2,565 sparse columns and the subsequent paid repair]].

## Roadmap

The stated valuations and bounded-degree conclusion are closed at author
standing. The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/_index|folded-contact sketch changes the contacts and optimizes a full two-dimensional image]],
which lies outside this obstruction.
