---
name: theory/g1_tower/L3221_evaluated_contact_image_ideal
desc: "The maximal-minor ideal of a complete contact kernel after evaluation."
tags: []
sources: []
id: L3221
statement: |
  Let R be a principal ideal domain contained in Q, F(X)=sum f_k X^k
  with f_k in R, z a nonzero element of R, N>=2 and 0<=c<=N-2.
  Let C=(f_(k-i)) have rows N+1<=k<=N+c and columns 0<=i<=N,
  and H=(f_(k-i)) have rows N<=k<=N+c and columns 0<=i<=N-1.
  Assume both have full row rank. For the complete kernel K=ker C
  and A_B=[BF]_(<=N), set I={(B(z),-A_B(z)):B in K}.
  Then I has rank two, its zero-image kernel has rank N-1-c, and
  Delta_2(I)=(z^(N+c+1)) Delta_(c+1)(H)/Delta_c(C)
  as fractional ideals of R, with Delta_0=R.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T21:00:00Z
updated: 2026-10-27T21:16:40Z
---

# theory/g1_tower/L3221_evaluated_contact_image_ideal

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3221_evaluated_contact_image_ideal/_proof|_proof]]: The maximal-minor ideal of a complete contact kernel after evaluation. Proof.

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
