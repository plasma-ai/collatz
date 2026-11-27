---
name: theory/g1_tower/L10754_finite_pd_proxy_counterexample
desc: A finite present-dominated depth proxy admits two actual integer cuts whose maximal-degree paid second minimum exceeds the proposed threshold.
tags: []
sources: []
id: L10754
statement: |
  Proposed finite criterion. Let x be a positive integer, x_t its ordinary
  shortcut 3x+1 orbit, d_t=v_2(x_t+1), n>=2, N=2n, and L the time of
  the odd step with zero-based odd ordinal N. Define finite present
  domination by 3d_t-2t >= 3d_u-2u for all t<=u<=L, and let I be
  those finite present-dominated times in [floor(L/4),floor(L/2)].
  Suppose I is nonempty, every t in I has d_t>=4, 3^N>2^L, and
  the full-source mass S_(N-1)<=100N. Then the maximal-degree contact
  second minimum of L3899 has paid rate
  log_2(lambda_2/(3^n*2^J_0))/n<=2/5.
  This universal finite statement is false. Seed x=63728127 gives
  counterexamples at n=5 and n=6, with J_0=0, S=512/19683,
  L=11 and 13 respectively, and squared second minima 3^18 and 3^17.
  Both cuts are nonnormal. Finite domination uses the actual run depths
  but compares scores only through L; it is not the infinite H1 condition.
  No counterexample to H1, L527, or a criterion that additionally requires
  normality is asserted. The first basis vectors are nonroots at the
  original bank, so these witnesses do not refute a bound on the shortest
  original-bank nonroot vector.
status: refuted
tier: 0
depends_on: [L3899]
created: 2026-10-28T19:25:00Z
updated: 2026-10-28T19:36:05Z
---

# theory/g1_tower/L10754_finite_pd_proxy_counterexample

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10754_finite_pd_proxy_counterexample/_refutation|_refutation]]: The seed has a single source deposit at index nine, giving exact orthogonal endpoint bases at two nonnormal orders.

[[theory/g1_tower/L10754_finite_pd_proxy_counterexample/evidence/_index|evidence/]]: Exact orbit, finite score, complete-lattice and orthogonal-metric checks of both counterexamples.

***

**Standing.** Author-recorded refutation, tier 0. The
[refutation](_refutation.md) gives two orthogonal bases of the complete
endpoint image, so the second minima are exact. The
[evidence](evidence/_index.md) reconstructs the actual orbit and all
finite-shape hypotheses using integer and rational arithmetic.

**Dependency role.**
[[theory/g1_tower/L3899_maximal_degree_shadow_quotient/_index|L3899 identifies the complete maximal-degree image and its exact quotient metric]].
The [source-shadow continuation](../../../research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/degree_extension/source_shadows.md)
separates this finite proxy from the remaining cofinal H1 input.

The word through time L alone need not determine the whole depth at
its last run; the criterion explicitly uses the actual values d_t.
Even that condition does not supply the proposed finite metric bound.
These finite integer witnesses give no infinite H1 orbit.

## Roadmap

The stated finite criterion is refuted. A normal-cut version and a
cofinal H1 source-selection theorem remain open.
