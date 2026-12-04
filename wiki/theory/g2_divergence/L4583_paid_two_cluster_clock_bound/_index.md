---
name: theory/g2_divergence/L4583_paid_two_cluster_clock_bound
title: "Paid actual-clock bounds for two near-return clusters"
desc: "A uniform all-offset comparison pays the slow beat and yields a six-digit bound for two short clusters of arbitrary size."
tags: []
sources: []
id: L4583
statement: |
  Let rho=log_3(2) and c_6(t) be the parities of the first six
  ternary digits of frac(t). Let ell>=0 and d>ell be integers,
  let A,B be nonempty subsets of {0,...,ell} with 0 in A, and put
  S=A union (d+B), r=|A|+|B|. For an integer k suppose
  delta=3^k/2^d-1>0 and delta J<=1/10, where
  L=3*2^ell and J=2184 L |B|. Set V=ceil(20/delta), U=LV
  and beta=1049/3645. On every open clock sector in 0<theta<1,
  the function g_theta(u)=1_{XOR_(s in S)c_6(3^ceil(s rho-theta)u/2^s)=0}
  has average at most beta<1/3 on every real interval of length U.
  For H>=20rU the Lebesgue measure in theta in [0,1] of
  XOR_(s in S)c_6(H*3^frac(theta-s rho))=0 is below 2/5.
  This permits growing support but assumes the stated two-cluster geometry
  and near-return price; it supplies no original integer certificate.
status: proved
tier: 0
depends_on: [L9433, L4582]
created: 2026-10-28T16:40:00Z
updated: 2026-10-28T16:48:20Z
---

# Paid actual-clock bounds for two near-return clusters

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4583_paid_two_cluster_clock_bound/_proof|_proof]]: A uniform all-offset comparison pays the slow beat and yields a six-digit bound for two short clusters of arbitrary size.

***

**Standing.** Author-recorded proof, tier 0. No independent review or
Lean warrant is asserted. The [proof](_proof.md) has the exact stated scope.

**Dependency roles.**
[[theory/g2_divergence/L9433_ternary_refinement_character_law/_index|L9433 supplies the conditional native-clock digit law]],
used for both signs and every six-code atom.
[[theory/g2_divergence/L4582_finite_fourier_phase_occupancy_criterion/_index|L4582 supplies the logarithmic phase-weight conversion]],
here charged by the number of selected-row sectors.

**Remaining scope.** Arbitrary support need not fit two short clusters at an
affordable price. The selected primitive nonzero source supplier remains open.

**How to verify.** Read the proof and run from the repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/quantitative_banks/coherent_occupancy/actual_carriers/evidence/main.py
```

The finite checks and their arithmetic model are described in
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/quantitative_banks/coherent_occupancy/actual_carriers/_index|the evidence and scope account]].
They do not establish any missing all-support or fixed-source hypothesis.

## Roadmap

The displayed statement is proved at author standing; nothing in it is open. Arbitrary-support coverage and the selected source supplier remain open in the linked account.
