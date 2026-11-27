---
name: theory/g2_divergence/L10261_ordinary_head_paid_sections
title: Paid head sections with any permitted number of genuine zeros
desc: |
  Paid head sections with any permitted number of genuine zeros.
tags: []
sources: []
id: L10261
statement: |
  Let z>=2 be one ordinary shifted source, P_T=(a,E), and z_T=2^e*b
  with b odd. Suppose its actual shifted prefix is E^e C E^h, its first
  return has K=1, and 1<=m<=e with h>=m-1. The row c with entries
  c0=1+3^e*b and c_(e+1)=-b has m genuine zeros. The row d=(3,-1)
  at offsets e-m,e-m+1 has m polynomial zeros and delay-m output
  Delta=(2*3^e*a,2*3^e*E-2^(T+e)), of value 2^(T+e)*(2*3^e*b-1).
  For R=Fm(c), H=R(z)/2^(T+e), M=2*3^e*b-1 and
  J=R_A*M-Delta_A*H, J is odd and nonzero. Every primitive original
  target (p,q), p odd, p*z+q=2^(T+e)*u!=0, is represented up to
  the explicit odd scalar J by the delay-m output of the row
  (M*p-Delta_A*u)*c+(R_A*u-H*p)*d. Its whole
  output is J*(p,q). The row has m genuine zeros and price at most
  |M*p-Delta_A*u|*(1+(3^e+1)*b)+4*|R_A*u-H*p| before division
  by its odd row gcd, which divides J.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T20:50:19Z
---

# Paid head sections with any permitted number of genuine zeros

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L10261_ordinary_head_paid_sections/_proof|_proof]]: Explicit original coordinates, complete content and coefficient prices, with the precise applicability limits.

***

**Standing.** Author-recorded complete argument, tier 0. No independent
examination or formal verification is asserted. This is not an exclusion
of any infinite positive ordinary orbit.

Read [[theory/g2_divergence/L10261_ordinary_head_paid_sections/_proof|the complete argument]] and run
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/source_clock_selection/paid_selection/evidence/_index|the exact fixed-source evidence]].



**Role.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/source_clock_selection/paid_selection/_index|The whole source-selection sketch]] distinguishes
availability and full payment from the unresolved cofinal useful-price rate.

## Roadmap

The stated algebraic result is complete at author standing. The linked sketch
retains the source-conditioned rate and arbitrary bounded-depth coverage gaps.
