---
name: theory/models_computation/L12893_current_letter_kernel_collapse/_proof
title: "Proof of L12893"
desc: "Binary power-load elimination reduces the two offset states to scalar maps."
tags: []
sources: []
created: 2026-10-30T00:29:22Z
updated: 2026-10-30T00:29:22Z
---

# Proof of L12893

***

**Verification record.** This is an author-recorded proof. Its exact finite arithmetic is checked by the adjacent evidence entry point. No independent review, external theorem or formal verification is asserted.

## Kernel convention

The source satisfies 2^a_i x_(i+1)=3x_i+1. Put

    t_i=K+2^a_i rho_(a_(i+1))-3rho_(a_i)=2^d_i,
    y_i=(K*x_i+rho_(a_i))/2^d_i,
    b_i=a_i-d_i+d_(i+1).

The kernel equation gives 2^b_i y_(i+1)=3y_i+1. Both target counts
are unchanged. The theorem assumes b_i>=1 and all four source pairs occur.
Offsets depend only on a_i; larger context windows are outside its scope.

## One-letter context kernels add no resonant coverage

Suppose the source has all four pairs 11,15,51,55 and a common affine slope
K, with offset rho_1 or rho_5 depending only on the current source letter.
Let the kernel's power loads on these four pairs be A,C,D,B respectively.
The consistency equations are

    K-rho_1=A,
    K+2rho_5-3rho_1=C,
    K+32rho_1-3rho_5=D,
    K+29rho_5=B.

They imply

    16A+B=16C+D,
    60K=87A+2B-29C.

Uniqueness of the binary expansion of a sum of two powers of two gives
exactly two cases: (C,D)=(A,B), or (C,D)=(B/16,16A).

Normalize A=1 by scaling K, offsets and loads together, which leaves target
labels unchanged, and write B=2^q.

In the first case rho_1=rho_5=(B-1)/30 and K=(29+B)/30. This is the
[[theory/models_computation/L12888_ordinary_context_smoothing/_index|scalar construction with its exact ordinary-recovery guard]]. Positive native target exponents at both
source transitions force 0<=q<=4. Smooth coefficients require q=0 modulo 4,
so the smooth cases are the identity (q=0) and a forward shift (q=4).

The second case has

    K=(464+B)/320,
    rho_1=(144+B)/320,
    rho_5=(11B-16)/320.

Its target is the forward shift of the scalar construction with high/low
load ratio B/16: set K'=(464+B)/480 and rho'=(B-16)/480, and use

    K*x_i+rho_(a_i)=2^(a_i-1)*(K'*x_(i+1)+rho').

The power load is 2^(a_i-1) times the scalar load at the next source letter.
Positive target exponents force 4<=q<=8. Smoothness again requires q=0
modulo 4, leaving only a forward shift or two forward shifts.

Even allowing coefficients with denominator 5 adds no new source coverage:
the interior values of q in either case are exactly scalar suppliers and
require 5|(x_i+1). On the unsupplied resonant sources this guard fails.
Thus changing the reset center to the high-letter fixed point, while
retaining only the current-letter offset state, cannot repair the selector.
Longer contexts and a selected actual support remain outside this theorem.

## Why the native ranges are necessary

In the scalar case the normalized digit is 0 at a low letter and q at a
high letter. A 15 transition has target exponent 1+q, and a 51 transition
has exponent 5-q; both occur. Thus 0<=q<=4. In the shifted case the target
word is the scalar word shifted one phase, with high/low digit difference
q-4, so the same transitions give 4<=q<=8. These are derived bounds, not
an arbitrary finite search cutoff.

After normalization the only possible nonsmooth denominator is 5.
Since 2 has order 4 modulo 5, cancellation in (29+2^q)/30 or
(464+2^q)/320 requires q=0 modulo 4. At the endpoints the target is
respectively x_i, x_(i+1), or x_(i+2), so its complete maximum is unchanged.
In an interior scalar case rho=(2^r-1)/30, 1<=r<=3; an ordinary source
has 3|(x_i+1), since both source exponents are odd. Thus the remaining
ordinary-recovery condition is exactly 5|(x_i+1), as in L12888. The shifted
case has the same condition at the next phase. The source recurrence modulo
5 propagates this guard around the source.

The argument permits a rational K selected from the entire actual source.
It only restricts its offset dependence to the current letter and requires
all four pairs. It supplies no impossibility theorem for longer contexts,
selected supports omitting a pair, or a different kernel form.
