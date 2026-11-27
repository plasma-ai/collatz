---
name: theory/g2_divergence/L4557_separated_pole_gap_transport
title: "Separated pole gaps transfer shallow returns"
desc: "Exact affine transport with separated pole gaps gives H2 preservation without slope bounds, including finite windows with changing gap scales."
tags: []
sources: []
id: L4557
statement: |
  Let x_t,y_t be positive integer shortcut 3x+1 orbits and let
  y_t=a_t*x_t+b_t, a_t>0, be exact successive branch identities. Put
  delta_t=b_t+1-a_t and assume delta_t lies in [-M,-e] union {0} union
  [e,M] for fixed M>=e>0. Choose positive h,r,k with (5/4)^h*e>M,
  (3/2)^r*e>M and 3^k*e>6M, and set B=h+k+(k+1)*r+r+2.
  For d_t=v2(x_t+1) and D_t=max_(s>=0)(3*d_(t+s)-2*s), one has
  d_y(t)<=d_x(t+B)+2B and D_y(t)<=D_x(t+B)+6B; hence H2 transfers
  from x to y. Locally, if x is pd at t with depth at most V and
  the same identities and strip hold through N paired steps from
  x_t,y_r, where (y_r+1)^3*27^H<=32^H and
  N>=H+V+floor(2*(H+B)/3)+2B+1, then D_y(r)<=3V+8B.
  Cofinal such windows with uniformly bounded M/e therefore transfer H2.
  Write P_x(t)=3^O_x(t)/2^t and P_y(r)=3^O_y(r)/2^r for the full
  original multipliers. If (x_t+1)/P_x(t) is bounded, the starting gaps are at
  most 2-eta for some eta>0, and log^+(a*P_x(t)/P_y(r))=o(r) at
  those cofinal windows, then y diverges. Slopes and absolute gap scales
  need not be bounded; no reset is allowed inside a window. No source
  supplier or unconditioned conclusion about divergent orbits is asserted.
status: proved
tier: 0
depends_on: ["L4506"]
created: 2026-10-26T21:05:28Z
updated: 2026-10-26T21:07:55Z
---

# Separated pole gaps transfer shallow returns

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4557_separated_pole_gap_transport/_proof|_proof]]: Exact argument and scope of L4557.

***

**Standing.** Author-recorded proof, tier 0, by Plasma AI. No independent
examination or Lean warrant is asserted. The precise statement is in the
frontmatter and its [proof](_proof.md) retains the hypotheses and controls.

**Role.** The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/excursion_transport/companions/_index|companion and reset sketch]] explains which
transport link this supplies and why original-source coverage remains open.

**Dependency role.**
[[theory/g2_divergence/L4506_depth_envelope_h2_transfer/_index|L4506 converts cofinal bounded depth-envelope values into H2]].
Bounded input completion remains an explicit hypothesis of the divergence
corollary, separate from the unconditional depth comparisons.

## How to verify

Read the proof and the [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/excursion_transport/companions/evidence/_index|finite evidence scope]].
From the repository root, run:

~~~sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/excursion_transport/companions/evidence/main.py
~~~

The written argument proves the universal statement; the executable checks
exact identities, specified finite inputs and the separately scoped controls.
No numerical extrapolation or infinite integer realization is inferred.

## Roadmap

The stated result is complete at author standing. Its use toward L528 still
requires the original-source supplier in the linked sketch.
