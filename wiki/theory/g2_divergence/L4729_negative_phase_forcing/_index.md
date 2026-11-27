---
name: theory/g2_divergence/L4729_negative_phase_forcing
title: Negative signed phases spend original-source forcing
desc: A bounded actual carry copying a negative reference orbit has a source-dependent length bound determined by the original multiplier minimum.
tags: []
sources: []
id: L4729
statement: >-
  Let X be a positive odd integer, h>=1 an integer and K a negative
  odd integer with Y=2^h*X+K>0. Let x_r,y_r,z_r be the actual accelerated
  3x+1 histories from X,Y,K, respectively; let L_r and E_r be the
  exponent sums of x and z, and P_r=3^r/2^L_r. If R>=1 and E_R<h,
  the companion y has exponent sum E_r through R and
  y_r=z_r+3^r*2^(h-E_r)*X. With s_r=h+L_r-E_r and
  q_r=y_r/2^s_r-x_r, one has
  q_r=z_r/2^s_r-P_r*sum_(i<r)1/(3P_i).
  If |q_r|<=C for 0<=r<=R, with C>0, then P_r<=3C for
  1<=r<=R and R<=1+9C^2/delta_R, where
  delta_R=min_(0<=r<=R)P_r. If X diverges, delta(X)=inf_(r>=0)P_r
  is positive, and every such phase obeys R<=1+9C^2/delta(X).
status: proved
tier: 0
depends_on: [L4706]
created: 2026-10-28T11:09:00Z
updated: 2026-10-28T11:18:32Z
---

# Negative signed phases spend original-source forcing

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4729_negative_phase_forcing/_proof|_proof]]: Exact difference transport and positive original forcing bound the length of a copied negative phase.

[[theory/g2_divergence/L4729_negative_phase_forcing/evidence/_index|evidence/]]: Full finite spike grids, signed reference classifications, ordinary-source boundary witnesses and negative-phase forcing checks.

***

**Standing.** Complete author-recorded proof, tier 0. No independent
verification or solution of L528 is asserted. The bound controls one
phase at one ordinary source; it does not control successive phase
entries or construct a persistent companion.

The accelerated map sends an odd integer z to
(3z+1)/2^v2(3z+1), also for negative z. Exponent sums start at zero.
The negative reference history and the positive companion are different
ordinary integer histories. The reference precision is h-E_r, whereas
the pair's scale is h+L_r-E_r.

The finite identities and bound are proved in [_proof.md](_proof.md).
Only the final divergent-source corollary consumes
[[theory/g2_divergence/L4706_drop_charged_occupancy/_index|L4706's conclusion that the actual multiplier tends to infinity]].
The [[theory/g2_divergence/L4729_negative_phase_forcing/evidence/_index|local exact evidence]] tests the
identities, source-dependent exits, ordinary positive fixtures and both
control maps. It does not turn finite reference classifications into
universal signed-orbit assertions.

## Roadmap

The stated phase bound is complete. The
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/source_phase/signed_transport/phases|phase return analysis]] retains the open amortized
comparison needed for unbounded-scale H2 transfer and the separate
ordinary-source occurrence obligation.
