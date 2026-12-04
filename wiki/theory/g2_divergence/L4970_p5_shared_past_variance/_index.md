---
name: theory/g2_divergence/L4970_p5_shared_past_variance
title: "Shared past variance and the selected pair-path bound"
desc: |
  L4970: The exact current/depth determinant corrections share one
  canonical-tree variance budget per band across all modulus levels.
tags: []
sources: []
id: L4970
statement: |
  In the complete-prefix setting of L4969 restrict the past tree to
  P'_b={p in P_b:p mod16 in {8,12}}. At each internal node pi let
  W_(r,d) be its current/next-depth matrix, n_r its row sums, t_d its
  column sums, T its total and Delta=W_82 W_123-W_83 W_122.
  Set V_pi=Delta^2/(T t_2 t_3), zero for an empty child. Then
  sum_pi V_pi=B_b=n_(root,8)n_(root,12)/|P'_b|<=|P_b|/4,
  with zero convention for an empty tree. At an unresolved level ell,
  put m=4*3^ell and use its first-crossing prefixes in the following
  sums. Let D_pi=A_82(3)-A_83(3)-A_122(3)+A_123(3),
  R_b=sum_(pi,r,d)(n_r t_d/T) A_(r,d)(3),
  C_b=sum_(pi:K_pi=ell)(Delta/T)D_pi,
  V_b=sum_(pi:K_pi=ell)V_pi, and
  Q_b=sum_(pi:K_pi=ell)(t_2 t_3/T)D_pi^2.
  Then e_b(27m)=R_b+C_b, |C_b|^2<=V_b Q_b, and sum_ell V_b<=B_b.
  For any L4967 pair path define R,C,Q by these formulas at q=27,
  and R=actual child,C=Q=0 at q=9, resolved bands or any exactly
  evaluated band-step. With w_s=product_(t>s)1/q_t and
  E_marg=sum_s w_s[Psi(R_s)-Psi(e(m_s))/q_s]_+, its weighted error
  satisfies E_pair<=E_marg
    +2 sum_(i!=j) sqrt(B_j sum_s w_s^2 R_(i,s)^2 Q_(j,s))
    +2 sum_(i<j) sqrt(B_i B_j max_s(w_s^2 Q_(i,s)Q_(j,s))).
  If this right side is o(J^2) on paths through the L4967 pair cut,
  infinite positive P5 is excluded. No such arithmetic estimate or
  unrestricted-H2 transfer is asserted.
status: proved
tier: 0
depends_on: [L4969, L4967]
created: 2026-10-27T19:53:23Z
updated: 2026-10-27T19:56:15Z
---

# Shared past variance and the selected pair-path bound

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4970_p5_shared_past_variance/_proof|_proof]]: Rank-one correction, pure-leaf telescoping and weighted Cauchy
bound every retained covariance term without a toll per prefix.

***

**Standing.** Author-recorded identity and conditional inequality, tier 0.
The arithmetic bound on its right side remains open. This is neither
P5 exclusion nor a claim of necessity or strict weakness against L528.

**Dependency roles.**
[[theory/g2_divergence/L4969_p5_complete_prefix_factorization/_index|L4969 gives unique ordinary ownership, the four-state formula and the localization to K_pi=ell]].
[[theory/g2_divergence/L4967_p5_lacunary_selected_consumer/_index|L4967 defines the path error and converts its subquadratic bound into P5 exclusion]].

## Conventions and scope

The complete prefix at each unresolved level is the one in L4969.
Here A_(r,d)(h) abbreviates its actual full-future coefficient. A zero
total or empty child contributes zero to expressions with a vanishing
denominator. The row-product expression R is a nonnegative rational
quantity, not a literal replacement edge count. C can have either sign.

The full past tree has one path per p in P'_b and one first-crossing
word per leaf. The current residue always refers to the original p.
Every leaf owns at most one ordinary integer. A tree restricted to word
multiplicity would not be this counting instrument.

For the path, labels are b_j=floor(12(3/2)^(j-1)), B=b_J,
m_0=4, m_(s+1)=q_s m_s with q_s in {9,27}, and the last modulus is
at least 2^ceil(19B/20). Put Psi(x)=sum_(i!=j)x_i x_j.
In the statement J denotes the number of bands, not a prefix's binary
cost. At a resolved band use R=N_b,C=Q=V_b=0. Exact evaluation is
also allowed at any band-step; in particular e_b(m)=0 forces every
later selected count to be zero, permitting R=C=Q=V_b=0 there.
The fixed tree budget B_b never needs to be recomputed along the path.

The [proof](_proof.md) retains every cross-band term and true zero edge.
The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/band_selection/complete_prefix/finite_tests|finite tests distinguish the valid shared budget from false marginal-only and coarse-word shortcuts]].

**How to verify.** Read the proof; run the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/band_selection/complete_prefix/evidence/_index|complete-cylinder, independent tail and exact variance evidence]].
No finite calculation is used to promote the open uniform estimate.

## Roadmap

The identity and conditional inequality are complete at author standing.
The uniform arithmetic estimate that makes the right side o(J^2) is open;
the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/band_selection/complete_prefix/_index|complete-prefix research sketch]]
states it.
