---
name: theory/g1_tower/L3594_reciprocal_first_face_budget
desc: The first Newton face bounds primitive dyadic order per actual degree for all same-source reciprocal sections.
tags: []
sources: []
id: L3594
statement: |
  Let Y>=1 be an integer and let the integral formal power series A(q) have A(0)!=0,
  k=v2(A(0)), and v2(A_j)+j>=k for every nonzero A_j. For odd p>=3 set
  theta=2/p, H_(l,n)=[A^(-l)]_(<=n)(theta), H_(0,n)=1, and
  C_(r,n)(Z)=sum_(l=0..r) binom(r,l)(Z-Y)^l H_(l,n), r>=1,n>=0.
  If m is its actual degree and P is its primitive integer normalization
  with positive clearing factor, then P(Y)>0 and v2(P(Y))<=mk.
  For m>0, (v2(P(Y))-log2(norm_1(P)))/m<=k; for m=0, P=1.
  The valuation bound is sharp at n=0.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T08:16:24Z
updated: 2026-10-27T08:16:24Z
---

# theory/g1_tower/L3594_reciprocal_first_face_budget

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3594_reciprocal_first_face_budget/_proof|_proof]]: The first Newton face bounds primitive dyadic order per actual degree for all same-source reciprocal sections.

***

**Standing.** Author-recorded, tier 0. The [complete argument](_proof.md)
has not been independently reviewed or formally verified. Its scope is the
stated construction, not L527 or an arbitrary-source height theorem.

**How to verify.** Read the proof and run
`uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/positive_source/evidence/main.py` from the repository
root. The [[research/spine_potential/g1_tower_kill_l527/positive_source/evidence/_index|finite evidence]] states its exact domains
and does not replace an all-order proof or the external Meyer premise.

## Roadmap

The stated proposition is complete at author standing. The
[[research/spine_potential/g1_tower_kill_l527/positive_source/_index|positive-source supplier argument]] still needs an
arithmetic cofinal height estimate on one ordinary integer H1 source.
