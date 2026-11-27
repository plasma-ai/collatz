---
name: theory/g2_divergence/pole_excursions/L4610_cycle_inverse_payment_bound
title: Exact cycle inverse payment has a fixed-budget length bound
desc: Exact cycle inverse payment has a fixed-budget length bound.
tags: []
sources: []
id: L4610
statement: 'Let an ordinary positive input with prefix B follow U^k from x0=T^36(n),

  where U=11110111000, and let x_k=T^(11k)(x0) have depth at least four.

  For j=floor(7k/2), the integer

  m_k=-10+(9/16)*3^(7k-2j)*2^(3j-11k)*(x0+17), when positive, follows

  V^j with V=011 and reaches y_k=9(x_k+1)/16-1.

  Its exact normalized budget is

  K_(m_k)(3j)=C_k*K_n(36+11k), where

  C_k=(9/16)*(3^23/2^36)*2^(-floor(k/2)), multiplied by 3/4 for odd k.

  On the other hand, any positive ordinary source following V^j with

  K_m(3j)<=B0 satisfies 2^(3j)<=B0+9 and

  T^(3j)(m)+10<=(B0+9)^(log(9)/log(8)).

  Pure V repetitions cannot give unbounded output clocks or endpoints

  under a fixed completion cap.'
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:38:47Z
updated: 2026-10-27T00:38:47Z
---

# Exact cycle inverse payment has a fixed-budget length bound

[[theory/g2_divergence/pole_excursions/_index|..]]

[[theory/g2_divergence/pole_excursions/L4610_cycle_inverse_payment_bound/_proof|_proof]]: Exact argument and scope of L4610.

***

**Statement.** Let an ordinary positive input with prefix B follow U^k from x0=T^36(n),
where U=11110111000, and let x_k=T^(11k)(x0) have depth at least four.
For j=floor(7k/2), the integer
m_k=-10+(9/16)*3^(7k-2j)*2^(3j-11k)*(x0+17), when positive, follows
V^j with V=011 and reaches y_k=9(x_k+1)/16-1.
Its exact normalized budget is
K_(m_k)(3j)=C_k*K_n(36+11k), where
C_k=(9/16)*(3^23/2^36)*2^(-floor(k/2)), multiplied by 3/4 for odd k.
On the other hand, any positive ordinary source following V^j with
K_m(3j)<=B0 satisfies 2^(3j)<=B0+9 and
T^(3j)(m)+10<=(B0+9)^(log(9)/log(8)).
Pure V repetitions cannot give unbounded output clocks or endpoints
under a fixed completion cap.

**Standing.** Author-recorded proof, tier 0, by Plasma AI. No
independent verification or Lean warrant is claimed. The
[argument](_proof.md) gives the hypotheses, proof and limitations.

**Role.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/source_conditioned/_index|The source-conditioned selection sketch]]
states the actual-source coverage gap that remains toward L528.

## Roadmap

The stated proposition is complete at author standing. It does not
supply cofinal certificates on an arbitrary divergent H2 source.

## How to verify

Read the argument. The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/source_conditioned/evidence/_index|shared evidence page]]
states the finite checks and their limitations.
