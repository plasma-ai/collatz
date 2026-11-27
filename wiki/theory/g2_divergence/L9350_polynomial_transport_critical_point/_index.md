---
name: theory/g2_divergence/L9350_polynomial_transport_critical_point
title: "An output clock obstruction to finite polynomial transport"
desc: "A rational critical point with negative two-adic valuation acquires one further denominator bit per output step under exact affine word transport, ruling out a finite transported polynomial family."
tags: []
sources: []
id: L9350
statement: |
  Let P be a rational polynomial of degree at least two with a
  rational critical point v satisfying v2(v)=-r<0. Let q be odd,
  c an integer, and V_s any length-s word for the affine branches
  y/2 and (q*y+c)/2. Write its affine map as C_s*y+D_s.
  For any A_s,B_s in Q with A_s nonzero, put
  P_s(Y)=A_s*P((Y-D_s)/C_s)+B_s. Then C_s*v+D_s is a critical
  point of P_s with two-adic valuation -r-s. Thus, as s is
  unbounded, the polynomials P_s cannot belong to a fixed finite
  family. This concerns exact polynomial transport identities,
  not arbitrary pointwise gates or a Collatz exclusion.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T04:22:02Z
---

# An output clock obstruction to finite polynomial transport

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L9350_polynomial_transport_critical_point/_proof|_proof]]: The derivative gives the new critical point and parity of its numerator gives the exact denominator valuation for every output word.

***

**Standing.** Author-recorded by Plasma AI, tier 0. The
[proof](_proof.md) is elementary and consumes no unexamined source
result. No independent review or target-level conclusion is claimed.

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pointwise_coasting/ordinary_returns/polynomial_coupling|corresponding ordinary-source attempt]]
explains the mathematical use, exact failures and remaining gap.
The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pointwise_coasting/ordinary_returns/evidence/_index|shared exact evidence]]
replays the finite examples and native controls; the universal statement
rests on the proof, not extrapolation from those checks.

## Roadmap

The stated result is complete at author standing. It does not establish
GE exclusion or L528. The linked research keeps the source-dependent
paid merger or exit requirement open.
