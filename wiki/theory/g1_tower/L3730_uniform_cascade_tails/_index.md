---
name: theory/g1_tower/L3730_uniform_cascade_tails
title: Uniform growing-order tails for the ternary graph cascade
desc: A positive floor for each full conditional product pays every omitted Taylor term, uniformly over finite integer graphs, without supplying the actual cumulative deficit.
tags: []
sources: []
id: L3730
statement: |
  For any finite integer graph F_N=sum_(t<N)s^t u^x_t, N>=1,
  use the ternary weights and deficits of L3727, with terminal scale K.
  Let B_k=1+sum_r m_(k+1,r)^2, where m counts rows in each residue
  modulo 3^(k+1). For 0<eta<=1, choose an integer L>=1 with
  2^L>=K/eta and J_k=B_k^2 L. If T_N is the sum of the deficit
  series truncated at these orders, then 0<=sum delta_k-T_N<=eta/3.
  With m_K=integral log V_K, M_N=integral log(1+|F_N|^2), and
  G_N the positive-at-zero time outer factor of 1+|F_N|^2,
  H_N=exp((m_K-T_N)/2)/G_N has complete energy exp(m_K-T_N)
  and integral log H_N(0,u) in [0,eta/6]. Thus
  M_N<=m_K-T_N<=M_N+eta/3. For distinct states m_K=log(N+1).
  K=0 means an empty sum. No bidisk-origin normalization is asserted.
status: proved
tier: 0
depends_on: [L3727]
created: 2026-10-28T00:07:05Z
updated: 2026-10-28T00:20:35Z
---

# Uniform growing-order tails for the ternary graph cascade

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3730_uniform_cascade_tails/_proof|_proof]]: The three weights are at least one, giving a uniform product floor and an explicit summable Taylor remainder with complete outer-factor normalization.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) gives
uniform inequalities, including the whole omitted tail and the multiplier
norm. No numerical quadrature or external asymptotic premise is used.

The construction uses the exact conditional products and outer-factor
normalization of
[[theory/g1_tower/L3727_ternary_graph_mass_cascade/_index|L3727]].
Repeated states retain their actual terminal time polynomial. Spatial
approximants may be Laurent polynomials; this is a direct logarithmic-mass
certificate, not a bidisk polynomial with constant coefficient one.

## Roadmap

The approximation claim is closed. The
[[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/ternary_cascade|same-source H1 argument]]
still needs the actual cumulative deficit to pay log(N+1) up to a
source-dependent constant. A uniformly paid tail alone gives no such gain.
