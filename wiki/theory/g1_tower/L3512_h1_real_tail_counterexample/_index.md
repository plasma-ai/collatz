---
name: theory/g1_tower/L3512_h1_real_tail_counterexample
title: A convergent formal H1 word without a uniform depth-tail bound
desc: An explicit exponential run-gap word has attained pd maxima and a real-convergent deposit whose recentered tails exceed any fixed depth-exponential constant.
tags: []
sources: []
id: L3512
statement: |
  For any even d_0>=2, the formal parity word with blocks
  d_j=d_0*2^j and g_j=d_j/2 has pd times precisely at its odd-run
  anchors, using depth equal to the remaining odd-run length and
  discounted score 3*depth-2*time. All these maxima are attained and
  the pd depths tend to infinity. Its run-gap series converges at 2/3
  over the reals, but the recentered series f_tail at an anchor of
  depth d obeys f_tail(2/3)-1 >= (2^(d/2)-1)(2/3)^d.
  Thus H1 and real convergence of a formal word do not imply a uniform
  O((2/3)^d) bound on these tails. No integer realizer is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T12:05:55Z
updated: 2026-10-27T12:18:31Z
---

# A convergent formal H1 word without a uniform depth-tail bound

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3512_h1_real_tail_counterexample/_proof|_proof]]: An explicit exponential run-gap word has attained pd maxima and a real-convergent deposit whose recentered tails exceed any fixed depth-exponential constant.

***

The [proof](_proof.md) is author-recorded at tier 0. No independent
review or Lean proof is claimed.

The [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/growing_sources/_index|whole-source argument]] explains this result's role and its limits in
the L527 sketch. The [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/growing_sources/evidence/_index|exact evidence]] reconstructs finite sources,
their literal costs and arithmetic controls; finite checks do not replace
the infinite proof.

## Roadmap

The stated proposition has no remaining proof gap at its recorded standing.
Root separation at controlled integer source height on arbitrary H1 prefixes
remains a separate open obligation in the linked research argument.
