---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/source_budget
title: "Source budgets and complete primitive height"
desc: "Actual event columns, linear source amplification, fixed-value tuning and an inhomogeneous inverse separate resolved construction costs from the remaining original-arithmetic height gap."
tags: []
sources: []
created: 2026-10-27T00:06:09Z
updated: 2026-10-31T22:10:48Z
---

# Source budgets and complete primitive height

***

The whole target remains L528. The constructions below advance the
adaptive-completion part of the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/_index|end-to-end sketch]];
none is a proof or refutation of that target. All results here retain
author standing. L4362 and L4373-L4377 are stale through
[[theory/g2_divergence/L4358_adaptive_residue_normalization/_index|L4358, which is refuted as stated]].
In particular, a formula identifying an impossible
integer certificate does not refute a conditional construction intended
to contradict a hypothetical H2 orbit.

## The source and height calculation

Use z_t=x_t+1, 2^t z_t=3^O(t)z_0+E_t and c_t=E_t/3^O(t).
For the canonical adaptive quotient write alpha'_t=3^O'_t/2^t and
u_t=floor((z_0+c_t)alpha'_t). A finite deposit limit remains an explicit
hypothesis; its application to divergence is conditional on
[[theory/spine_potential/L683_garcia_tal_floor/_index|L683's retained reciprocal-sum assertion]].
Let C=1+c_infinity, xi=z_0+c_infinity, R=xi/C and rho=log_3 2.

For clean full-phase columns, K_s=ceil(s rho), H_s=3^K_s/2^s and
N_s(x) is floor(R H_s x) below H_s x=3, otherwise
3floor(R H_s x/3). Exactly,

```text
N_s(x)/H_s = x psi_R(log_3 x-s rho),
psi_R(theta)=floor(R 3^frac(theta))/3^frac(theta).
```

At each convergent denominator q, rotation interval discrepancy is at
most 6/q. With mu_R=integral psi_R>=R/2, any homogeneous integer
relation vanishing on q initial rows therefore satisfies

```text
|sum_i gamma_i x_i/C|
   <= [18 Var(psi_R)/(C mu_R)] (sum_i |gamma_i|)/q.     (1)
```

Indeed average N_s(x_i)/H_s and use x_i<3. No estimate that q is
comparable to every order m is assumed.

[[theory/g2_divergence/L4373_actual_column_source_budget/_index|L4373 extends the source bound to every actual clock and quotient event]].
Writing epsilon=(c_infinity-c_a)/C and
D=3(1+floor(3R))epsilon+(8(1+floor(3R))+36R+6)/q, it gives
|S|<=6DH/[CR(1-epsilon)] on arbitrary banks after a, where
H=sum|gamma_i|. Thus boundary columns do not escape source collapse
when H(epsilon+1/q)->0. Constant columns are deliberately excluded.

For any complete same-seed pair (A,B)=2^T(S,Y) with
A z_0+B=2^T N!=0, write gcd(A,B)=2^e h with h odd. Then

```text
kappa=|N|/(2^v_2(N) h) is a positive odd integer,
2^sigma=|N| / ((|S|+|Y|) kappa).                     (2)
```

This counts both coefficients and all content. The real ratio without
kappa lies in (0,z_0], not necessarily [1,z_0]. For seed 27, cuts
(0,1,2,3) and coefficients (2,1,1,-5), the full pair is (1,-20),
T=3 and N=1, giving ratio 8/21. A genuine contact-family example is
retained in the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/secant_content|local secant and content analysis]].

## Repairs and their exact outcomes

[[theory/g2_divergence/L4374_phase_source_amplification_tuning/_index|L4374 constructs primitive four-column annihilators with linear coefficient cost and source bounded away from zero]].
Choose four points in one largest phase cell and coefficients
(p,-p,p+1,-p-1). This reaches the scale excluded from the sublinear
bound (1). Actual clean open-interval realizations are available in the
unbounded-original-depth H2 branch. No bounded-depth coverage is inferred.

The second part of L4374 uses two independent pairs straddling an
isolated last-row jump J of absolute size one or three. Combining them
with weights p and 1-p preserves J while tuning the first scaled
source toward J/z_0. The complete odd cofactor is one. Formula (2)
then tends to z_0: the construction reaches the consumer's critical
height, rather than unbounded surplus. No linear coefficient-cost bound
is claimed for this tuning; the isolated cells can be very thin.

[[theory/g2_divergence/L4375_inhomogeneous_phase_inverse_cost/_index|L4375 tests the constant-column opening with an exact finite inverse]].
For 1<R<4/3 its two-jump phase identity gives primitive zero rows of
arbitrarily large order, a first value of absolute size one or three,
a surviving source and exact cofactor one. Clearing the real inverse's
denominators costs L with log_2 L=(log_2 3-1)N+O(1). At that same
first failure the surplus is at most -(log_2 3-1)N+O(1). The loss is
specific to this explicit inverse. Constant-column completions as a
class have not been refuted.

The fixed-value repair changes projective direction, not just scale.
Every actual image still satisfies A z_0+B=2^T N. Earlier zero columns
provide no separate precision bonus after that full pullback. This
comparison with ordinary prefix reconstruction is essential; lattice
membership alone neither supplies nor forbids a cheap selected class.

## Exact fixtures and controls

The six cyclic rows of the binary word 101000 have determinant four
and HNF diagonal (1,1,1,1,2,2). Adding the all-one row gives lattice
index two and nonzero HNF diagonal (1,1,1,1,1,2). These are different
quantities. The unit target is missing and its least positive multiplier
is still two. This corrects the determinant arithmetic used with
[[theory/g2_divergence/L4154_full_rank_monic_window_completion/_index|the rank-completion counterexample]]
without changing its target-membership conclusion.

The rank-31 defect and the m=40,80,160 cyclic target orders remain
exactly as retained. They concern binary matrices, not the different
full-phase lattice. The full-digit seed-four zero-line vector has
l1=476, target 7015 and first defect -256 after sixteen zero columns.
The filter (243,-371,128) on that same seed has source zero and value
52, so its primitive pair is (0,1) and its precision is zero.

The positive 3x-1 cycle from five has a nonzero raw source at cuts
(0,3), coefficients (1,-1), and zero value at every shift. It tests
nonvanishing hypotheses. For multiplier five the first-failure factor
is two, and the paired macro multiplier is 3125/128. The ternary
phase inverse is not transferred to it. Fixed V examples retain one
actual seed, its prefixes, all residues and the complete gcd; they
refute only inferences from their shared hypotheses.

The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/_index|executable evidence]]
uses exact rational phase cells, actual unclean columns, primitive
amplifiers and full first-failure pairs. Finite upper deposits bound
the checked rows; they are not claimed to be infinite Collatz limits.

## Open links and local refinement

The selected same-index primitive-height estimate remains unknown.
It must exploit the original +1 branch/residue restriction retained by
[[theory/g2_divergence/L4362_adaptive_inverse_admissibility/_index|L4362's exact decoder]],
as well as original pd geometry. The source budget only uses positive
deposits, and the freely chosen phase constructions do not impose that
decoder. Actual bounded-depth phase coverage also remains open;
[[theory/g2_divergence/L4371_formal_pd_phase_rank_obstruction/_index|L4371 refutes its geometry-only version]].

[[theory/g2_divergence/L4378_phase_jump_common_factor/_index|L4378 computes the complete R=2 two-chain symbol]].
The two chains share a nonunit Laurent factor, so their finite global
Bezout inverse does not exist. Finite local interpolation is still
possible through singleton jumps. It also shows why a bounded-variation
average with error O((H+|mu|)/q) cannot pin all linear-cost completions.

[[theory/g2_divergence/L4376_refined_pd_unit_completion/_index|L4376 uses a finite common refinement to realize unit completion on actual pd starts in both H2 depth branches]].
Its source tuning reaches critical height only, with no rate for the
refinement or occurrence time. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/refined_completion|refined construction and finite full-image analysis]]
retain every level cost and original residue correction. Separate
refinements can keep residuals bounded, but introduce an exact integer
period row. [[theory/g2_divergence/L4377_residual_level_source_cost/_index|L4377 forces growing spans for a surviving source]].
The remaining input controls that row and the full primitive image on
such banks using the original integer decoder and pd envelope.
