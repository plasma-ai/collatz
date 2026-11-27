---
name: theory/g2_divergence/L10271_fullpd_conductor_price_barrier
title: Full-pd conductor collapse without logarithmic price gain
desc: |
  Depth-one full-pd sources with finite original floors, maximal return conductors and bounded price improvement despite unbounded scalar collapse.
tags: []
sources: []
id: L10271
statement: |
  For every odd K>=3 the explicit CRT source in the proof has a genuine
  full-pd depth-one cut T=2K-1, first return N=3K, and z_t>=z for
  0<=t<=N+1. Its compressed full-return conductor is g=2^K-1, so no
  bound depending only on current full-pd depth controls that conductor,
  even with this finite original floor. For the same original coordinate
  ray (1,0), its least scalar falls from m(4v-1) to mg at the return,
  with ratio (4v-1)/g tending to infinity. Nevertheless the exact earliest
  normalized endpoint and column prices both tend to 5/2, and the full
  return odd-scalar price infima both tend to 2. Their improvement ratios
  therefore tend to 5/4. No uniform positive logarithmic credit in the
  conductor collapse, with an additive error depending only on depth,
  can lower-bound this price improvement. Constants depending on the
  fixed source, global floor constraints, DIV and cofinal one-source laws
  are not refuted by this family of distinct finite sources.
status: proved
tier: 0
depends_on: [L10268, L10269]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T02:29:51Z
---

# Full-pd conductor collapse without logarithmic price gain

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L10271_fullpd_conductor_price_barrier/_proof|_proof]]: Complete author proof with original-source accounting and explicit controls.

***

**Standing.** Complete author argument, tier 0. No independent examination or
formal verification is asserted. No divergent positive orbit is excluded.

Read [[theory/g2_divergence/L10271_fullpd_conductor_price_barrier/_proof|the proof with all normalizations and scope limits]].
The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/source_clock_selection/paid_selection/source_price_transport/signed_price_bodies/evidence/_index|finite evidence reconstructs the stated original rows and controls]].

**Role.** The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/source_clock_selection/paid_selection/source_price_transport/signed_price_bodies/_index|signed-price-body sketch separates representation and payment from the open source-dependent cofinal supplier]].

**Dependency roles.** [[theory/g2_divergence/L10268_earliest_odd_root_image/_index|L10268 supplies the complete odd-root image and scalar formulas]]; [[theory/g2_divergence/L10269_changing_paid_tail_envelope/_index|L10269 supplies the all-column paid lower bound]].

## Roadmap

The local statement is proved at author standing. The linked sketch states
the exact remaining implication toward L528; it is not a consequence of this
claim's finite tests.
