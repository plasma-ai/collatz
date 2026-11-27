---
name: theory/g1_tower/L11704_pade_flag_ternary_content
desc: |
  Exact ternary content of every nonlinear Padé cut closes the integer nonroot gap of the full exact line.
tags: []
sources: []
id: L11704
statement: |
  In the nonlinear coefficient module of L11696 and L11697, let r>=1,
  m=3r, n=2r, H_j=j(m+n-j)+c_(m-j)+17m, H=max H_j, H_Q=n(m+17)-16
  and G=H-H_Q. For 0<=S<=n put V_S={t_(m+1)=...=t_(m+S)=0},
  F_S=Lambda_bin intersect V_S and ell(a)=3^H P_a(z). Then
  rank(F_S)=n+1-S and v3(gcd ell(F_S))=nu_S=H-max_(S<=j<=n)H_j<G.
  If j_star is the largest maximizing H-index, F_S contains an ell-unit
  at three exactly when S<=j_star. Every primitive pair from the full
  exact line F_n has 3|A and 3 not dividing B. More generally, k=n+1-S
  independent vectors in F_S of W-norm at most L supply a vector with
  ell-order exactly nu_S and W at most max(1,k/2)L. Its primitive
  original-source gain is at least E-log2(3)(H+16-nu_S)-log2 W.
  No useful cofinal bound on this L is claimed.
status: proved
tier: 0
depends_on:
  - L11696
  - L11697
created: 2026-10-29T16:10:00Z
updated: 2026-10-29T16:19:55Z
---

# theory/g1_tower/L11704_pade_flag_ternary_content

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L11704_pade_flag_ternary_content/_proof|_proof]]: Exact image ideals from unique extremal minors, with a paid integer nonroot extraction.

***

The [proof](_proof.md) computes the image ideal using saturated integer
kernels and unique extremal determinant terms. Odd cofactor sizes are
not discarded in this localization argument.

For the full exact Padé line, every nonzero rational normalization has
the same primitive pair up to sign. That pair has 3|A and 3 not dividing
B, so Au+B is nonzero for every ordinary integer u. Its full height is
still unbounded by any useful cofinal estimate here.

## Roadmap

The exact ideal closes the content half of the
[[research/spine_potential/g1_tower_kill_l527/fixed_source_windows/pade_flags/_index|homogeneous-contact route]]. Rank-k short independent
vectors yield an image of exact ternary order nu at a multiplicative
norm cost max(1,k/2). A cofinal price for those vectors remains open.
The [[theory/g1_tower/L11705_fixed_source_profile_twin/_index|fixed-source profile twin]] shows why valuations
alone cannot supply such a price.

The [[research/spine_potential/g1_tower_kill_l527/fixed_source_windows/pade_flags/evidence/_index|executable evidence]] checks exact
small kernels, denominator optimization, explicit cofactor vectors,
primitive pairs and the failed price constructions. It is finite
author evidence, not independent verification of this proof.
