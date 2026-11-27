---
name: theory/g1_tower/L3750_harmonic_logarithmic_corrections
desc: Normalized harmonic mixtures and mean-zero logarithmic dilation corrections have convex complete prices, exact old-weight transport and strict finite Haar gains.
tags: []
sources: []
id: L3750
statement: |
  On normalized Haar T^2 let F_N(s,u)=sum_(t<N)s^t u^x_t for one
  positive integer shortcut orbit with odd multiplier a>=3 and toll c=+/-1,
  and V_N=1+|F_N(s,u^2)|^2. For finitely many positive continuous
  D_j, put J_j=integral V_N/D_j, A_j=1/(J_j D_j), and
  S_p=sum_j p_j A_j for a probability vector p. Then B(p)=-integral
  log S_p is the logarithm of the complete energy of a time-Hardy
  multiplier with integrated initial logarithmic mean zero. B is convex,
  B>=integral log V_N, and, for r_j=integral A_j/S_p, p'_j=p_j r_j
  satisfies B(p)-B(p')>=sum_j p'_j log(p'_j/p_j)>=0. Also
  B(p)-(max_j r_j-1)<=min_q B(q)<=B(p).
  For any positive continuous old density S define
  B_N(S)=-integral log S+log integral V_N S. At a later cut M,
  C=integral V_M S/integral V_N S and dnu=V_M S dmu/integral V_M S.
  For actual graph selectors P_I and g_(I,j)=log(1+|P_I(s,u^(a^(j+1)))|^2)
  -log(1+|P_I(s,u^(a^j))|^2), integral g_(I,j)=0. With
  S_theta=S exp(sum theta_j g_j), exactly
  B_M(S_theta)-B_N(S)=log C+log integral exp(sum theta_j g_j) dnu.
  The last logarithm is convex; for one |g|<=L with mean m under nu,
  its value at theta=-m/L^2 is at most -m^2/(2L^2), when L>0.
  At the actual ternary source 1,N=2 the equal harmonic mixture of
  D_0=1+|F_2(s,u)|^2 and D_1=1+|F_2(s,u^3)|^2 improves the single
  D_0 price by at least 1/50; replacing 1/D_0 by 1/sqrt(D_0 D_1)
  improves it by more than 1/125. These are finite complete Haar gains,
  not cofinal bounds or assertions of spatial analyticity.
status: proved
tier: 0
depends_on: [L3747]
created: 2026-10-28T17:43:02Z
updated: 2026-10-28T17:43:02Z
---

# theory/g1_tower/L3750_harmonic_logarithmic_corrections

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3750_harmonic_logarithmic_corrections/_proof|_proof]]: Time outer factorization, convex harmonic updates, complete inherited-weight transport and two exact Haar improvement estimates.

***

**Standing.** Author-recorded, tier zero. The [proof](_proof.md) gives the
constructions, both exact Haar first tests and periodic controls. No
independent review or H1 upper estimate is asserted.

**Dependency role.** [[theory/g1_tower/L3747_normalized_outer_prices/_index|L3747 supplies the complete normalized time-outer price]].
Its relevant factorization is also written out in the proof. All logarithms
are natural; all integrals below are normalized Haar integrals.

**Scope.** The multipliers are analytic in time and measurable in the spatial
boundary parameter. They need not be bidisk polynomials or have spatially
analytic zero rows. The result serves the direct logarithmic-mass route.
Every selector, inherited weight and cut uses the same original integer.

## Roadmap

[[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/harmonic_overlap/_index|The cumulative H1 estimate]]
must pay the literal old weight in the new metric. Convexity and a strictly
positive finite improvement do not estimate that cumulative cost.
[[theory/g1_tower/L3751_deep_return_positive_cost/_index|A fixed deep-return witness]]
excludes automatic non-increase at every return but allows a
source-dependent initial allowance.
