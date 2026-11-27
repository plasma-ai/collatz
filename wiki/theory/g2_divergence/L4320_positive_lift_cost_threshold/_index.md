---
name: theory/g2_divergence/L4320_positive_lift_cost_threshold
title: A sharp fixed-budget threshold on a positive lift family
desc: |
  A fully specified convergent lift family retains one genuine pd bank; below an exact coefficient threshold all its normalized ratios are uniformly bounded, and the threshold attains an unbounded ratio.
tags: []
sources: []
id: L4320
statement: |
  Set T=53, O=37, E_T=314752798008263616 and
  k_j=91889544775706953+300189270593998242*j for integers j>=0.
  The numbers z_j=(2^53*(2^k_j+1)-E_T)/3^37 are positive integers.
  Their shifted ternary orbits follow the first 53 bits of source 704,
  reach 2^k_j+1, and converge. Each has globally pd adjacent pairs
  (13,14),(22,23),(46,47), giving the canonical bank d=1,r=2,s=5,M=48.
  For this bank let F_j,G_j,K_j be the full first-failure, first-internal-
  separation and zero rows of L4316. The least fixed integer budget C
  for which the ratios Q of nonzero rows u*F_j+v*G_j+t*K_j with
  |u|+|v|+|t|<=C are unbounded as j varies is C*=45195604084798.
  At C* the fixed weights (19547092124187,1525354959106,-24123157001505)
  have primitive direction f*=(450283905890997363,305745598753522624),
  with f*(z_j)=2^(53+k_j). Below C* all ratios are uniformly bounded,
  even when the weights depend on j. The sources vary and converge;
  this is not a fixed-source divergence or H2 exclusion theorem.
status: proved
tier: 0
depends_on: [L4316, L4319]
created: 2026-10-26T23:00:00Z
updated: 2026-10-27T00:10:49Z
---

# A sharp fixed-budget threshold on a positive lift family

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4320_positive_lift_cost_threshold/_proof|_proof]]: A fully specified convergent lift family retains one genuine pd bank; below an exact coefficient threshold all its normalized ratios are uniformly bounded, and the threshold attains an unbounded ratio.

***

**Standing.** Author-recorded proof, tier 0. The complete argument is
in [the proof](_proof.md); no independent verification is asserted.

The threshold concerns one finite bank along varying convergent positive
sources. It does not bound moving banks on a fixed divergent H2 history.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/balanced_forks/costed_completion/_index|The costed-completion research sketch]] explains its
role and the remaining same-history height gap toward L528.

## Roadmap

The stated proposition is closed at author standing. It does not establish
the divergent-history selector; that obligation remains in the research sketch.

**Dependency roles.** [[theory/g2_divergence/L4316_two_failure_fork_precision/_index|L4316]] supplies the canonical first-separation row identity. [[theory/g2_divergence/L4319_odd_completion_cost/_index|L4319]] bounds the nonzero-completion part at a fixed raw budget.
