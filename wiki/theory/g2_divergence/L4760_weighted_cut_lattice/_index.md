---
name: theory/g2_divergence/L4760_weighted_cut_lattice
title: "Weighted actual-cut lattice retaining one original power"
desc: "Explicit dyadic weights give an exact covolume and, with the terminal guard, a full congruence lattice and normalized-pair classification."
tags: []
sources: []
id: L4760
statement: |
  Let w be a nonempty actual word on {2,3} from one ordinary integer
  z_0, with every cut y_i in D. Let T_i,O_i,E_i be its prefix affine data,
  N=T_m, and d_min the least departure depth. Fix positive integers lambda,c,
  an odd integer P and an integer gamma with lambda*z_0=c*P-gamma.
  The integer row lattice generated for 0<=i<=m by
  2^(N-T_i)*(c*3^O_i,lambda*E_i-gamma*3^O_i)
  has covolume c*lambda*2^(N+d_min) and first-coordinate projection c*Z.
  If v_2(y_m)>=d_min, it equals
  {(A,B): c divides A, A*P+B=0 modulo lambda*2^(N+d_min)}.
  Write M=N+d_min+v_2(lambda) and s=v_2(c). After division by the full
  ordinary gcd, its nonzero-coordinate pairs with positive forced precision
  are exactly the primitive odd pairs satisfying A_0*P+B_0=0 modulo 2^nu
  for 1<=nu<=M-s. The precision is nu=M-v_2(gcd(A,B)).
  There is no assertion of a product saving beyond this covolume scale.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T14:50:51Z
updated: 2026-10-27T15:00:49Z
---

# Weighted actual-cut lattice retaining one original power

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4760_weighted_cut_lattice/_proof|_proof]]: The gcd of all two-row minors gives the covolume; equal-index containment and exact gcd removal classify the normalized pairs.

***

**Standing.** Author-recorded proof, tier 0. Exact Hermite, minor-gcd
and weighted Gauss checks support the derivation without independent review.

The [proof](_proof.md) keeps the same P in every actual-cut row, charges
the weights and characterizes the precision lost on removing a gcd.
This weighted metric is distinct from the unweighted endpoint-coordinate
metric of L4750; it does not refute that scoped statement.

## Roadmap

The lattice identities and normalized-pair classification are proved.
The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/boundary_instruments/weighted_saving|power-sensitive product saving CUSP]] is open.
The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/boundary_instruments/nonpower_products|all-precision nonpower certificates]] refute
the version that discards the literal power equation, while leaving
marked, nonlinear and phase-sensitive constructions available.
