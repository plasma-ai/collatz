---
name: theory/g2_divergence/L4571_binary_finite_edit_limits
title: Finite binary edits and full-alphabet morphisms do not give integral descent
desc: "An aligned finite tape edit has its full odd denominator, while a nonconstant uniform letter morphism of length greater than one cannot act affinely on every binary seed."
tags: []
sources: []
id: L4571
statement: |
  Let P=243,Q=128,D=115,rho=Q/P and Y(s)=(D/P) sum_(i>=0)s_i rho^i
  in Z_2 for binary tapes. If s and t agree beyond h but s_h differs
  from t_h, then the rational Y(s)-Y(t) has reduced denominator
  P^(h+1); in particular two distinct such tapes cannot both have
  ordinary integer seeds. If a nonconstant uniform morphism sends
  each binary letter to a binary block of length k and satisfies
  Y(phi(s))=alpha Y(s)+beta for all binary tapes with fixed 2-adic
  constants alpha,beta, then k=1 and phi is identity or complement.
  These restrictions do not cover infinite edits on a proper block
  language or source-dependent recodings.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T20:58:30Z
updated: 2026-12-09T08:08:24Z
---

# Finite binary edits and full-alphabet morphisms do not give integral descent

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4571_binary_finite_edit_limits/_proof|_proof]]: The final changed digit is a 3-adic unit; toggling two input positions forces a uniform affine letter code to have length one.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is
elementary and includes the exact scope of both restrictions.
No independent review is recorded.

[[theory/g2_divergence/L4570_guarded_binary_block_descent/_index|Guarded infinite block recodings lie outside both restrictions and supply a conditional repair]].
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/binary_companions|The source-descent analysis explains why the repair still needs ordinary-integer coverage]].

**How to verify.** From the repository root, run
`uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/main.py`.
The companion checks test all nonzero last-digit difference vectors
through length 9 and the two-position affine condition for all
nonconstant uniform morphisms through block length 4. These are
finite countertests; the displayed universal conclusions use the proof.

## Roadmap

The stated finite-edit denominator and uniform-morphism obstructions are closed at author standing (tier 0; no independent review or Lean formalization). Establishing ordinary-integer coverage for infinite guarded block recodings in [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/binary_companions|the binary-companions analysis]] remains open.
