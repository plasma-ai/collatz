---
name: theory/g2_divergence/L4919_exact_primitive_fixed_precision_optimizer
title: Exact l1 optimizer at a fixed primitive dyadic precision
desc: |
  Exact l1 optimizer at a fixed primitive dyadic precision.
tags: []
sources: []
id: L4919
statement: |
  Fix an integer y>1 and N>v2(y). Among primitive integer pairs with odd
  leading coefficient and evaluation of exact dyadic valuation N at y,
  orient the evaluation positively and write (a,2^N d-ya), with a odd,
  d positive odd and gcd(a,d)=1. For each d its minimum l1 norm is
  attained by one of the admissible odd a bracketing 2^N d/y.
  A feasible quality q0 at d=1 bounds every maximizing d by
  floor(y/q0), since Q<=y/d. Hence a finite exact scan computes the
  global optimum in this fixed-precision class. The five retained
  coefficient vectors at (y,N)=(656270,33),(655360910,60),
  (41943098254,66),(655360910,43),(4194362254,42) attain the
  respective exact qualities 2^33/29651,2^60/2206396627,
  2^66/5749739731,2^43/3411845,2^42/619699. No minimum original
  price or optimum over all precisions is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T01:25:00Z
---

# Exact l1 optimizer at a fixed primitive dyadic precision

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4919_exact_primitive_fixed_precision_optimizer/_proof|_proof]]: Complete author argument with explicit scope, original prices and finite controls.

***

**Standing.** Author-recorded proof, tier 0. No independent examination
or Lean verification is asserted. The finite evidence does not certify
the universal argument or solve L528.

**How to verify.** Read [[theory/g2_divergence/L4919_exact_primitive_fixed_precision_optimizer/_proof|the complete argument]]
and run [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/unweighted_exit_images/evidence/_index|the declared exact evidence]].
The evidence page states its finite domains, input witnesses, command
and limitations.

**Role.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/unweighted_exit_images/_index|The unweighted exit-image sketch]]
uses this as a local construction or scoped calibration. The original-source
useful-height occurrence step remains open.

## Roadmap

The stated local result is complete at author standing. The surrounding
L528 supplier has no same-source rate proved here; the research sketch
states the remaining joint selection and multiple-return obligations.
