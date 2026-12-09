---
name: theory/g2_divergence/L4570_guarded_binary_block_descent
title: Guarded binary block descents with arbitrarily strong contraction
desc: "Explicit block recodings preserve the original integer class under a complete divisibility guard; contraction can tend to zero, but the guard is invariant along each code and coverage remains open."
tags: []
sources: []
id: L4570
statement: |
  Put P=243, Q=128, D=115 and F(Qa+s)=Pa+s for s in {0,1},
  on positive integers y=107 mod D. For a length-k binary word W put
  R(W)=sum_(i<k) W_i P^(k-1-i)Q^i and H=(P^k-Q^k)/D.
  Suppose U,A have equal length and weight, 0<=R(U)<R(A)<H/2,
  and gcd(k-2 wt(U),D)=1. Set b0=H-2R(U), a0=H-2R(A),
  g=gcd(a0,b0), a=a0/g, b=b0/g and h=(R(A)-R(U))/g.
  Then 0<a<b, gcd(a,b)=gcd(b,DPQ)=1, b-a=2h and D divides h.
  The code U->A, complement(U)->complement(A) sends the 2-adic seed y
  to y'=(ay+h)/b. For an ordinary positive original-class source y,
  the output is an ordinary integer exactly when b divides 2y-1;
  then y' is in the original class and 1<y'<y. If the actual input
  tape is an infinite concatenation of the input blocks, y' has the
  infinite legal output tape. A compatible finite prefix of L letters
  likewise gives L legal output letters, including a partial last block.
  Such rules exist with a/b tending to zero. Along block boundaries
  of a fixed rule, gcd(2F^(kj)(y)-1,b) is invariant.
  The rule U=00011111, A=01111010 has a=154564182113051,
  b=75442930863944731 and a/b<1/(2P). If a depth-n original cell
  has center r<P mu_n, source l, and its 2n-letter source word is
  compatible with this rule, then b dividing 2l-1 is impossible,
  where mu_n and a_(2n) are the center and source minima of L4396.
  No coverage of a least infinite integer source or of arbitrary H2
  return words by these guarded codes is asserted.
status: proved
tier: 0
depends_on: ['L4396']
created: 2026-10-27T20:58:30Z
updated: 2026-12-09T08:08:24Z
---

# Guarded binary block descents with arbitrarily strong contraction

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4570_guarded_binary_block_descent/_proof|_proof]]: The full seed identity gives conditional integer descent; a real expansion of one half supplies arbitrarily strong ternary rules, while an invariant odd guard prevents automatic application.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) gives the
block identity, the full ordinary-integer guard, the strong-contraction
construction, guard invariance and the conditional minimum descent.
It proves no infinite integer exclusion and no unbounded primitive
surplus. No independent review is recorded.

**Dependency roles.**
[[theory/g2_divergence/L4396_binary_center_source_identity/_index|L4396 supplies the original coordinate, source-center identity and minima used by the conditional consumer]].
The block identity and its guards are proved directly here.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/binary_companions|The companion analysis records the tested coverage failures, full source costs and remaining application gap]].
[[theory/g2_divergence/L4571_binary_finite_edit_limits/_index|The finite-edit restriction does not apply to these infinite proper-block recodings]].

**How to verify.** From the repository root, run
`uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/main.py`.
Its companion checks reconstruct the rules and positive source pairs,
check the whole primitive pullbacks, and test the guards on retained
original histories. The existence of arbitrarily strong rules is the
infinite argument in the proof, not an inference from those finite tests.

## Roadmap

The stated guarded block recoding, guard invariance, and conditional minimum descent are closed at author standing (tier 0; no independent review or Lean formalization). Proving ordinary-integer guard coverage across binary sources in [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/binary_companions|the binary-companions analysis]] remains open.
