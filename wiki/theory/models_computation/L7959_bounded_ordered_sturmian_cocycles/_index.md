---
name: theory/models_computation/L7959_bounded_ordered_sturmian_cocycles
desc: |
  L7959: An ordered finite-state cocycle over an irrational Sturmian driver can survive indefinitely only at common fixed points.
tags: []
sources: []
id: L7959
statement: |
  Let alpha be irrational in (0,1), and let X_alpha be the two-sided
  Sturmian subshift coding rotation by alpha with A on [0,1-alpha)
  and B on [1-alpha,1), including both boundary limits. Let F be a
  finite totally ordered set and f_A,f_B strictly increasing partial
  self maps of F. An infinite compatible one-sided trajectory with
  driver in X_alpha implies that f_A and f_B have a common fixed
  point. Every compatible two-sided trajectory is constant at such a
  point. Consequently, with alpha=log2(3)-1, the maps G_A(d)=2*d/3
  on multiples of3 and G_B(d)=floor((4*d+1)/3) have no infinite
  bounded positive-integer trajectory driven by X_alpha.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T18:45:00Z
updated: 2026-10-28T02:15:44Z
---

# theory/models_computation/L7959_bounded_ordered_sturmian_cocycles

[[theory/models_computation/_index|..]]

[[theory/models_computation/L7959_bounded_ordered_sturmian_cocycles/_proof|_proof]]: Proof of the bounded ordered Sturmian cocycle theorem and its native gap application.

[[theory/models_computation/L7959_bounded_ordered_sturmian_cocycles/return_rank|return_rank]]: A finitary alternative proof by first-return generation, ordered partial injections and strict loss of original source states.

***

**Standing.** Author-recorded proof, tier 0. No independent review or
formal verification is claimed.

Use of the finite-fibre cardinality, continuous-rank and circle-jump
argument remains provisional at this author standing. Its finite tests
do not independently certify the infinite-cocycle proof. A separate
[finite rank-loss argument](return_rank.md) derives the same bounded
statement from a published return-word theorem. It is also author work;
its source dependency is explicit and it does not validate the provisional
steps of the canonical proof. The finite
[[theory/models_computation/L7965_balanced_gap_annular_reduction/_index|annular cycle reduction]]
has a separate order argument and does not consume this theorem.

This proves only the bounded case of positive gap survival. It does not
exclude an unbounded gap trajectory or prove a logarithmic survival bound.
The native-pair interpretation is supplied separately by
[[theory/models_computation/L7956_native_gap_duality/_index|L7956]].

**How to verify.** Read the [alternative argument](return_rank.md) and
its stated published dependency separately. The [canonical proof](_proof.md) uses compactness, order and the
irrational rotation partition. The
[[research/record_depth_duality/evidence/_index|finite evidence]] tests all
increasing partial maps on a four-point chain, controls for the hypotheses,
and complete bounded gap paths through height 8192.

## Roadmap

The bounded statement is closed at author-recorded standing.
[[research/record_depth_duality/gap_returns|Quantitative confinement and returns]]
identify the missing rate and a conditional visit-count supplier.
