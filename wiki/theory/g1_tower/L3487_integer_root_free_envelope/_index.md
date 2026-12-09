---
name: theory/g1_tower/L3487_integer_root_free_envelope
title: An integer-root-free envelope detects the positive integer slice
desc: |
  Signed lattice minima exclude only positive integer roots and have an exact floor-sum optimizer and finite integer-trap estimate.
tags: []
sources: []
id: L3487
statement: |
  For alpha in Z_2 and nu>=1 let eta_nu be the minimum of |a|+|b| over
  nonzero integer pairs with a alpha+b=0 mod 2^nu and no positive integer
  root of aZ+b. Put C_nu=2^nu/eta_nu. This equals the supremum of the
  fully primitive allowed ratios, is nondecreasing, tends to N when
  alpha=N is a positive integer, and tends to infinity otherwise.
  If C_nu<=H and 2^nu>4H^3, then some k>=0 and integer N satisfy
  2^k<=H, 1<=N<2H^2, and alpha=N mod 2^(nu-k).
  The difference of the diamond floor-sum count and the positive-root
  count in the proof computes eta_nu and a global minimizer exactly.
status: proved
tier: 0
depends_on:
  - L3483
  - L3486
created: 2026-10-26T00:00:00Z
updated: 2026-12-09T08:08:24Z
---

# An integer-root-free envelope detects the positive integer slice

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3487_integer_root_free_envelope/_proof|_proof]]: Complete author-recorded argument with its hypotheses and scope.

***

The [[theory/g1_tower/L3487_integer_root_free_envelope/_proof|proof establishes the stated clauses]] at author-recorded tier 0. No independent review or Lean proof is claimed.

The inequality for an actual orbit uses the same positive integer N in every nonzero evaluation aN+b. Unlike the positive cone, this statistic can diverge at a positive nonintegral rational. Its cofinal growth on arbitrary H1 words is open.

The [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/signed_values/_index|signed-value research argument locates this result in the whole-target sketch]]. The [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/signed_values/evidence/_index|re-runnable exact evidence checks the declared finite domains and controls]]. Finite computations do not replace the general proof or establish a cofinal H1 gain.

**Verification record.** The statement and proof are author-recorded. The linked checker reconstructs the finite examples with integer and rational arithmetic; it confers no independent verification tier.

## Roadmap

The stated signed lattice-minimum optimizer and integer-trap estimate are closed at author standing (tier 0; no independent review or Lean formalization). Proving cofinal growth of this signed statistic on arbitrary H1 words in [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/signed_values/_index|the signed-values sketch]] remains open.
