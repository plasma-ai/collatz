---
name: theory/models_computation/growing_burst_arithmetic/L11606_joint_zero_native_lift/_proof
title: "Proof of L11606"
desc: "Complete author argument at the stated scope."
tags: []
sources: []
created: 2026-10-29T12:10:00Z
updated: 2026-10-29T12:10:00Z
---

# Proof of L11606

***

All spaces in the rank argument are over Q. Saturated integer kernels span their rational nullspaces. Let F=(Gamma,s). If R vanishes on J=ker(F|K), it factors through F: R=u Gamma+v s on K. When R is nonzero, its kernel cuts the image of F to dimension at most one. Consequently rank(F|K')=2 forces R|J nonzero. A rational vector with nonzero residual can be cleared to an integer one. This proves the exhaustive existence alternative, including the case R|K=0.

The displayed ell makes ell R(a)/R(v) an integer and is the smallest positive multiplier for this chosen companion. Substitution gives R(a')=0 and T a'=0. Since both functionals vanish on v, Gamma(a')=ell Gamma(a) and s(a')=ell s(a). No sign cancellation in Gamma is possible.

The exact native recurrence is

    2Y_(j+1)=3Y_j+d_j,       g_(j+1)=3g_j-2d_j.

For a row annihilating L+1 digit windows, iterate the first identity to get 2^(L+1)z_(L+1)=3^(L+1)s(a'). The endpoint is integral and 2,3 are coprime, so the asserted conductor divides s(a'). The second identity gives the corresponding endpoint direction. The source is unchanged throughout; these are the actual parities of that positive integer, not a freely selected tape.

The feasible rational affine space R(v)=1 in J is nonempty. The positive weighted l1 norm is coercive, so it attains a minimum. Splitting coordinates into positive and negative parts makes this a rational linear program; a rational optimal vertex exists. Clearing all denominators and then primitive content preserves B(v)/|R(v)|=Q_R. The triangle inequality gives

    B(a') <= ell B(a)+ell |R(a)|Q_R.

Divide by 2^(L+1)ell|Gamma(a)| to obtain the price inequality. Dividing a' by its content changes both functionals by the same factor and preserves its homogeneous price. The primitive row still satisfies every window equation, so its conductor follows anew from the recurrence; no conductor factor is silently canceled.

## Preserving only the source value and repairing the full fiber

For comparison, put K0=K intersect ker s. If R(K0)=tZ with t>0, a generator v with R(v)=t gives the same formula with ell=t/gcd(t,R(a)). This preserves s but can alter Gamma. Its exact upper bound is

    P_new/P_old <= (1+alpha)/(2|1-eta|),
    alpha=|R(a)|B(v)/(t B(a)),
    eta=R(a)Gamma(v)/(t Gamma(a)),

provided eta!=1. If R(K0)=0 and R(a)!=0, R is a nonzero multiple of s on K, so s vanishes on K' and the joint rank is at most one. If the joint rank on K' is two, there is an integer h in K' intersect ker s with Gamma(h)!=0. Otherwise Gamma would be a multiple of s on K', contradicting that rank.

Any fixed-value representative a0 can then be repaired by a0+Jh. Given 0<epsilon<1, take a positive integer J with

    B(a0)<=epsilon J B(h),
    |Gamma(a0)|<=epsilon J |Gamma(h)|.

The reverse triangle inequality and norm triangle inequality yield

    P(a0+Jh) <= (1+epsilon)/(1-epsilon) P(h).

This repairs a poor representative in its entire fixed source-value fiber. The price of h is still an input. The joint-zero construction removes the eta denominator exactly; it does not bound the new alpha.

## Width growth and the missing amortization

Adding a new original column embeds an old row by prepending zero. Its old windows and functionals are unchanged. Adding conductor windows invokes the preceding extension. If an exceptional rank interval is followed by rank two after width growth, a new useful initial row may be needed. A sufficient bound for the directional consumer is a single finite C(n_0) bounding, for every prefix of every relevant continuation segment I,

    log2 P(a_I) + sum_j [log2(1+alpha_j)-1] <= C(n_0).

The sum is within that segment; unrelated restart costs need not be summed together. The initial prices must nevertheless be bounded uniformly, unless dense low-rank scales themselves supply the existing exceptional alternative. Finite existence and rational saturation provide neither bound.

The same finite argument works with the actual updates 2Y'=mY+c d and g'=mg-(m-1)d for odd m and odd c, while all retained path weights are positive. Thus it is consistent with positive 3x-1 and 5x+1 cycles; it is not by itself an exclusion mechanism specific to 3x+1. The exact checker includes those cycles, a finite five-map prefix, a long Mersenne burst and primitive short-chain rows, as well as the original 27 and 837799 instances.
