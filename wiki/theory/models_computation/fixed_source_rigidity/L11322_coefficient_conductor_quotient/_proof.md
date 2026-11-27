---
name: theory/models_computation/fixed_source_rigidity/L11322_coefficient_conductor_quotient/_proof
title: "L11322: Coefficient conductor and the continuous quotient — proof"
desc: "At a fixed exact contact space, fully refunded coefficient valuation approaches a continuous radial price without extending native contact."
tags: []
sources: []
created: "2026-10-30T03:38:30Z"
updated: 2026-10-30T03:49:24Z
---

# L11322: Coefficient conductor and the continuous quotient — proof

***

All definitions and the entire available prefix are as in the statement.
The positive weights make w a norm on U_R. The rank-two assumption
makes F surjective. Minimizing w on a fiber is a coercive rational
linear program, so its minimum exists and has a rational minimizing
lift when the target is rational. The quotient Q is a norm on R^2.
Its minimum on v=1 exists, and the equivalent rational linear program
with only the value constraint gives a rational minimizer x_* and lift.

The k exact digit contacts imply q^k divides Phi for integral rows:
sum their k-step recurrence identities to get
q^k sum lambda_j y_(j+k)=p^k Phi. Thus F sends integral contacts to Z^2.
For rational rows, the full original affine pair is

    (u, 2^K0 v-n u) when F(lambda)=(u,v).             (1)

Indeed 2^K0 v=h q^R Phi. Expanding every state using
q^j y_j=p^j y0+C_j gives its first coordinate and (1), with all carries
retained. This identity is before any clearing or refund.

## Clearing and the actual conductor

Choose an odd integer u_t with |u_t-2^t x_*|<=1. By homogeneity and the
triangle inequality,

    r_U <= Q(u_t,2^t)/2^t
        =Q(u_t/2^t,1)
        <=r_U+C_U |u_t/2^t-x_*|
        <=r_U+C_U 2^(-t).                           (2)

Choose a rational minimizing lift of (u_t,2^t), and let D be its least
positive coefficient clearing denominator. After clearing, its original
pair is D times

    (u_t, 2^(K0+t)-n u_t).

This pair is primitive because u_t is odd. Hence the entire original
affine gcd is exactly D, even if D is even. The primitive value is
exactly 2^(K0+t); no ambient-conductor shortcut is used.

The cleared row is also coefficient-primitive. If its coefficient
content is c, division by c leaves an integral contact. Since F takes
such contacts to integral images, c divides both D u_t and D 2^t,
and therefore c divides D. But least clearing makes c and D coprime.
Thus c=1. Dividing the state bill h q^R D W by the full gcd D gives
exactly the price in (2), after normalization by 2^(K0+t).

For any lambda with positive Phi,

    w(lambda)/(odd(h)Phi/q^k)=W/Phi>=1.

Eliminating the unconstrained slope therefore identifies
r_U=min_(Phi>0) W/Phi>=1. Taking t to infinity in (2) gives the stated
infimum. The lower bound is valid for the genuine infinite 3/2 control
as well; this is not an exclusion theorem.

## Fixed conductor and refinement

If u,v are odd coprime integers, the same argument gives primitive
value 2^K0 v and exact valuation K0. Minimizing Q over odd integer
images is a separate problem from (2). A minimizing image is coprime:
otherwise dividing by a common odd factor would lower its norm.
Refining types enlarges U, so Q decreases pointwise at the same source,
window and conductor. It does not assert contraction as the window grows.

The [[research/models_computation/source_arithmetic_tools/rigidity/type_refinements/quotients|complete finite quotient calculations]]
retain exact odd-image minima, continuous radial values and a fully paid
5-integral native example. The additional valuation in (2) is supplied
by coefficient choice. No rate in the native contact length, no uniform
shift constant depending only on the original, and no true-root credit follow.
