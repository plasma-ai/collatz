---
name: theory/g2_divergence/L4812_coherent_source_schur_bound
title: "Uniform coherent mixed-correlation bound for one original source"
desc: "The open arithmetic supplier asks the full inverse Gram block to cancel the diagonal energy along unbounded cuts of each actual H2 history."
tags: []
sources: []
id: L4812
statement: |
  For every positive integer n and integer V>=0 such that the shortcut
  3x+1 history x_t=T^t(n) has cofinally many full pd times of depth at most V,
  there exist C(n,V)<infinity and unbounded integer cuts N_j such that,
  for the coherent shallow-lag supports and exact Gram matrices of L4807,
  b_N_j,r=1-(G_N_j,r^(-1))_00<=C(n,V)*2^(-r) for every integer r>=0.
  Equivalently, partition G=(1+lambda*N,lambda*v^T;lambda*v,D) at its
  zero-frequency coordinate, with lambda=4^(-r). At every scale where
  epsilon=C(n,V)*2^(-r)<1, require
  lambda^2*v^T*D^(-1)*v>=lambda*N-epsilon/(1-epsilon),
  interpreting the term as zero when the complementary block is empty.
status: open
depends_on: [L4807]
created: 2026-10-27T11:50:00Z
updated: 2026-10-27T14:29:14Z
---

# Uniform coherent mixed-correlation bound for one original source

[[theory/g2_divergence/_index|..]]

***

**Standing.** Open. No proof, refutation, verification tier or weaker-keystone classification is claimed.

The [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/source_phase_filters|source-phase filter argument]] explains how this proposition enters the logarithmic mass supplier and identifies the remaining arithmetic gap. It does not settle L528.

The [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/evidence/_index|shared evidence]] recomputes the finite witnesses and exact certificates; finite checks do not prove the uniform or asymptotic assertions.

## Roadmap

The [[theory/g2_divergence/L4817_retained_bank_mass_supplier/_index|retained-bank supplier L4817]]
instead asks for a bounded complete scale sum, without requiring the
pointwise exponential envelope here. Both formulations remain open; their
bounded-history converses make each equivalent to L528 on the actual H2
class relative to the retained consumer. Neither is a weaker keystone.

Prove the stated Schur-complement bound from exact ternary forcing and all full shallow-pd restrictions of the same original history. The linked argument specifies the tests, failures and next arithmetic step.
