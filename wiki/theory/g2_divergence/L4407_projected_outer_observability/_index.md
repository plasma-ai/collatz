---
name: theory/g2_divergence/L4407_projected_outer_observability
title: Selected pd projectors do not observe projected outer leakage
desc: The complete source 4 has a nonzero spatial outer-projection error at prefix length two, while every selected pd projector annihilates it.
tags: []
sources: []
id: L4407
statement: |
  For every positive shortcut 3x+1 source n whose time zero is pd and
  whose full orbit has H2(V) for some finite V, there is a finite A_n>=0
  such that, for every N>=1,
  ||C_N||_(H^2(D^2))^2 <= A_n*sum_(j>=0)||Pi_(d+floor(2j/3)+1)[s^j]C_N||_2^2.
  Here d=v_2(n+1), F_N=sum_(t<N)s^t*u^(T^t(n)), b_N is its positive
  time outer factor with |b_N|^2=1/(1+|F_N|^2), P_+ is spatial Hardy
  projection, C_N=P_+(b_N*F_N)-(P_+b_N)*F_N, and Pi_q selects
  spatial exponents congruent to -1 modulo 2^q. A pd time k means
  v_2(T^(k+h)(n)+1)<=v_2(T^k(n)+1)+floor(2h/3) for every h>=0;
  H2(V) means cofinally many such k with depth at most V.
status: refuted
tier: 0
depends_on: []
created: 2026-10-26T20:30:00Z
updated: 2026-10-26T20:35:38Z
---

# Selected pd projectors do not observe projected outer leakage

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4407_projected_outer_observability/_refutation|_refutation]]: The golden-ratio spectral factor for u^4+s*u^2 leaves two even spatial monomials, both missed by every pd projector.

***

**Standing.** Refuted at author-recorded tier 0 by the exact source
n=4 and N=2. The [refutation](_refutation.md) uses the actual outer
factor, the complete orbit, and the original forcing.

The conclusion fails even when A_n may depend on the source. It
asserts no obstruction to a bound with an additive source cost or
an additional estimate for the complementary coefficients. In
particular it does not refute the
[[theory/g2_divergence/L4406_projected_outer_basin_bounds/_index|uniform
complete-basin bound]] or L528.

**How to verify.** Read the exact factorization and coefficient
calculation, or run the symbolic witness through the
[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/evidence/_index|Hardy
multiplier evidence]]. The
[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/projected_outer|live
construction]] retains the omitted component explicitly.

## Roadmap

The proposed zero-defect observability implication is refuted. A
source-dependent estimate controlling the complementary leakage
remains open.
