---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/quantitative_banks/short_intervals
title: "Growing refinement and short phase intervals"
desc: "A charged sparse occupancy theorem, certified phase tests, fixed-refinement failure and the open growing-support near-resonance estimate."
tags: []
sources: []
created: 2026-10-28T03:48:09Z
updated: 2026-10-31T22:10:48Z
---

# Growing refinement and short phase intervals

***

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/quantitative_banks/notation|The notation page fixes the phase functions and original-source scope]].

## Short-interval refinement occupancy

The expensive factor 2^M in L9434's refinement threshold came from integrating a full period in
the rescaled variable y. The actual row frequencies n_s are all of order
2^M. Their short-interval oscillation can be much faster than that full
period estimate sees. A sharper bound could reduce both the specified
refinement and the specified anchored-bank span. This is a tested open repair of the occurrence/refinement estimate, not a completed primitive-surplus supplier.
L9434 and L4394 are stale through [[theory/g2_divergence/L4358_adaptive_residue_normalization/_index|L4358, which is refuted as stated]].

The precise candidate is to bound, uniformly in nonzero lambda, the
phase measure

    B_(M,h,R,lambda) = {
      theta: lambda.D^h(theta)=lambda.D^(h+1)(theta)
             =lambda.D^(h+2)(theta)=0 mod 2 },

strictly below 2/5 using 3^h only polynomial in M, or a refinement
budget depending on a specified finite rotation-separation function.
[[theory/g2_divergence/L9447_rotation_charged_sparse_occupancy/_index|L9447 proves the rotation-budget version for all characters of support at most two]].
[[theory/g2_divergence/L4577_coherent_five_row_occupancy/_index|The support {0,1,2,7,8} and its translates have three-layer mass at most 5111/13122 for every H>=81]].
Its proof controls every coherent local offset on every sector, so the
bound is uniform in R. The arbitrary growing-support version remains open.
The parameter R must remain the one limiting R in [1,z0]; a theorem
for a fixed convenient R is insufficient. Even such a bound would only
improve the occurrence/refinement input. Coefficients, original source,
odd target and full primitive content must still be controlled to close S2.

## Exhaustive first test, with certified logarithmic weights

`evidence/util/short_phase.py` partitions the theta circle at exact rational
breakpoints in x=3^theta. The floor/clock values on each cell are exact.
Its Walsh transforms use integer lower weights of denominator 2^40,
plus a single certified upper error allowance. For z=(b-a)/(b+a),

    2z <= log(b/a) <= 2z+2z^3/(3(1-z^2)),

and rational partial sums and a geometric tail bound log 3. Thus the
reported bound applies to every tested character, rather than trusting
a floating maximum. Floating logarithms are used only for displayed
approximate masses.

The 428,625 exhaustive character tests cover M=4,8,12,16 and R=1,
with h=0 and h near ceil(log_3 M), together with R=3/2 at (M,h)=(8,0)
and (12,3), and R=28 at (8,0). All certified maximum masses are below
2/5. The largest certified upper bound is less than 301/1000. In
these fixtures the maximizing character has one selected row. This
finite result does not claim the same bound at arbitrary order.

## A constant-refinement repair is false; growing refinement survives

For any fixed h and R the three digit functions have finitely many
phase boundaries. The two-row character lambda=e_0+e_q annihilates
all three digits whenever their values agree at theta and theta-q rho.
If there are J0 boundaries in total, the common-zero measure is at least

    1-J0 ||q rho||,

where the circular displacement is chosen with least absolute value.
Along rotation convergents ||q rho|| tends to zero. Hence no fixed
refinement can give a uniform <2/5 bound for all orders and characters.
This is a word/phase obstruction, not an integer H2 counterexample or
a refutation of L4394's orbit-dependent fixed-refinement availability.

Sparse tests certify mass above 2/5 at R=1,h=0 on rows {0,84} and
{0,485}, and below 2/5 at (M,h)=(84,4),(84,5),(485,6).
L9436 proves the fixed-refinement obstruction.

This gives the necessary scale warning: any proposed uniform bound must
pay for near-returns of the base rotation. A refinement responsive to
min_(1<=q<=M)||q rho|| is a concrete alternative to asserting a universal
linear period bound. No quantitative irrationality theorem is imported here.

## Attempted analytic proof and its exact unresolved input

Expanding the floor-sign factors into their odd Fourier modes reduces
the needed short-interval estimate to controlling weighted sums of
near-zero signed combinations of the frequencies n_s. Pairwise
separation of n_s is insufficient. The actual M=8 clock sector has

    256+384+576-486-729=1,

even though its minimum pairwise frequency separation is 32. At M=12
and 16 there are corresponding signed sums equal to one while the
minimum pairwise separations are 234 and 3744. All coefficients in these
countertests are -1,0,1; their supports are five, six and nine. The exact
frequency witnesses are in the frequency-witness output reconstructed by the evidence entry point.

This refutes the proposed shortcut of bounding every nonzero combination
by the minimum pair gap. It does not assert a large net Fourier
coefficient: distinct summands can cancel, and the product of Fourier
coefficients decays with support. The credible repair is precisely to
use that decay. Sparse characters need the charged rotation-resonance
analysis; dense characters need a uniform weighted bound on their
near-resonant combinations. The exhaustive tests already include both
sparse and dense characters at their stated finite orders.

The sparse part has an elementary rational-resonance repair in
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/quantitative_banks/pair_occupancy/_index|the pair occupancy account]].
[[theory/g2_divergence/L4575_affine_six_digit_transfer/_index|A six-layer full-period estimate]]
holds with arbitrary affine offsets when the lowest ternary plateau is
legal. [[theory/g2_divergence/L4576_accurate_clock_comparison_cost/_index|Exact dense and sparse relations force its accurate surrogate period to remain essentially 2^M]].
The alternative [[theory/g2_divergence/L4578_coherent_moment_occupancy_reduction/_index|coherent moment reduction]]
states a fully charged sufficient condition whose uniform arithmetic
moment bound is still open. Its finite tests and causal countermodel are
retained in [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/quantitative_banks/coherent_occupancy/moment_tests|the moment account]].
No uniform growing-support weighted near-resonance estimate is proved.
A fixed-dimensional multiplicative-group count cannot be inserted with
growing support and unchanged constants. This is the exact analytic gap
of the new repair, distinct from the still-open original-source height
estimate. A useful continuation must prove that estimate while retaining the original-source charge; a larger census or pairwise independence does not supply it.
