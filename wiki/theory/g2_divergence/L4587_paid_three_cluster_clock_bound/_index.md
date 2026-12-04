---
name: theory/g2_divergence/L4587_paid_three_cluster_clock_bound
title: "Paid actual-clock bounds for three near-return clusters"
desc: "A complete two-torus digit law and paid quadratic drift give all-offset six-digit bounds for three short clusters."
tags: []
sources: []
id: L4587
statement: |
  Let rho=log_3(2) and c_6(t) be the parities of the first six
  ternary digits of frac(t). Let ell>=0 and d>ell be integers, and
  let A0,A1,A2 be nonempty subsets of {0,...,ell}, with 0 in A0.
  Put S=A0 union (d+A1) union (2d+A2), r=|S| and L=3*2^ell.
  For an integer k suppose delta=3^k/2^d-1>0 and
  delta(J1+J2)<=1/1000, where Jj=2184 L |Aj| for j=1,2.
  Set V=ceil(20/delta), U=LV and
  beta=(7/9)^6+1/20+45/1000=33627179/106288200<1/3.
  On every open clock sector in 0<theta<1, the function
  g_theta(u)=1_{XOR_(s in S)c_6(3^ceil(s rho-theta)u/2^s)=0}
  has average at most beta on every real interval of length U.
  For H>=20rU, the Lebesgue measure in theta in [0,1] of
  XOR_(s in S)c_6(H*3^frac(theta-s rho))=0 is below 2/5.
  No arbitrary-support coverage or original-source supplier is asserted.
status: proved
tier: 0
depends_on: [L9433, L4582]
created: 2026-10-28T17:42:27Z
updated: 2026-10-28T17:44:48Z
---

# Paid actual-clock bounds for three near-return clusters

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4587_paid_three_cluster_clock_bound/_proof|_proof]]: A complete two-torus digit law and paid quadratic drift give all-offset six-digit bounds for three short clusters.

***

**Standing.** Author-recorded proof, tier 0. No independent review or
Lean warrant is asserted. The [proof](_proof.md) has exactly the stated scope.

**Dependency roles.**
[[theory/g2_divergence/L9433_ternary_refinement_character_law/_index|L9433 supplies the native lowest-group digit identities]].
[[theory/g2_divergence/L4582_finite_fourier_phase_occupancy_criterion/_index|L4582 supplies the logarithmic phase conversion]],
charged here by the number of selected-row sectors.
The theorem extends the geometry of
[[theory/g2_divergence/L4583_paid_two_cluster_clock_bound/_index|the two-cluster bound]]
but retains an explicit cluster-width and near-return price.

**How to verify.** Read the proof and run from the repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/quantitative_banks/coherent_occupancy/actual_carriers/evidence/main.py
```

The exact finite checks and their limits are described in
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/quantitative_banks/coherent_occupancy/actual_carriers/_index|the evidence account]].
The universal statement is the written argument, not extrapolation from these tests.

## Roadmap

The displayed statement is proved at author standing; nothing in it is open. Arbitrary-support coverage and the original-source supplier remain open in the linked account.
