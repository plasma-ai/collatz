---
name: theory/g2_divergence/L780_primitive_seed_hankel_forms
title: Primitive seed-Hankel forms and their height criterion
desc: |
  L780: a bordered integer determinant gives primitive linear forms in
  a fixed actual anchor, with an exact valuation and unbounded
  nonvanishing. A source-only primitive-height condition would exclude
  the realizer; that height condition remains unproved.
tags: []
sources: []
id: L780
statement: |
  Let eta have a literal positive integer 222/322 realization Z_j,
  with the actual individual-depth convention, and put
  S_j=sum_{i<j}eta_i, b_j=(2/3)^{S_j}, x=512/729 and
  g_j=128 b_j Z_j. For s>=1 put D_s=3^{S_{2s-2}} and
  mu_s=min_{pi in Sym(s)}sum_{i=0}^{s-1}S_{i+pi(i)+1}.
  Define the s by s integer matrix M_s(z) by
  M[0,0]=128 D_s z, M[0,j]=217 D_s b_j for j>=1,
  M[i,0]=217*512 D_s b_i for i>=1, and
  M[i,j]=217 D_s(512 b_{i+j}-729 b_{i+j-1}) for i,j>=1.
  Write det M_s(z)=alpha_s z+beta_s. Whenever these coefficients
  are not both zero, set c_s=gcd(alpha_s,beta_s)>0,
  a_s=alpha_s/c_s, b_s'=beta_s/c_s,
  h_s=|a_s|+|b_s'|, and nu_s=18s-9+mu_s-v_2(c_s).
  Then L_s(z)=a_s z+b_s' is primitive integral and
  c_s L_s(Z_0)=512^{s-1}D_s^s det(g_{i+j})_{0<=i,j<s}.
  If L_s(Z_0)!=0, its two-adic valuation is at least nu_s.
  Under the stated positive realization L_s(Z_0)!=0 at unbounded s.
  Consequently the source-only height condition
  nu_s-log_2(h_s)->infinity through all indices with c_s>0
  excludes that realizer. Alternatively it suffices along an unbounded
  sequence on which L_s(Z_0)!=0 as well; unrelated unbounded sequences
  are not combined. Neither height condition is asserted. For an
  individual nonzero form, a_s=0 or |a_s|>1 guarantees nonvanishing
  at every integer z; when |a_s|=1 its only possible integer zero is
  -b_s'/a_s. The construction and valuation need only a literal
  prefix of 2s-1 macros. Unbounded nonvanishing uses the infinite
  positive-realizer hypothesis and L777's aperiodicity/Hankel argument.
status: proved
tier: 0
depends_on: [L777]
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T02:17:38Z
---

# Primitive seed-Hankel forms and their height criterion

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L780_primitive_seed_hankel_forms/_proof|_proof]]: Two determinant-preserving difference operations leave only one
seed-dependent entry. Integer clearing, scalar content removal,
and the literal depth valuations give the complete conditional
fixed-anchor consumer.

***

**Standing.** Author-recorded proof by Plasma AI, tier 0. The
[_proof.md](_proof.md) gives the determinant identity, all integral
clearing and content losses, nonvanishing, and the conditional consumer.
The needed primitive-height estimate remains open. There is no
independent examination or Lean warrant.

**Dependency role.**
[[theory/g2_divergence/L777_uniform_weighted_order_height/_index|L777 proves
that an actual positive source is aperiodic, identifies its seed-Hankel
series, and supplies unbounded nonzero leading Hankel determinants]].
The bordered determinant and primitive scalar normalization are derived
here without an external theorem.

This is a fixed-anchor alternative to selecting a short polynomial
pair. Both scalar coefficients are computed exactly and divided by
their common content. Division loses precisely v_2(c_s) in the
valuation budget. An evaluated content calculation is not an integral
polynomial-pair lift, and no such lift is asserted.

The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/three_adic_separation/seed_hankel_route|seed-Hankel
investigation]] records the attempted height estimate and a finite
failure after complete scalar content removal. The local arbitrary
222/322 exclusion, full P5 and L528 remain open.

**How to verify.** Read the proof and run the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/three_adic_separation/evidence/_index|joint
arithmetic evidence]]. Its small cases compare the bordered determinant
with direct rational Hankel determinants; its larger cases reconstruct
the primitive coefficients and an exact assignment certificate for mu_s.

## Roadmap

The stated implications are complete at author standing. Prove the
primitive-height condition on the actual sources, or prove its alignment
with unbounded nonzero Hankel indices. A failed all-index finite height
bound does not settle that eventual question, and two separate unbounded
sequences are insufficient.
