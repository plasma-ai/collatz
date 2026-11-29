---
name: theory/g1_tower/L11696_modular_source_image
desc: |
  A weighted coefficient lattice supplies nonzero original-source image pairs
  with unbounded potential gain, without an integer nonroot guarantee.
tags: []
sources: []
id: L11696
statement: |
  Put d=16, alpha=log2(3), c_i=i(i-1)/2+sum_(j=0)^i floor(sqrt(j)),
  F(X)=sum_(i>=0)(2/3)^c_i X^i and z=2^(d+2)/3^(d+1).
  For each integer r>=1 set m=3r, n=2r, L=m+n+1,
  E=m(m+1)/2+mn+(d+2)L, H=[m(m-1)+n(n+1)]/2+(d+1)m
    +sum_(j=0)^m floor(sqrt(j)),
  C=n(m+d+2)-(alpha/6)n(3m+n+3d+2), and
  G_r=E-alpha(H+d)-1-log2(n+1)-C.
  There exist coprime integers A_r,B_r, not both zero, and an integer e_r,
  independent of the source, such that every ordinary integer source u_0
  realizing the complete unit-gap prefix d_i=d+i+floor(sqrt(i)), 0<=i<=L,
  satisfies v2(A_r u_0+B_r)>=e_r, with v2(0)=infinity, and
  e_r-log2 max(abs(A_r),abs(B_r))>=G_r.
  Here G_r=[(27-17alpha)/6]r^2-O(r^(3/2)+r+log r) tends to infinity.
  The pairs arise from coefficient vectors q_j=2^(mj)a_j/3^[j(m+n-j)],
  a_j integer, and P=[QF]_(<=m), followed only by removal of common
  evaluated factors 1-X/z with the specified dyadic rescaling, full
  ternary clearing and full primitive division.
  No assertion that A_r u_0+B_r is nonzero is included.
status: proved
tier: 0
lean: Collatz.L11696.claim
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-11-24T18:27:42Z
---

# theory/g1_tower/L11696_modular_source_image

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L11696_modular_source_image/_proof|_proof]]: A finite lattice quotient gives the weighted bound and pays both original residuals.

[[theory/g1_tower/L11696_modular_source_image/deflation|deflation]]: Common evaluated roots can be divided out without losing the full native price.

***

The [coefficient construction](_proof.md) and [common-root removal](deflation.md)
are author proofs, tier 0. The weighted-box step is proved directly by
pigeonhole in a finite lattice quotient; no unrefereed external premise is used.
The result repairs a zero-image obstruction while leaving evaluated
nonvanishing at the integer source open.

**Standing.** The declaration named in the `lean:` field,
`Collatz.L11696.claim`, exists in the Lean corpus and passes the axiom audit
(propext, Classical.choice, Quot.sound; no sorry, no native_decide). No
`Fidelity.lean` pins and no independent whole-statement fidelity audit of that
declaration are retained, so the tier stays as recorded (tier 0).

The [[research/spine_potential/g1_tower_kill_l527/fixed_source_windows/evidence/_index|finite evidence]] checks four exact
common-root inputs, every deflated coefficient condition, complete clearing,
primitive content and both original residuals. The finite tests do not prove
the asymptotic statement; its proof is the two linked pages.

## Roadmap

The stated construction is proved at author standing. To exclude a fixed
ordinary source, its forms must also avoid that source as a root. The
[[theory/g1_tower/L11697_ternary_guarded_source_coset/_index|ternary-guarded coset]] supplies that nonroot property with a
different price whose cofinal bound remains open. The
[[research/spine_potential/g1_tower_kill_l527/fixed_source_windows/modular_forms|research sketch]] separates this price question
from coverage of arbitrary actual H1 carries.
