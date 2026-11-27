---
name: theory/g1_tower/L11751_triple_content_confluent_quotient
desc: "The complete evaluated triple bounds every confluent denominator and the full norm of a root-removing direct quotient."
tags: []
sources: []
id: L11751
statement: |
  Let G in Z[X] have degree<T and coefficients of absolute value at most
  one, 1<=h<T, and K_h={(Q,R) in Z[X]^2:deg Q<=h,deg R<h,X^T divides QG-R}.
  Let A,B be coprime positive integers with w=A/B<1/8 and D=BX-A.
  For U in K_h define S_U=(Q_U G-R_U)/X^T, E_h(U)=(B^h Q_U(w),
  B^(h-1)S_U(w),B^(h-1)R_U(w)), g_U=gcd(E_h(U)),
  N(U)^2=||Q_U||_2^2+||R_U||_2^2+||S_U||_2^2 and
  M(U)=max(|Q_U(w)|,|R_U(w)|,|S_U(w)|). Suppose U(w)!=0 and
  det(U,V) is nonzero with exact multiplicity t>=1 at w for V in K_h.
  Write the degree<t local scalar quotient as J/H with H>0 and all integer
  X-coefficients of (J,H) primitive. Then H divides g_U^t, and
  W=(HV-JU)/D^t is in K_(h-1), det(U,W)(w)!=0, and
  N(W)<=t[11 g_U N(U)/(M(U)(B-A))]^t N(V).
  The estimate is before any removal of complete coefficient content.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T09:45:00Z
updated: 2026-10-29T10:08:48Z
---

# theory/g1_tower/L11751_triple_content_confluent_quotient

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L11751_triple_content_confluent_quotient/_proof|_proof]]: The complete evaluated triple bounds every confluent denominator and the full norm of a root-removing direct quotient.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is complete for the stated implication. No independent examination is claimed.

This is a complete coefficient estimate. Its evaluated content is the gcd of
all three integer evaluations, not coefficient content and not one component's
denominator. The primitive polynomial relation is taken in powers of X.

The local scalar construction is compatible with the confluent division in
L3332, but is proved here directly. [[theory/g1_tower/L11752_weighted_anchor_separation_supplier/_index|The adaptive supplier]]
uses this bound to isolate the remaining cofinal input.

## Roadmap

The stated denominator and quotient inequalities are proved. A cofinal
source-specific bound on g_U N(U)/M(U) remains necessary for this supplier;
it is not a conclusion of this claim.

**How to verify.** Read the stated scope and the [[research/spine_potential/g1_tower_kill_l527/trace_contact_balance/evidence/_index|exact finite evidence with its limitations]]. From the repository root run `uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/trace_contact_balance/evidence/main.py`. Finite checks do not certify an asymptotic bound.
