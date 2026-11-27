---
name: theory/g1_tower/L3726_independent_block_character_norms
title: Independent block characters give equality at every degree
desc: Full spatial multiplicative independence identifies actual and free graph laws, including complete correction minima; arbitrarily deep ordinary first returns satisfy it.
tags: []
sources: []
id: L3726
statement: |
  For odd a>=3 and c in {-1,1}, take a positive ordinary shortcut ax+c
  prefix with B maximal parity blocks. Mark odd states by (a-2)x+c
  and even states by (a-2)x, assume all marks positive, and let b_beta
  be its block-start marks. If
  2,a,b_1/b_0,...,b_(B-1)/b_0 are multiplicatively independent, then
  after removing the unit character chi(b_0), its full character graph
  has the same Haar law as its free affine-source graph. Their
  logarithmic masses agree, as do all complete Grams on transported
  polynomial supports and the full polynomial variational infima for
  h=Qp with p_0 identically 1. Additional spatial characters cannot
  lower those infima. In the ternary positive map this condition holds
  for every odd d>=3 at source n=2^d-1 and cut N=d+2, whose word is
  1^d,0,1. It also holds at source 65535, cuts 23 and 40, with full
  spatial ranks 4 and 11. These are finite-cut equalities and do not
  assert independence at all later cuts of any fixed source.
status: proved
tier: 0
depends_on: [L3724]
created: 2026-10-27T20:08:25Z
updated: 2026-10-27T20:08:25Z
---

# Independent block characters give equality at every degree

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3726_independent_block_character_norms/_proof|_proof]]: Independent rational characters identify the entire graph weight and its polynomial correction problem, with explicit ordinary-source families.

[[theory/g1_tower/L3726_independent_block_character_norms/evidence/_index|evidence/]]: Ordinary integer prefixes reconstruct prime-valuation matrices, exact ranks, nonzero minors and deep-return coprimality witnesses.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) uses
Fourier orthogonality and a spatial-coset decomposition. The
[evidence](evidence/_index.md) reconstructs exact prime-valuation
matrices and nonzero minors from the retained integer sources.
No independent verification is recorded.

The independence hypothesis is spatial: the rational generators
listed in the statement must have full rank. Full rank of a matrix
that has an additional time row is not a substitute. No restriction
of a norm to a measure-zero parameter slice is used.

## Roadmap

The result explains an exact limitation of source-specific gain at
some complete deep returns in the
[[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/_index|mixed-block L527 sketch]].
It does not rule out an improvement shared by both models, or a
source-specific gain after later blocks create relations. The family
varies its original integer with d and cannot replace the one-source
condition in an infinite H1 argument. The
[[theory/g1_tower/L3725_source_fibre_residual_corrections/_index|growing source-fibre construction]]
therefore remains available; its global signed estimate is open.
