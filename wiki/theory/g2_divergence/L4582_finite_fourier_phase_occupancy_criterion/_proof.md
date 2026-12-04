---
name: theory/g2_divergence/L4582_finite_fourier_phase_occupancy_criterion/_proof
title: "Proof: Direct-window and finite Fourier criteria for phase occupancy"
desc: "A direct maximum suffices at a fully charged phase scale; a finite Fejer criterion implies that maximum with an explicit smoothing error."
tags: []
sources: []
created: 2026-10-28T14:45:00Z
updated: 2026-10-28T14:45:00Z
---

# Proof: Direct-window and finite Fourier criteria for phase occupancy

***

## Direct maxima and phase weights

Let c_d(t) be the vector of parities of the first d ternary digits of
frac(t). Put W_v(t)=(-1)^(v.c_6(t)) for v in F_2^6, and write a_v(k)
for its period-one Fourier coefficients. Ternary endpoint choices
affect only null sets.

The moment hypothesis of L4578 is used only to control a maximum.
A direct maximum has the following separate sufficient implication.

On each actual clock sector let f_s(y) be the six-digit common-zero
indicator and g_s(u)=f_s(u/2^M). Suppose one common U>0 and beta<2/5
satisfy, for every real x and every sector,

    integral_x^(x+U) g_s(u) du <= beta U.             DM

This is an actual coherent, all-offset hypothesis. There is no assumption
of independently chosen affine offsets, and no surrogate period is inserted.
Tiling an interval [a,t] gives

    integral_a^t g_s(u) du <= beta(t-a)+U.

Integration by parts then proves

    integral_a^b g_s(u) du/u <= beta log(b/a)+U/a.

There are at most M+1 sectors and their left u endpoints are at least H.
Their logarithmic lengths sum to log3. Therefore

    phase mass <= beta+(M+1)U/(H log3).              DM-consumer

In particular the weaker direct target

    DM with beta=1/3,
    H >= 20(M+1)U,

gives phase mass <1/3+1/20=23/60<2/5. Unlike RM this requires neither
centering nor a moment p comparable to M, and it does not require U>=M
or U<=2^(M-1). If U is polynomial or otherwise affordably charged,
h=ceil(log_3(20(M+1)U)) is the sufficient refinement, uniformly in
R>=1 when H=3^h R. Seven refinements are still needed for six digit layers;
their complete original-source and coefficient costs stay in the bank.

This is an occurrence estimate. It does not supply the selected nonzero
primitive original form needed for integer exclusion.

The distinction from RM is real at the functional level. Take the
period-one indicator of [0,w/3), w=9/256, and p=8. Its moving maximum
is 1/3 and its mean is 3/256<=64/729. On a set of length 2w/3 the
moving average is exactly 1/3, so

    integral |h_w-mu|^8 >= (2w/3)(1/3-mu)^8 >16^(-8).

Thus DM can hold when RM fails. This is an explicitly generic indicator,
not a legal-clock counterexample to RM. It establishes only that the
weaker sufficient condition need not reconstruct the stronger one.

## A finite Fourier sufficient condition

It is possible to state the remaining condition with a finite sum and a
uniform smoothing price. This prevents an unexamined Fourier tail from
being counted as part of a successful test.

On one actual sector set r=|S| and alpha_i=n_i/2^M. The normalization
gives 1/3<=alpha_i<=3. Let N=2^26 r^2 and let W_(v,N) be the order-N
Fejer mean of W_v, with Fourier coefficients

    a_(v,N)(k)=(1-|k|/N)_+ a_v(k).

Each W_v has variation at most 1458. The Fejer kernel K_N satisfies

    integral_(-1/2)^(1/2) |t| K_N(t)dt
       <=(1+2 log N)/(4N).

Indeed K_N(t)<=min(N,1/(4N t^2)); split the integral at 1/(2N).
The translation inequality for a function of bounded variation then gives

    ||W_v-W_(v,N)||_1 <=1458(1+2 log N)/(4N).

For any u-interval of length U>=1, the average of a nonnegative period-one
error evaluated at alpha_i u is at most (1+1/(alpha_i U)) times its period
mean, hence at most four times that mean. Both smoothed and unsmoothed
Walsh factors have modulus at most one, so telescoping each product shows
that replacing every row in the zero indicator by its Fejer mean changes
its average on **any** such interval by at most

    e_N=r*1458(1+2 log N)/N
        <1458*38/2^26 <1/1000.                    (FE)

For the elementary constant, log 2<7/10 and log r<=r-1 give
1+2 log N<38r. The period means differ by no more than the same bound.
This price depends on r, not exponentially on the clock span M.

Write the resulting finite trigonometric polynomial as

    F_N(u)=sum_omega C_N(omega) exp(2 pi i omega u),
    C_N(omega)=1/64 sum_v
        sum_(|k_i|<N, sum_i k_i alpha_i=omega)
             product_i a_(v,N)(k_i).

The inner sum is over every representation of the same physical frequency.
For any length-U interval, the direct maximum above is therefore implied
by the finite actual-sector estimate

    W_N(U):=sum_(omega!=0) |C_N(omega)|
                   min(1,1/(pi U |omega|))
       <=1/3-64/729-1/500.                         (FW)

The proof uses the exact interval integral of each exponential, the full
period bound mu<=64/729 from the sixfold conditional law of L9433, and
at most 2e_N for the two comparisons. FW on every sector would give DM
and its original price H>=20(M+1)U.

This reduction removes an infinite-tail ambiguity, but does not make the
finite sum small or cheap to evaluate. Its support can still have on the
order of 2^M distinct frequencies in a bounded physical frequency range.
The same-frequency sums in C_N are essential. The alias family in the
linked resonance account shows why counting isolated primitive directions
is insufficient. A termwise absolute tensor
sum is a valid upper bound, but no useful uniform bound on it was obtained.
The affine models L4580 and L4581 illustrate ways to combine these
representations; neither proves FW on the actual clock.

As a general fallback, Parseval gives the honest original-series tail

    sum_(|k|>K) |fhat(k)| min(1,2^M/(pi U |k|))
       <= (2^M/(pi U)) sqrt(2 mu(1-mu)/K).

Thus the variation tail used in the earlier finite Fourier diagnostic is
not the only available bound. This fallback still requires a cutoff of
order 4^M/U^2 at fixed error if one only uses the uniform mean bound.
It does not provide an affordable all-support estimate for Q. The smoothing
price is proved, but FW remains an open input.
