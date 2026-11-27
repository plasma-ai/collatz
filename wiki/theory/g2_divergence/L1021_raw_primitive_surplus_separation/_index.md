---
name: theory/g2_divergence/L1021_raw_primitive_surplus_separation
title: Bounded raw surplus and unbounded primitive surplus on one tape
desc: |
  A hierarchical class of formal P5 tapes separates all raw periodic
  certificates from explicit odd-content-reduced certificates on each
  individual tape, including tapes of positive factor entropy.
tags: []
sources: []
id: L1021
statement: |
  There exists an infinite binary macro word epsilon, encoded by
  0 -> depths 23 and 1 -> depths 32 with one even shortcut step
  after each odd run, with the following properties. Set k_m=512^m.
  For every m>=1 its first 2k_m macro symbols are u_m bar(u_m).
  For every parity preperiod length a>=0 and period length p>=1,
  let M(a,p) be the first mismatch with the periodic continuation
  determined by those actual prefix v and period u bits. Write
  2^a z'=3^(O_v)z+E_v and 2^p z'=3^(O_u)z+E_u for their
  transformed affine maps, and Delta=3^(O_u)-2^p. Its raw z-seed
  form has A=3^(O_v)Delta and B=Delta E_v+2^a E_u.
  Let h_raw be either |A|+|B| or |A|+|A+B|, the raw heights
  in z=x+1 or x coordinates respectively. Then
  M(a,p)-log_2(h_raw)<1895-(a+p)/40 for all a,p.
  Nevertheless the odd-content-reduced forms of L1020 at the
  original start have precision at least 14k_m and height below
  2^(8k_m+10), hence unbounded primitive surplus. The word may be
  chosen with parity factor entropy 1/7 bit per shortcut symbol
  and depth factor entropy 1/2 bit per depth symbol. It is a formal
  H2 tape with uniform exponential growth and real deposit-series
  convergence, but has no positive integer realizer.
status: proved
tier: 0
depends_on: [L1019, L1020]
created: 2026-10-25T00:50:00Z
updated: 2026-10-25T00:55:46Z
---

# Bounded raw surplus and unbounded primitive surplus on one tape

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L1021_raw_primitive_surplus_separation/_proof|_proof]]: A sparse hierarchy of complementary copies admits a uniform contact bound while forcing large explicit odd cancellation.

***

**Standing.** Author-recorded proof by Plasma AI, tier 0. This is a
separation between certificate families on a specified formal class,
not a positive divergent orbit or a solution of L528.

**Dependency roles.**
[[theory/g2_divergence/L1019_original_seed_periodic_certificates/_index|L1019 identifies exact mismatch precision and odd primitive content]];
[[theory/g2_divergence/L1020_complementary_return_certificates/_index|L1020 supplies the explicit reduced forms at the same original seed]].

The [proof](_proof.md) constructs a probability space of hierarchical
words. A positive-measure subset satisfies the raw bound, while every
word in that space has the stated growing reduced surplus. Probability
is used to construct formal words; ordinary integer nonvanishing is
what excludes their realization.

## Roadmap

The pointwise separation is proved. It refutes the implication that
bounded raw periodic surplus forces bounded primitive periodic
surplus, even for a single formal H2 tape. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/content_arithmetic/_index|whole-target argument still needs an arithmetic coverage theorem]].

**How to verify.** Read the [proof](_proof.md). The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/content_arithmetic/evidence/_index|finite checks test complementary coefficients and the signed graph rank estimate]].
The infinite construction and countable union bound are analytic.
