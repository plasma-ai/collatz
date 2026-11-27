---
name: theory/g2_divergence/L10260_two_block_binary_four_zero_sections
title: Paid four-zero sections on every actual binary two-block segment
desc: |
  Paid four-zero sections on every actual binary two-block segment.
tags: []
sources: []
id: L10260
statement: |
  Fix one positive ordinary shifted source z=n+1 and an actual anchor T
  whose next fourteen parity bits are two blocks from {1101110,1110110},
  with 1 denoting odd n. Write their initial E-run lengths e0,e1 in {2,3},
  where E(z)=3z/2 and C(z)=(z+1)/2. Set k=T+6 if e0=e1, and
  k=T+7+e1 otherwise, and f=k+3. There are explicitly constructed
  integer rows v,d on offsets 0 through 11, with odd and even coefficient
  sums respectively, both vanishing at delays 0 through 3. With
  R=F4(v), Delta=F4(d), H=R(z)/2^f and M=Delta(z)/2^f, H is even,
  M is odd, Delta_A is even, and J=R_A*M-Delta_A*H is odd and nonzero.
  For every primitive original target (p,q), p odd, p*z+q=2^f*h!=0,
  the row (M*p-Delta_A*h)*v+(R_A*h-H*p)*d has four genuine zeros and
  first nonzero output J*(p,q). Its complete output content is |J|;
  its row gcd rho is odd and divides J, and its reduced price is its
  whole coefficient l1 norm divided by rho. The explicit seed and circuit
  price bound is given in the proof. This sufficient precision floor
  f<=T+13 is not asserted to be a minimum over all rows.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T20:50:19Z
---

# Paid four-zero sections on every actual binary two-block segment

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L10260_two_block_binary_four_zero_sections/_proof|_proof]]: Explicit original coordinates, complete content and coefficient prices, with the precise applicability limits.

***

**Standing.** Author-recorded complete argument, tier 0. No independent
examination or formal verification is asserted. This is not an exclusion
of any infinite positive ordinary orbit.

Read [[theory/g2_divergence/L10260_two_block_binary_four_zero_sections/_proof|the complete argument]] and run
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/source_clock_selection/paid_selection/evidence/_index|the exact fixed-source evidence]].



**Role.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/source_clock_selection/paid_selection/_index|The whole source-selection sketch]] distinguishes
availability and full payment from the unresolved cofinal useful-price rate.

## Roadmap

The stated algebraic result is complete at author standing. The linked sketch
retains the source-conditioned rate and arbitrary bounded-depth coverage gaps.
