---
name: theory/g1_tower/L11119_short_ratio_chains
desc: Three consecutive equal short-lag frozen-coordinate ratios force an integer state repetition; finite rational realizers locate the integrality step.
tags: []
sources: []
id: L11119
statement: |
  For a positive shortcut 3x+1 orbit, let e_i be its successive even
  input times, z_i=x_(e_i)+1, o_t the prior odd count and
  Y_i=2^(e_i)z_i/3^(o_(e_i)). For ell in {1,2,3,4,5}, equality
  of the three consecutive ratios Y_(i+ell)/Y_i,
  Y_(i+2ell)/Y_(i+ell), Y_(i+3ell)/Y_(i+2ell) implies
  z_(i+ell)=z_i. Lag two can repeat twice: source 97 realizes
  64/63 twice consecutively. For any fixed ell and ratio r, a distinct
  integer orbit realizes at most binomial(v2(r)-1,ell-1) such windows.
  On a divergent native orbit, write complete heads as (h_j,v_j),
  Q_j=(2/3)^h_j v_j. All sufficiently late quadratic relations
  Q_i Q_j=Q_k Q_l balance i+j=k+l and
  h_(i+1)+h_(j+1)=h_(k+1)+h_(l+1). At a complete-head cut N,
  let Z_N=sum_(t<N)s^t chi(x_t+1), A=1-s chi(3/2), and let
  m=s^L chi(q), L>0, be a ratio of two residual tail terms.
  If its common lag on the sufficiently late matched heads is at most
  five, then for every complex alpha the complete energy of
  A(1-alpha m) is at least 5J/9-O_n(1), with J complete heads.
  The constant is uniform in m, alpha and the cut. No bound for
  arbitrary polynomials in m, disconnected repetitions or growing lags
  is asserted.
status: proved
tier: 0
depends_on: [L3752, L3756]
created: 2026-10-29T01:30:58Z
updated: 2026-10-29T01:36:20Z
---

# theory/g1_tower/L11119_short_ratio_chains

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L11119_short_ratio_chains/_proof|_proof]]: The frozen head clock, exact word decoding and an exhaustive bounded short-lag calculation give an integer chain obstruction and its precise binomial consequence.

***

Author-recorded, tier zero. The [proof](_proof.md) gives the exact
positive toll formula and a finite exhaustive reduction for short lags.
[[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/circuit_prices/evidence/_index|the complete exact evidence]] enumerates every word admitted by that reduction, checks all
candidate geometric progressions with rational arithmetic, and tests
ordinary integrality. Its three nonintegral lag-four candidates really are
positive rational shortcut windows; they are not integer counterexamples.

**Dependency roles.**
[[theory/g1_tower/L3752_shifted_character_consumer/_index|L3752 supplies the complete head and tail residual]].
[[theory/g1_tower/L3756_frozen_shifted_limit/_index|L3756 supplies the finite native frozen limit used only in the divergent-tail conclusions]].
The finite-lag integer exclusion itself needs no divergent-orbit hypothesis.

## Roadmap

The declared short-lag statement is complete. [[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/circuit_prices/_index|the cumulative source-price problem]] still needs
control of disconnected repetitions and joint signed effects at growing lags.
The lower bound excludes only the stated binomial correction class; it does
not exclude the growing covariance construction of L11120.
