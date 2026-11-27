---
name: research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/native_borders
title: "The mixed native border and its unpaid future mean"
desc: "The exact simultaneous recurrence, a failed maximum principle, and the source magnitude still needed after telescoping."
tags: []
sources: []
created: 2026-10-28T20:54:43Z
updated: 2026-10-28T20:54:43Z
---

# The mixed native border and its unpaid future mean

***

Use the ordinary shortcut orbit of one positive integer n_0. With S_j its number of odd steps, set g_j=3^(j-S_j), Y_j=g_j n_j and d_j=epsilon_j g_j. The two exact updates are

    2Y_(j+1)=3Y_j+d_j,   g_(j+1)=3g_j-2d_j.

Let H_l(j) be the l by l Hankel determinant of d starting at j, and D_l^u(j) the determinant whose first l rows are the corresponding d rows of length l+1 and whose last row is u_j,...,u_(j+l). [[theory/models_computation/growing_burst_arithmetic/L8207_mixed_native_borders/_index|The mixed border identity]] gives, with G_l=D_l^g and E_l=D_l^Y/2^l,

    3U_(l+1)(j)H_l(j+2)
      =H_(l+1)(j)U_l(j+2)-H_(l+1)(j+1)U_l(j+1)

for both U=G and U=E. The integer cofactor row annihilates d for l transitions, so 2^l divides D_l^Y. The identity holds even at zero minors; ratios are used only where their denominators are nonzero.

The ratio E/G is an affine interpolation, but its weights can have opposite signs. [[theory/models_computation/growing_burst_arithmetic/L8208_convex_border_interpolation/_index|The exact original27 witness]] at j=3,l=11 has weights -12920017/8560 and 12928577/8560. It sends 9733/187 and 1983/37 to 9551/4. Its positive normalized bill is 699040711/40960, not its signed value. This refutes a convexity or contractive local update, not a source-dependent cofinal price bound.

## Aggregate repair

Let a_s be the signed cofactor row defining G_l(j). Exact transport gives

    sum_s a_s g_(j+l+s)=3^l G_l(j),
    sum_s a_s Y_(j+l+s)=(3/2)^l D_l^Y(j).

Hence

    E_l(j)/G_l(j)=sum_s w_s n_(j+l+s),
    w_s=a_s g_(j+l+s)/(3^l G_l(j)),   sum_s w_s=1.

This is the actual multistep signed mean, without multiplying one-step absolute-weight bounds. In the same witness its total variation is 3754157/65610, while the one-step total variation is 12924297/4280. Even bounded variation would leave the future n values unpaid. These are all values of the unchanged source, and hypothetical divergence makes them grow.

For b=N+1, L=floor(3N/4), K=ker(d_(k-i)), define Gamma=sum a_i g_(b-i), s=sum a_iY_(b-i), B_Y=sum |a_i|Y_(b-i). The remaining target is a row with

    Gamma!=0,   B_Y<=C(n_0)2^L|Gamma|

on the required cofinal rank-two scales. Equivalently, [[theory/models_computation/growing_burst_arithmetic/L8202_normalized_directional_optimum/_index|L8202 requires a lower bound for the exact weighted dual distance]]. The lower-bound consumer B_Y/(2^L|Gamma|)>=mu_N/R_N is already known. With author-standing L6000, R_N is bounded on a divergent source and mu_N tends to infinity. No upper bound is supplied by the border identity or its aggregate repair.

The complete source bank remains 2^j n_j=3^S_j n_0+B_j. Set v_j=a_(b-j)g_j2^(b-j). Then

    A_o n_0+B_o=2^b s,
    sum_j |v_j|(3^S_j n_0+B_j)=2^b B_Y.

Every denominator is cleared before primitive reduction. Neither that reduction nor the normalization D_l^u/q^l=(-1)^l H_(l+1)^u/R^l supplies an additional conductor or a discount on the normalized price.

## Controls and next link

The carry cancels from the mixed identity, so it also holds for the actual 3x-1 cycles from 5 and 17 and the actual 5x+1 cycles from 1 and 13. These and the ordinary sources 27 and 837799 are replayed exactly. The identity alone has not used the positive-one distinction needed for the target.

[[theory/models_computation/growing_burst_arithmetic/L8213_native_gamma_point_identification/_index|Native Gamma and polynomial-point evaluation have different kernels]]. At original27,N=24 one integer kernel row has Gamma=0 but A(1/3)!=0; another has A(1/3)=0 but Gamma=162. Both failures also occur at original837799,N=80. Binary factor removal therefore cannot simply be substituted for joint native saturation.

The maximum-principle route is false. The aggregate identity is proved, and its required source-magnitude bound is unknown. The credible next link is a direction-specific construction for the joint native quotient, with the original positive bill as its objective. Any such construction must pass these fixed-source counterexamples and the signed/quinary controls before a global claim is made. This page supplies no interface to content_crosslevel, variable_gap, pair_trace_r5 or positive-boundary occupation.
