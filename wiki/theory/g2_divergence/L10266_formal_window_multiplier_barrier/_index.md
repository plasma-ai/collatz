---
name: theory/g2_divergence/L10266_formal_window_multiplier_barrier
title: All-length formal-window multiplier and recurrence-clock barriers
desc: |
  All-length formal-window multiplier and recurrence-clock barriers.
tags: []
sources: []
id: L10266
statement: |
  Let p>=3 be odd, 1<q<p and gcd(p,q)=1. On all formal binary words
  satisfying q s_(i+1)-p s_i=e_(i+1)-e_i, use the full closed error
  intervals I_0=[0,1/p], I_1=[-1/p,0]. For any finite past a and future b
  and any nonzero integer m, multiplication by m/(p^a q^b), retaining
  all local integrality residues and future-conditioned intervals, gives
  a union of torus arcs requiring covering length at least 2/p.
  The minimum is exactly 2/p. For the two larger ratios of L10265 this
  lower bound also holds for multipliers m/((p-q)p^a q^b) with the full
  ordinary cosets retained. For matching two-sided windows the divisibility
  p^a q^b | (s_j-s_i) is exactly the one-sided condition
  q^(a+b) | (s_(j-a)-s_(i-a)) after transport. These are formal-window
  and clock-accounting statements; no one ordinary infinite source is
  asserted to realize all the words or arcs.
status: proved
tier: 0
depends_on: [L10265]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T23:23:26Z
---

# All-length formal-window multiplier and recurrence-clock barriers

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L10266_formal_window_multiplier_barrier/_proof|_proof]]: Complete author argument, original-source accounting and scope limits.

***

**Standing.** Author-recorded complete argument, tier 0. No independent
examination or formal verification is asserted. No infinite positive orbit is
excluded by this result.

Read [[theory/g2_divergence/L10266_formal_window_multiplier_barrier/_proof|the proof with its exact hypotheses]].
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/source_clock_selection/paid_selection/source_price_transport/evidence/_index|The finite executable evidence]] states the
checked domains, witnesses and limitations.

**Role.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/source_clock_selection/paid_selection/source_price_transport/_index|The original-source selection sketch]]
separates representation and complete payment from the open cofinal height
estimate.

## Roadmap

The stated result is complete at author standing. L528 and all three restricted
language exclusions remain open; the source-conditioned implication is marked
in the linked sketch.
