---
name: theory/g2_divergence/L10296_original_shallow_prediction_gain/_proof
title: "Original shallow-return prediction gain supplier: argument"
desc: "The open arithmetic gain needed by full signed prediction, with its exact L528 equivalence and retained ordinary-source block restrictions."
tags: []
sources: []
created: 2026-10-28T19:50:00Z
updated: 2026-12-09T06:46:49Z
---

# Original shallow-return prediction gain supplier: argument

***

This page states an open supplier, not a proof of its estimate. Fix one
positive integer n throughout. The complete time correlations are

    c_0(u)=2N+1,
    c_l(u)=(N-l)+sum_(t<N-l)u^(x_(t+l)-x_t), 1<=l<N,
    c_l(u)=0, l>=N.                                    (1)

For fixed u let epsilon_(N,p)(u) be the minimum of integral_s b_N|h|^2
among time polynomials of degree p with constant 1. The positive Toeplitz
matrix with these coefficients has this Schur complement. Successively
orthogonalizing the shifted monomials gives reflection coefficients
kappa_(N,l) with |kappa|<1 and

    epsilon_(N,p)=(2N+1)product_(l=1)^p(1-|kappa_(N,l)|^2). (2)

One way to verify (2) directly is to take the normalized residual at degree
p-1 and its reversed conjugate. The next residual subtracts their weighted
projection; the squared norm is multiplied by 1-|kappa|^2. Toeplitz symmetry
makes the two norms equal, and strict positive definiteness makes the factor
positive. This is the scalar Schur-complement identity, not an arithmetic
input.

The time outer construction in
[[theory/g2_divergence/L10292_lexicographic_density_optimizer/_index|L10292
identifies the decreasing limit of epsilon as exp(integral_s log b_N)]].
Each epsilon is between 1 and 2N+1, so bounded convergence gives

    W_N=log(2N+1)-I_N.                                 (3)

For each finite p, optimizing the time-zero analytic spatial coefficient
by a spatial outer factor gives exp(integral_u log epsilon_(N,p)).
Its limit is the lexicographic optimum exp W_N. Thus (3) is an exact
reformulation; it does not prove that I_N is large enough.

## Relation to the target and consumers

[[theory/g2_divergence/L10287_anchored_source_transport/_index|L10287 gives
0<=W_N-M_N<=log 4 for the original mass M_N=integral log(1+|F_N|^2)]].
[[theory/g2_divergence/L4405_orbit_hardy_interpolation_criterion/_index|L4405
supplies the equivalence between bounded subsequential M_N and boundedness
of one positive integer orbit]]. Its premise is
[[theory/g2_divergence/L4404_integer_hardy_quotient_rationality/_index|L4404's
integer-polynomial Hardy quotient criterion]]. Both consumers remain at
author standing. Their focused examination returned refutation-failed for
the frozen consumer arguments; it supplied no grade and no uniform H2 bound.
No new verification standing is inferred here.

Conditionally on those held consumers, this supplier excludes every
divergent positive H2 orbit, which is
[[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528's exact
bounded-depth full-pd target]]. Conversely, L528 makes every H2 orbit
bounded: an unbounded integer orbit has no repeated state, and therefore
leaves every finite set. A bounded orbit is eventually periodic. For
preperiod K and period p the comparison 1-s^p gives a uniform full energy
at most 2+2K+4p, hence a uniform W bound. Therefore the unrestricted supplier
is equivalent to L528 at the stated consumer standing. It is not a strictly
weaker keystone and has no independently confirmed weaker status.

[[theory/g2_divergence/L10293_finite_signed_refund_charges/_index|L10293
constructs finite energies A_j with 0<=log A_j-W_(N_j)<=2^(-j-2)]].
Its valid charges have bounded partial sums if and only if these A_j are
bounded (the cumulative slack is bounded and all A_j>=1). The unresolved
input is exactly a source-dependent bound on their cumulative unpaid
signed update, or equivalently the estimate in this card. The universal
bound A_j<=2N_j+1+2^(-j-2) is insufficient.

## Restricted targets and controls

The ordinary-source GE_bin target excludes a single positive integer orbit
whose parity word is an infinite concatenation of 1101110 and 1110110.
The other retained ordinary-source exclusions concern 110/101 and
11110111000/11110110100. Their separate suppliers have the same prediction
gain requirement on those original orbits; none is proved by finite lifts.
[[theory/g2_divergence/L10297_bounded_run_block_z_reductions/_index|L10297
puts these three families inside H2 and gives the two generalized Z-number
implications]]. It does not supply any nonexistence assertion.

The complete optimizer and refit are valid for both native 3x-1 and 5x+1.
Positive signed cycles are accepted, and finite five-map histories prove
no divergence. The ternary 3/4 versus quinary 5/4 spatial-resolution margin
has not been turned into an estimate on (2), on the true weighted Schur
complement, or on the cumulative refunds. The finite ternary pd horizon
only permits source-dependent checkpoint verification; it is not a mass
bound either. An estimate using neither original-source integrality nor
a ternary arithmetic distinction would be missing the essential input.

The [[theory/g2_divergence/L10298_joint_schur_reset/_index|joint endpoint Schur construction]]
retains the complete changing weight and every native head before restriction.
Its exact finite-cover determinant is another representation of this same
open supplier. [[theory/g2_divergence/L10301_head_curve_cancellation/_index|Source4's
linear cancellation]] precludes bounding the separated head and curve sums.
The source-height constraints of
[[theory/g2_divergence/L10302_fixed_source_code_height/_index|L10302]] do not
supply the required bound. These are author-scope statements and do not
alter the standing or full scope of the held consumers.
