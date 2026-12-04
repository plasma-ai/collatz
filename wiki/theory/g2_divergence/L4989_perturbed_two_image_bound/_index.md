---
name: theory/g2_divergence/L4989_perturbed_two_image_bound
title: 'Two small evaluated images for perturbed gaps'
desc: |
  The open arithmetic input is two distinct small evaluated images, not two independent coefficient vectors.
tags: []
sources: []
id: L4989
statement: |
  Use q,t,delta,e,F,m=9n,ell=n/2,P_X,Q_X and the integer kernel
  of the middle-coefficient equations in L4986. There exist a real
  eta<135-82log_2(3), an unbounded set of even n and bounds H_n with
  log_2 H_n <= eta*n^2+o(n^2), such that for every binary sequence
  epsilon there are two integer kernel vectors X,Y of sup norm at most H_n
  with P_X(t)Q_Y(t)-P_Y(t)Q_X(t)!=0. The constants, orders and bounds
  are uniform in epsilon. The matrix and this nonzero-determinant condition
  depend only on epsilon_(m-n+2),...,epsilon_(m+ell+1).
status: open
depends_on: [L4986]
created: 2026-10-28T03:45:00Z
updated: 2026-10-28T05:16:25Z
---

# Two small evaluated images for perturbed gaps

[[theory/g2_divergence/_index|..]]

***

**Standing.** Open; no proof or tier is claimed.

**Dependency role.** [[theory/g2_divergence/L4986_p5_perturbed_auxiliary_forms/_index|L4986 supplies the auxiliary forms, the clearing integer and the uniform valuation bound]]. Two distinct images would force irrationality of the associated two-adic carry series by the nonzero integer argument in the research sketch.

## Roadmap

Prove a uniform bound for two distinct evaluated images of the explicit integer kernel. [[theory/g2_divergence/L4990_auxiliary_kernel_rank_escape/_index|L4990 proves that the whole kernel has evaluated rank two and that a uniform last-minimum bound suffices]]. It does not bound the image rank of a small coefficient box. The complete tests at n=4,6 and the specified larger automatic profiles are finite only. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/arithmetic_precision/kernel_geometry/_index|The kernel-geometry sketch retains the tested escape-vector repair and its height gap]]. The full P5 count and fixed-source H2 supplier remain separate obligations.

**How to verify.** Read the argument and run [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/arithmetic_precision/evidence/_index|the deterministic exact checks at their declared finite scope]].
