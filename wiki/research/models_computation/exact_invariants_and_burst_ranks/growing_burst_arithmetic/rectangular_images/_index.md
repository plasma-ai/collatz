---
name: research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images
title: "Rectangular affine images of one native burst source"
desc: "Cofinal rank two, positive paid integral descent for all conductors, and the open joint input-height and escape estimate."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-28T02:57:58Z
---

# Rectangular affine images of one native burst source

[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/_index|..]]

[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/balanced_filters|balanced_filters]]: Exact signed filter factorization, a large finite primitive row, and corrections to overly strong height obstructions.

[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/evidence/_index|evidence/]]: Recomputes finite determinant, kernel, native-prime, image-lattice and conductor witnesses with exact arithmetic.

[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/kernel_obstruction|kernel_obstruction]]: An exact finite coefficient obstruction with cheap signed and reduced-image escapes, and the remaining native height input.

[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/_index|signed_descent/]]: A paid integral descent for arbitrary conductors, exact failed volume shortcuts, and the source-conditioned escape gap.

***

The target is [[theory/spine_potential/L529_no_divergent_orbit/_index|L529]],
the exclusion of every divergent positive Collatz trajectory. This sketch
is open. Its intermediate results are author-recorded, tier 0; no
independent verification or whole-target proof is claimed. The construction
keeps one original while allowing the kernel dimension and aspect to grow.

## Complete argument and the remaining link

1. For one fixed positive odd original n_0, write n_i+1=2^{k_i}v_i,
   e_i=v_2(3^{k_i}v_i-1), a_0=K_0=q_0=0, and

   \[
   a_{i+1}=a_i+e_i+k_{i+1},\quad K_j=\sum_{i<j}k_i,\quad
   q_j=\sum_{i<j}\frac{(2^{e_i}-1)2^{a_i}}{3^{K_{i+1}}},\quad
   W_j=V+q_j=\frac{2^{a_j}v_j}{3^{K_j}},\quad V=v_0.
   \]

   These are exact native identities of
   [[theory/models_computation/growing_burst_arithmetic/L8176_affine_hankel_source_rows/_index|L8176]],
   including every intermediate conductor and positive carry.
2. On a hypothetical divergent original, distinct positive literal states
   allow the author-standing reciprocal bound
   [[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000]].
   Hence W_j tends to a finite nonzero real limit and to zero in Q_2, as
   [[theory/models_computation/growing_burst_arithmetic/L8177_two_place_hankel_nonvanishing/_index|L8177]]
   derives. The even subsequence has the same limits. Its differences
   u_j=q_{2j+2}-q_{2j} cannot satisfy an eventual rational recurrence.
3. [[theory/models_computation/growing_burst_arithmetic/L8178_cofinal_rectangular_image_rank/_index|L8178]]
   gives cofinally many n at which every aspect 1<=t<n has affine image
   rank two. It uses the common nonsingular increment minor
   det(u_{1+i+j})_{i,j<n}, so changing t with the data does not lose
   cofinality. This covers arbitrary conductors, without a waiting-time bound.
4. Fix lambda=128/243, d_j=u_j/lambda^j, T=n+t+1. On the integer kernel

   \[
   \sum_{i=0}^n p_i d_{n+h-i}=0\quad(1\le h\le t),
   \]

   construct A_p=sum p_i lambda^i and
   B_p=sum p_i lambda^i q_{2(T-i)}. Then
   A_pV+B_p=sum p_i lambda^i W_{2(T-i)}. Clear the exact odd common
   denominator m and full content g. The primitive row (a,c) has certificate

   \[
   b=\min_{p_i\ne0}\{v_2(p_i)+7i+a_{2(T-i)}\}-v_2(g),\quad
   G=b-\log_2(|a|+|c|). \tag{1}
   \]

   Rational changes of kernel coordinates do not erase these prices.
5. Align two independent affine images to a common certificate, then use
   integer Gauss reduction on their coefficient pairs, paying every new
   row's content and height. The resulting pair feeds
   [[theory/models_computation/growing_burst_arithmetic/L8179_paid_positive_quadratic/_index|L8179's positive quadratic]],
   which satisfies 2 min(G_1,G_2)-1<=2 log_2 V. **[GAP 1]** Select
   pairs with min(G_1,G_2) unbounded at those same cofinal dimensions of
   the same original. This estimate is unknown, not disproved by the tests.
6. A second route needs only one large-gain row whose nonvanishing is
   proved by sign or native-prime valuation. On balanced pairs,
   [[theory/models_computation/growing_burst_arithmetic/L8180_balanced_terminal_native_prime/_index|L8180]]
   proves cofinal availability of a terminal coefficient unit modulo three;
   its primitive image is nonzero at every integer V. **[GAP 2]** Its
   height is uncontrolled. **[GAP 3]** Its availability proof does not
   cover arbitrary conductors. The general rank-two route in steps 3-5
   already covers them algebraically.

7. The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/_index|signed integral descent]] extends finite signed
   nonvanishing to arbitrary conductors. L8182 identifies the exact integral
   affine-zero kernel with (243z-128) times the next rectangular kernel and
   proves a conservative gain increment log2(243*115/128) per division,
   including the earlier endpoint denominator and full primitive content.
   Source-zero cancellation also has an exact price for both inputs.
   **[GAP 4]** Jointly bound initial rows, their relative lifts and eventual
   source-nonzero coverage on the unchanged original. A positive local
   increment does not pay that input by itself.

Either paid estimate, at the same unchanged source, would contradict the
integer evaluation inequality and prove L529. The unrestricted sufficient
estimate on hypothetical divergent originals is L529-equivalent under the
reciprocal premise: it excludes such originals, while L529 makes the premise
empty. No strictly weaker keystone classification is claimed. Cycles remain
the separate L526 problem.

## What the construction enables

The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/source_hankel/_index|affine Hankel construction]]
already gave cofinal nonzero square rows. The rectangular family retains
extra kernel freedom and now has a common cofinal rank-two guarantee for
every aspect. A positive quadratic removes the need to guess which of two
independent images is nonzero, at the exact cost of degree two.

The [balanced filter calculation](balanced_filters.md) supplies a fast exact
signed calibration and distinguishes lower bounds from upper bounds. The
[kernel obstruction and image repair](kernel_obstruction.md) show that a
necessary large polynomial coefficient can coexist with a cheap signed row
and two useful reduced affine outputs. Thus full spanning-family height is
stronger than the operation actually needed. Neither a cheap single
homogeneous kernel vector nor the image-lattice determinant alone supplies
the needed source-nonzero row.

The quantitative attack retains the selected image and its integral lifts.
Adapt t at common good orders, or use the fully paid signed division and
normalized cancellation in [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/_index|the native exact sequence]].
The whole image-volume identity telescopes, but its pointwise leading-coefficient
lower bound fails on a native good-order witness (L8184), and
positivity alone does not give cumulative volume control (L8185). Native
zero-loss cumulative control is refuted by L8186; a paid relative-height estimate remains an input to
attack alongside the indispensable relative-direction estimate. Neither a
first short vector nor a selected near basis supplies the last useful row;
L8183 gives exact near-basis counterexamples. These are finite results,
not a complete estimate for one unchanged divergent source.

## Rates, interfaces and controls

The burst consumer writes alpha=log_2 3, A_r=sum k_i, E_r=sum e_i. Under
L6000, divergence forces (alpha-1)A_r-E_r to infinity. Therefore
A_r<=(1+epsilon)H_0+C_r closes whenever (alpha-1)C_r-E_r is bounded above
cofinally; C_r<=r/(alpha-1)+O(1) is enough. A strictly subcritical slope
is unnecessary, while a positive unbounded critical residual is insufficient.
The held fixed-dimensional estimate
[[theory/models_computation/sparse_transport/L5196_fixed_burst_arithmetic_budget/_index|L5196]]
does not control the growth of its constants. The published fixed-form
theorems described in the
[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/quantitative_scope|dimension and entry analysis]]
supply no changing-kernel height or occurrence rate. A finite construction
cost, even when explicitly linear in the input height, is not a primitive
output-height estimate and does not remove endpoint prices.

| Interface | Status |
| --- | --- |
| content_crosslevel | Exact native affine rows and cofinal rank two; no membership in the requested delayed-zero image or cofinal paid gain. |
| variable_gap | No cheaper original, full comparison envelope or common future. |
| pair_trace_r5 | No cofinal arrival, return or occupation theorem. |
| dimension_rates | Bounded critical residual identified; descended exceptional losses and primitive image heights remain open. |
| sparse_transport | The positive-boundary or delayed-window construction is a separate family; no identification or transfer is asserted. |

The generic algebra and quadratic price transport to other affine maps.
The actual positive 3x-1 cycles through 5 and 17 and 5x+1 cycles through
13 and 17 retain their native multipliers and carries in the evidence.
Their normalized real limits miss the two-place hypotheses, and sampled
cycle banks remain source-zero of rank one. For the analogous balanced
half-aspect coefficient estimate with multiplier five, the linear room
10.5-5 log_2 5 is negative. No finite five-map trace establishes divergence.

The integrality is one ordinary positive integer V at all prefixes, with
V=(n_0+1)/2^{k_0}. Finite CRT realizers change with length and are only
tests. The [exact evidence](evidence/_index.md) preserves their full guards,
both affine coefficients, primitive content and the resulting source prices.
