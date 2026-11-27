---
name: theory/g2_divergence/L9441_equal_mass_source_factor_cost
title: "Sharp equal-mass cost of a rational source factor"
desc: "A nonzero integral polynomial with roots 1 and P/Q has positive coefficient mass at least P+Q, sharply."
tags: []
sources: []
id: L9441
statement: |
  Let P>Q>=2 be coprime integers. If a nonzero polynomial gamma
  in Z[X] satisfies gamma(1)=gamma(P/Q)=0, then its positive
  coefficient mass k=sum_i max(gamma_i,0), equal to its negative
  coefficient mass, is at least P+Q. Equality is attained by
  gamma=(QX-P)(X-1). In particular the threshold is 371 at
  (P,Q)=(243,128).
status: proved
tier: 0
depends_on: []
created: 2026-10-28T06:16:58Z
updated: 2026-10-28T06:34:56Z
---

# Sharp equal-mass cost of a rational source factor

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L9441_equal_mass_source_factor_cost/_proof|_proof]]: A nonzero integral polynomial with roots 1 and P/Q has positive coefficient mass at least P+Q, sharply.

***

**Standing.** Author-recorded proof, tier 0. No independent review or proof
of L528 is asserted.

Let P>Q>=2 be coprime integers. If a nonzero polynomial gamma
in Z[X] satisfies gamma(1)=gamma(P/Q)=0, then its positive
coefficient mass k=sum_i max(gamma_i,0), equal to its negative
coefficient mass, is at least P+Q. Equality is attained by
gamma=(QX-P)(X-1). In particular the threshold is 371 at
(P,Q)=(243,128).

The [proof](_proof.md) gives the argument. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/integer_defects/_index|integer-defect route]] explains its role and remaining
selection gap. The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/integer_defects/evidence/_index|evidence owner]] replays the
finite original-source witnesses and exact arithmetic. From the repository
root run
`uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/integer_defects/evidence/main.py`.
These checks do not certify the infinite deductions.

## Roadmap

The sharp bound is complete at author standing. It does not settle propagation in the interval 128<=k<371 or a growing-budget supplier.
