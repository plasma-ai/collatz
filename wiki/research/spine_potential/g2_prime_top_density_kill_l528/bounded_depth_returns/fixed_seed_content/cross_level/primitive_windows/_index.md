---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows
title: Primitive windows and the same-source height supplier
desc: |
  Actual-prefix digit roots, fixed-span first failures and logarithmic source-period windows; full primitive height remains open.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T17:24:46Z
---

# Primitive windows and the same-source height supplier

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/evidence/_index|evidence/]]: Reconstructs the digit, Hankel, period-window and paid-image tests for L4338–L4343; all caps and finite-history scopes remain explicit.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/_index|first_return_images/]]: Complete single-C and long-C images, minimum-price bounds, conductor controls and the remaining higher-delay height selection.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/image_selection|image_selection]]: Complete preimage prices, primitive directions, full rank-two indices and the remaining mixed-source selection problem.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/occurrence_controls|occurrence_controls]]: Positive-cycle and formal-tape controls distinguish original pd anchors, useful exits, parity masks and fixed-run arithmetic.

***

The target is L528: a divergent positive shortcut Collatz orbit cannot have
cofinal bounded-depth pd times. All excursions and return gaps are unrestricted.
This sketch uses one ordinary positive shifted seed z=x+1>=2 and its actual
prefixes \(P_t=(a_t,E_t)\), with \(P_t(z)=2^tz_t\). It does not substitute
a sequence of finite realizers for that seed.

Put \(d_t=v_2(z_t)\). A pd time T satisfies
\(3d_{T+h}-2h\le3d_T\) for every h>=0. H2 means cofinally many such
times with a common finite depth bound. DIV means \(z_t\to\infty\).
For a nonzero complete integer row F and its full content g, define

\[
 Q(F)=\frac{2^{v_2(F(z)/g)}}{\|F/g\|_1}.
\]

The aim is a same-source supplier with Q unbounded. The ordinary integer
consumer bounds Q by z. Its role is to consume a supplier, not to prohibit
all proposed ways of constructing one.

## End-to-end argument and its open link

1. **Contradiction hypothesis:** assume DIV+H2. The retained
   [[theory/g2_divergence/L4315_cofinal_genuine_pd_forks/_index|L4315 supplies cofinal positive bounded-depth pd anchors and permitted exits]].
2. **Actual-prefix source roots:**
   [[theory/g2_divergence/L4338_pd_digit_source_roots/_index|L4338 supplies a pd-dependent coefficient bound]]
   \(O_V(Hy^{2/5})\) for a genuine root at y=z_T, H its binary length.
   Its carries and all E relations give the complete initial evaluated kernel.
3. **Genuine delayed occurrence:**
   [[theory/g2_divergence/L4343_linear_exit_first_failures/_index|L4343 supplies arbitrary finite delay on any cofinal permitted exit set]].
   Independently,
   [[theory/g2_divergence/L4340_fixed_span_genuine_hankel_banks/_index|L4340 supplies cofinal fixed-span banks with an exact prescribed first failure]].
   The latter starts are not asserted pd.
4. **Occurrence at the original anchors:**
   [[theory/g2_divergence/L4341_logarithmic_source_period_windows/_index|L4341 supplies an odd simultaneous source-period image within a logarithmic window of every anchor]],
   unless an actual short cycle occurs. Under DIV the cycle alternative is
   excluded, so this applies at every original pd anchor. Its fully paid price
   is bounded by an explicit polynomial with an inadequate large exponent.
5. **Full arithmetic accounting:**
   [[theory/g2_divergence/L4339_primitive_prefix_pullback_content/_index|L4339 separates the entire local gcd from additional prefix content]].
   L4340 gives the full integer image index and its genuine zero direction.
   [[theory/g2_divergence/L4342_source_preserving_first_failure_outputs/_index|L4342 computes exact primitive outputs for forced first failures]],
   and proves that its unit-target choice supplies no gain under the stated
   bounded-offset hypothesis.
6. **Paid first-return images at every positive-depth anchor:**
   [[theory/g2_divergence/L4345_single_c_paid_first_shift_image/_index|L4345 gives the complete image and a two-sided minimum-price bound]]
   when the first C run has length one. Otherwise
   [[theory/g2_divergence/L4346_long_c_paid_first_shift_image/_index|L4346 gives the complete image and a paid reduction within a depth-dependent factor]].
   These two cases cover the first return to an E branch and retain the
   original prefix deposit and all three-primary content. They close the
   first-shift lifting interface, not its useful direction selection.
7. **[GAP 1: useful selection.]** In the complete weighted evaluation
   kernels, select genuine nonzero rows whose extra precision, full content
   and cancellation jointly dominate original price and endpoint size. Both
   primitive coordinates and every original coefficient must be retained.
   Neither a chosen Cramer row nor the dimension of a kernel proves this.
8. **Integer contradiction:**
   [[theory/g2_divergence/L1014_seed_certificate_characterization/_index|L1014 supplies the integer consumer]];
   for any nonzero primitive row, \(2^{v_2(F(z)/g)}\le|F(z)/g|
   \le z\|F/g\|_1\). A supplier in step 7 would contradict it and prove
   L528. No whole-pillar proof is claimed.

The consumer argument displayed in step 8 is self-contained. All new lemmas
are author-recorded, without independent review. The unrestricted useful
supplier is not asserted to be a strictly weaker keystone: over the
contradiction class its logical relation to the target is vacuous in the
reverse direction if L528 holds.

## The exact quantity still needed

In weighted coordinates \(w_t=2^{S-t}v_t\), let
\(B=\sum_t2^{S-t}|v_t|\), \(L=T+S+J\), and let F be the first
nonzero row of a genuine bank. Its full content g is odd. Put

\[
 \Gamma=\frac{B(a_L+E_L)}{\|F\|_1},\qquad
 \mathrm{extra}=v_2(F(z)/g)-L\ge0,\qquad C_L=E_L/a_L.
\]

Then exactly

\[
 Q=\frac{z+C_L}{1+C_L}
       \frac{2^{\mathrm{extra}}g\Gamma}{Bz_L}.
\]

The prefactor lies in [1,z]. Thus the missing estimate is a cofinal choice,
on every DIV+H2 seed, for which

\[
 \mathrm{extra}+\log_2g+\log_2\Gamma-\log_2B-\log_2z_L
       \longrightarrow+\infty
\]

along some sequence. No separate span penalty is omitted: it is paid in the
weights of B. For unweighted separated exit banks there is instead the span
term recorded in L4343. These accounting systems are not interchanged.

## A tested continuation

Keep the entire saturated weighted kernel, allowing source-changing directions
as well as the explicit source-null circuits. This is a specified sublattice
of original coefficients, not every unweighted coefficient vector. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/image_selection|finite full-kernel tests]]
show that source-changing directions can escape the poor unit-target output:
at z=28,T=5,n=3, a price-425 row has Q=65536/5029, while the completed
minimum-price row has price 297 and much smaller Q. This is a first test of
the mechanism, not evidence of an asymptotic rate.

The required input is a source-sensitive estimate for useful primitive
directions in a paid coefficient ball, outside its exact zero line.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/_index|The complete first-return calculation]]
provides both integral images and minimum-price comparisons for one earlier
zero row. It also supplies exact conductor formulas and formal H2 controls;
small image index alone gives no quality estimate. The remaining selection
must keep the source phase, full content, both primitive coordinates and
the genuine parity restriction simultaneously.

For multiple earlier zero rows, the one-shift compression is insufficient:
[[theory/g2_divergence/L4347_delayed_c_boundary_prefix_collapse/_index|L4347 gives explicit delayed boundary circuits it would erase]].
The isolated circuit reduces to an ordinary prefix after its full gcd is
removed. A live repair retains these boundary directions in a larger paid
compression and studies their combination with genuine source-changing rows.
Two complete finite witnesses retain the anchor and have improved quality,
but give no asymptotic rate or certified optimum.

The source-period construction remains an independent occurrence mechanism.
Its worst price has bit-length coefficient
1+(n+1)*2^(2^(n-1)+1)*log2(3), including the explicit y+1 factor.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/dimension_rate|The precise dimension-rate interface]]
states the sufficient budget for that construction, not a necessary price
law for all suppliers. A quantitative Subspace or S-unit supplier, its
exceptional sets and fixed prime support have not been formulated here.
No such estimate is imported. L528 is neither proved nor refuted.
