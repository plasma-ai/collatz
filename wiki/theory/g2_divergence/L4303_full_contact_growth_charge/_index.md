---
name: theory/g2_divergence/L4303_full_contact_growth_charge
title: The integer growth cost of full three-adic contact
desc: |
  Complete arithmetic content of a nonzero return difference forces a quantitative growth and gap cost on one integer history.
tags: []
sources: []
id: L4303
statement: |
  On one positive integer shifted 3x+1 orbit z_j=x_j+1, let t<s,
  let the intervening word w contain at least one one, and suppose
  delta=z_s-z_t is nonzero. Write v=v2(delta), g=gcd(3^O_w-2^|w|,E_w),
  and let g*3^c be the complete original-seed raw content. Then
  2^v g*3^c divides delta. With r=O_t, P_t=3^r/2^t and C_t=E_t/3^r,
  abs(delta)/z_t >= 2^(t+v)g*3^(c-r)/(z_0+C_t).
  If C_t<=C_* and c=r and 2^t>z_0+C_*, then delta>0 and
  (3/2)^(s-t) >= z_s/z_t >= 1+2^(t+v)g/(z_0+C_t).
  A divergent positive orbit has such a finite uniform C_* under L683.
  No upper bound on s-t or occurrence of full-content contacts is asserted.
status: proved
tier: 0
depends_on: [L4000, L683]
created: 2026-10-26T11:47:25Z
updated: 2026-10-26T11:47:25Z
---

# The integer growth cost of full three-adic contact

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4303_full_contact_growth_charge/_proof|_proof]]: Author-recorded proof of L4303, including its hypotheses and scope.

***

**Standing.** Author-recorded proof, tier 0. No independent review or Lean warrant is claimed. L528 remains open.

This charges an actual arithmetic contact to actual relative growth.
H2 allows unrestricted gaps, so this lower bound on the gap does not close
the occurrence step.

**Dependency roles.**

- [[theory/g2_divergence/L4000_complete_seed_pullback/_index|L4000 supplies the odd complete content of the return pair]].
- [[theory/spine_potential/L683_garcia_tal_floor/_index|L683 supplies reciprocal summability on a divergent positive orbit]], used only to obtain a uniform bound on $C_t$. Its current tier is zero; that dependency is not promoted here.

The [proof](_proof.md) gives the complete argument. The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/evidence/_index|shared exact evidence]] tests the specified finite cases and controls; it does not certify an infinite conclusion by sampling.

## Roadmap

The stated proposition is closed at author standing. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/_index|The remaining occurrence problem]] concerns one fixed positive integer history.
