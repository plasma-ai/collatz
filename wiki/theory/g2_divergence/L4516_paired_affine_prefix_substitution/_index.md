---
name: theory/g2_divergence/L4516_paired_affine_prefix_substitution
title: "Full-cylinder paired affine maps substitute a prefix"
desc: "Every positive rational affine identity on a full paired binary cylinder has a fixed prefix substitution; an ordinary contracting source still needs its odd congruence."
tags: []
sources: []
id: L4516
statement: |
  Put z=128/243 and V(e)=9/115-(1/243)*sum_(j>=0)e_j*z^j
  in Q_2, for binary one-sided tapes e. Fix a finite binary word u of
  length k and rational lambda>0,beta. If for every binary tail e
  there is a binary tape H(e) satisfying
  V(H(e))=lambda*V(u e)+beta, then there is one fixed finite binary
  word a, of length j_0, such that H(e)=a e for every e and
  lambda=z^(j_0-k). Hence ordinary paired integer realizers share
  a literal endpoint after the two prefixes. In particular, a fixed
  integer polynomial F, fixed positive odd D and fixed initial integral
  correction giving such an identity on a full cylinder with
  0<F(243/128)/D<1 must have 243^h dividing D for some h>=1.
  No such contracting rule has odd D<243. This statement makes no
  assertion about identities on a non-dense language or tape-dependent slopes.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T22:40:00Z
updated: 2026-10-26T22:50:24Z
---

# Full-cylinder paired affine maps substitute a prefix

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4516_paired_affine_prefix_substitution/_proof|_proof]]: Every positive rational affine identity on a full paired binary cylinder has a fixed prefix substitution; an ordinary contracting source still needs its odd congruence.

***

**Standing.** Author-recorded proof, tier 0. No independent review is asserted.

No density of actual divergent H2 tapes in a paired cylinder is assumed or proved. The theorem leaves non-dense domains, non-affine maps and adaptive choices of slope open.

## Conventions

Concatenation $ue$ means the fixed finite word followed by the infinite
tail. A paired integer realizer is a chain of ordinary integers satisfying
$128v_{j+1}=243v_j-9+e_j$; for a literal shortcut realization its
unnormalized endpoints are $36v_j-5$. A cylinder fixes finitely many
initial binary digits and allows every later binary continuation.

## How to verify

The [proof](_proof.md) gives the exact argument and its scope. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/evidence/_index|shared evidence]] recomputes the associated finite controls;
it does not establish an ordinary divergent input or the missing source supplier.

## Roadmap

The stated result is complete at author standing. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/_index|whole-target descent sketch]] still requires an ordinary output
with the stated source budget and cofinal depth control for arbitrary H2 input.
