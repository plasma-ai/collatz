---
name: theory/g2_divergence/L4917_double_zero_exit_circuit_repair
title: Complete double-zero aggregates and a direction-changing circuit
desc: |
  Complete double-zero aggregates and a direction-changing circuit.
tags: []
sources: []
id: L4917
statement: |
  For the unweighted actual first-return window E^e C^K, e>=1,K>=2,
  put b=3^e,k=e+K,w=1+(bq-1)/2^K, y=2^e q and Rw=(2^K(w-1)+1)/(2^K-1).
  The genuine double-zero rows F_0=s(1,-y), F_1(y)=0 have exactly the
  aggregate parameterization S=2^K ell, ell=(w-1)t-bc,
  s=2(2^K-1)ell+(2w-1)t, with t odd, c=c_k integral and
  S=sum_(j<e)3^j c_j. Every such triple has an integer preimage;
  every row has B>=min(2^K/3^(e-1),Rw*(2w-1)). In the S=0
  slice the root multiplier is rho=(2w-1)t and c=(w-1)t.
  For K>=3 the circuit -2e_(k-3)+3e_(k-2)-e_(k-1) has its
  first two polynomial outputs zero and third output
  (-2b,2^(e+1)-2^k). At the ordinary source y=38, adding -464
  copies to the specified canonical S=0 row gives coefficients
  (0,1392,-1624,240,7), price3263, two evaluated zeros, and
  primitive first nonzero pair (57,-118), with quality2048/175.
  Thus the low-quality conclusions proved for the specified canonical
  row do not extend to its complete initial-polynomial and window class.
status: proved
tier: 0
depends_on: [L4915]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T01:25:00Z
---

# Complete double-zero aggregates and a direction-changing circuit

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4917_double_zero_exit_circuit_repair/_proof|_proof]]: Complete author argument with explicit scope, original prices and finite controls.

***

**Standing.** Author-recorded proof, tier 0. No independent examination
or Lean verification is asserted. The finite evidence does not certify
the universal argument or solve L528.

**How to verify.** Read [[theory/g2_divergence/L4917_double_zero_exit_circuit_repair/_proof|the complete argument]]
and run [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/unweighted_exit_images/evidence/_index|the declared exact evidence]].
The evidence page states its finite domains, input witnesses, command
and limitations.

**Dependency roles.** [[theory/g2_divergence/L4915_unweighted_actual_first_return_images/_index|L4915 supplies the actual return parameters, first-image formulas and full source pullback]].

**Role.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/unweighted_exit_images/_index|The unweighted exit-image sketch]]
uses this as a local construction or scoped calibration. The original-source
useful-height occurrence step remains open.

## Roadmap

The stated local result is complete at author standing. The surrounding
L528 supplier has no same-source rate proved here; the research sketch
states the remaining joint selection and multiple-return obligations.
