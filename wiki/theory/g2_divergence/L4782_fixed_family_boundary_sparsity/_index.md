---
name: theory/g2_divergence/L4782_fixed_family_boundary_sparsity
title: "Fixed-family sparsity of long P5 futures"
desc: "A fixed affine family of powers has sublinear many linearly long futures; constants depend on the full family and do not provide pointwise exclusion."
tags: []
sources: []
id: L4782
statement: |
  Fix positive integers A,Q,o, an integer B and a real lambda>0.
  Let z_n=(A*3^(o*n)+B)/Q for positive integers n, retaining only
  positive ordinary integral values. Let fut_D(z) be the supremum
  of times T=sum(d+1) of literal prefixes under
  f_d(z)=(3^d*z+2^d)/2^(d+1) with all departures and endpoints
  in D={z>=4:v_2(z) in {2,3}}; set it to zero outside D.
  If theta>1 satisfies theta^4=theta+1 and s=log_2(theta)<1, then
  #{n<=X:fut_D(z_n)>=lambda*n}=O_(A,B,Q,o,lambda)(X^s).
  In particular, the scales b=floor(log_2 z_n) having
  fut_D(z_n)>=b+1 occupy O_(A,B,Q,o)(M^s) values b<=M.
  A fixed finite union of these families has zero-density
  full-hit scales. No uniformity over growing families or
  pointwise exclusion of an exceptional parameter is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T04:10:00Z
updated: 2026-10-28T04:27:54Z
---

# Fixed-family sparsity of long P5 futures

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4782_fixed_family_boundary_sparsity/_proof|_proof]]: Word entropy below one combines with an exact two-adic fibre period; dyadic parameter blocks give the fixed-family sparsity exponent.

***

**Standing.** Elementary author-recorded proof, tier 0.
This extends the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/terminal_bank/exact_power_gap|recorded exact-power counting argument]]
to a fixed affine family, with the coefficient valuations charged.

## Roadmap

The fixed-family count is proved; its constants depend on A,B,Q,o.
It neither excludes an individual infinite future nor bounds a
growing list of periods. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/count_scope|count consumer still needs a full-joint estimate outside these exceptional families]].
The W6 pointwise route therefore remains a separate live supplier.

## How to verify

Read the [proof](_proof.md) and run the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/evidence/_index|guarded-cylinder and periodic-fibre checks]].
Finite enumeration checks the cylinder implementation, not an
asymptotic distribution theorem.
