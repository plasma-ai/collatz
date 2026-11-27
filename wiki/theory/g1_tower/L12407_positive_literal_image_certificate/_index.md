---
name: theory/g1_tower/L12407_positive_literal_image_certificate
desc: A positive primitive original image and a finite literal tail certificate give a fully paid fixed-integer obstruction.
tags: []
sources: []
id: L12407
statement: |
  Let F(z)=sum c_k z^k be the complete literal source of a
  3x+1 shortcut word with infinitely many odd and even steps, so
  c_k=2^E(2^e-1) at its nonempty even blocks. Put w=2/3 and
  C=-F(w) in Z_2. For 0<=n<=N and nonzero Q, let
  (Q,R) be integral with deg Q<=n, deg R<n and QF-R=0 mod z^N.
  Define kappa(u)=min_(k>=u,c_k!=0)(k+v2(c_k)) and
  T_N(Q)=min_(q_j!=0)(v2(q_j)+j+kappa(N-j)). Then
  v2(3^n(Q(w)C+R(w)))>=T_N(Q), with v2(0)=infinity.
  For L>=N the bound may be refined to the minimum of T_L(Q)
  and all i+v2([QF-R]_i) for N<=i<L with nonzero coefficient.
  Let (A,B)=3^n(Q(w),R(w)), g=gcd(A,B)>0. If its primitive
  image, after a common sign change, is (a,b) with a,b>=0 and
  a+b>0, then W(X)=aX+b is primitive and nonzero for every
  positive X. If C is one positive ordinary integer, then
  T_N(Q)-v2(g)-log2(a+b)<=log2 C. In particular the integer
  certificate M=T_N(Q)-v2(g)-bit_length(a+b) is at most log2 C.
  All quantities in M are obtained from finite original source
  coefficients and the full image content, without seed input.
  No cofinal actual-H1 height or image-existence estimate is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T09:01:42Z
---

# theory/g1_tower/L12407_positive_literal_image_certificate

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12407_positive_literal_image_certificate/_proof|_proof]]: Literal tail orders, complete image content and positivity prove the finite supplier and preserve signed and quinary cycles.

***

Author-recorded proof, with no independent or formal verification claim.
The complete argument is in [_proof.md](_proof.md). The
[[research/spine_potential/g1_tower_kill_l527/direct_confluence/nonstationary_selection/module_images/evidence/_index|shared evidence owner rebuilds the exact finite inputs and distinguishes them from the general proof]].

The source convention and optional weighted constructor are those of
[[theory/g1_tower/L12402_weighted_complete_prefix_transport/_index|L12402's original-coordinate framework]]. The literal source identity, tail bound and positive-image consumer are proved here. The optional constructor uses [[theory/g1_tower/L12405_full_contact_module_completion/_index|L12405's full integral completion]]; that constructor is not needed for the inequality for a given contact.

The [[research/spine_potential/g1_tower_kill_l527/direct_confluence/nonstationary_selection/module_images/positive_images|finite selection account]] gives seven retained original witnesses, selected without a seed, and the exact failed fixed-grade tests. This is a direct affine-image certificate; it makes no inference about the auxiliary contact norm or the complete class minimum.

## Roadmap

Finite tail pricing, positive nonvanishing, complete normalization and
the integer consumer are proved at author scope. Constructing cofinal
contacts with unbounded M on every actual H1 orbit remains open.
