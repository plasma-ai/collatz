---
name: theory/g2_divergence/L4006_finite_height_coverage/_refutation
title: Finite growth does not force the proposed one-period height bound — refutation
desc: |
  Complete author-recorded refutation of L4006, with its precise scope.
tags: []
sources: []
created: 2026-10-26T07:00:00Z
updated: 2026-10-26T07:00:00Z
---

# Finite growth does not force the proposed one-period height bound — refutation

***

**Verification record.** Author-recorded refutation; no independent review.
The finite checks and their limitations are specified in the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/evidence/_index|evidence contract]].

Paths beginning with `evidence/` are relative to the shared evidence home
linked above.

Use the [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/coordinates|shortcut, depth, fixed-seed and height conventions]].

For every finite distinct positive shortcut trajectory z_0,...,z_T, let
h_(t,s) be the primitive absolute coefficient height of the complete-prefix
period form for [t,s), and let peak=max(z_0,...,z_T). The refuted statement
is max_(0<=t<s<=T)(s-log2 h_(t,s)) >= log2(peak/z_0)-11.
The precision used here is the one-period lower bound s, not its possible
extra first-mismatch precision.

The finite inequality OH(kappa,C) asks that the maximum one-period score through T
dominate kappa times the observed growth, minus C. This is a finite
strengthening, not the divergent-H2 supplier itself.

The shared `evidence/main.py` checks an exact counterexample to OH(1,11),
including the entire seed, prescribed 96-block word, peak, and best pair in
`evidence/assets/oh_witness.json`.
Its T is 342, growth is 48.900775... bits, and the maximum S1 over **all
58653 parity-cut pairs** is 26.134423... bits, at (63,118). The refutation
uses exact cross multiplication on every pair:

    2^(s+11) z_0 < peak * h_(t,s).

All evaluations are nonzero. This refutes the stated finite inequality using exact integers. It establishes no theorem about every kappa,C or an infinite
divergent realization, and no statistical non-genericity conclusion.
