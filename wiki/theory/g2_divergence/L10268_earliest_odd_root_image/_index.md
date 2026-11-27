---
name: theory/g2_divergence/L10268_earliest_odd_root_image
title: Earliest odd-root image and complete first-return conductor
desc: |
  Sharp precision floor, least odd scalars, complete coupled return image and signed-quality supremum.
tags: []
sources: []
id: L10268
statement: |
  Fix an ordinary positive shifted source z=n+1 and a positive-depth anchor T.
  Put e=v2(z_T), M=T+e, L=M-1, z_L=2v, m=3a_L, K=v2(3v-1),
  D0=6v-1, D1=4v-1. On the three columns L,M,M+1 every primitive target
  f=(p,-2^nu d-zp), with p odd, d positive odd, gcd(p,d)=1 and nu>=M,
  has an odd initial-root row. For b=gcd(m,p), m0=m/b, p0=p/b its least
  positive scalar is lcm(m0,abs(D0)/gcd(D0,d)) when K=1, and
  m0 abs(D1)/gcd(D1,m0 2^(nu-M)d+v p0) when K>=2. Its unique row has
  coefficient gcd one and actual last column M+1. No odd-scalar such target
  with nu<M is available on any window supported at or after T.
  For K>=2 the complete root-output image on L through N=M+K is
  {(m u,2^M V): u,V integers, V congruent to v u modulo g},
  where g=gcd(D1,2^K-1); before the returning column the modulus is abs(D1).
  The corresponding least scalar is m0 g/gcd(g,m0 2^(nu-M)d+v p0).
  On every earliest bank the supremum of actual signed primitive quality
  2^nu/(abs(p)+abs(-2^nu-zp)) for d=1 is z. These are representation and
  signed-height statements, not cofinal price-improvement statements.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T02:29:51Z
---

# Earliest odd-root image and complete first-return conductor

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L10268_earliest_odd_root_image/_proof|_proof]]: Complete author proof with original-source accounting and explicit controls.

***

**Standing.** Complete author argument, tier 0. No independent examination or
formal verification is asserted. No divergent positive orbit is excluded.

Read [[theory/g2_divergence/L10268_earliest_odd_root_image/_proof|the proof with all normalizations and scope limits]].
The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/source_clock_selection/paid_selection/source_price_transport/signed_price_bodies/evidence/_index|finite evidence reconstructs the stated original rows and controls]].

**Role.** The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/source_clock_selection/paid_selection/source_price_transport/signed_price_bodies/_index|signed-price-body sketch separates representation and payment from the open source-dependent cofinal supplier]].

## Roadmap

The local statement is proved at author standing. The linked sketch states
the exact remaining implication toward L528; it is not a consequence of this
claim's finite tests.
