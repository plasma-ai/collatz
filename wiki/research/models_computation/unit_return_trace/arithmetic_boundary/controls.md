---
name: research/models_computation/unit_return_trace/arithmetic_boundary/controls
title: "Controls and finite-precision failures"
desc: "Exact lattice controls, finite truncation witnesses and numerical diagnostics."
created: "2026-10-27T21:42:00Z"
updated: 2026-10-27T21:59:39Z
---

# Controls and finite-precision failures

***

## Controls and the integral lattice

Any genuine cycle of length r with total dyadic exponent A gives, directly from
the density recurrence, h_(k+r)(y)>=W h_k(y) at its phases, where

    W=(2m)^r/3^A.                                             (8)

The weights, not observed fixed-point counts, define this relation. Here h_k and the inverse operator are those of [[theory/models_computation/unit_return_trace/L8129_arithmetic_density_boundary/_index|L8129]], beta is the stated discount and s=log_2(3).

| profile | r,A | W |
| --- | --- | --- |
| terminal plus three | 1,2 | 2/3 |
| rational 19/5 profile | 3,5 | 8/9 |
| rational 5/7 profile | 2,4 | 4/9 |
| either requested plus-five cycle | 3,7 | 1000/2187 |
| minus-three cycle at 5 | 2,3 | 4/3 |
| minus-three cycle at 17 | 7,11 | 128/81 |
| positive rational (319,485,367,557,421)/13 | 5,8 | 32/27 |

For the minus controls h is defined with sigma=-1. Their exponential lower
bounds are compatible with the observed densities and refute extending the
finiteness premise to that sign. The sign matters again in the height packing
estimate in [[theory/models_computation/unit_return_trace/L8130_subcritical_green_criterion/_proof|L8130]]. For plus five the constant lambda_5=5^s/10 is greater
than one; the corresponding Green incoming estimate cannot contract. In fact the packing argument in [[theory/models_computation/unit_return_trace/L8130_subcritical_green_criterion/_proof|L8130]]
unconditionally proves convergence of its discounted series at positive odd
integers. It thus retains both known cycles even when the corresponding Green
series is finite.

The rational fixtures still have their original least unit-input denominators
5 and 7. They are not made integral by this construction. The additional positive
rational five-cycle has W>beta^5 for beta=1001/1000, so its Green sum diverges at
its rational phases. Thus finiteness must not be asserted for all positive
rational or 3-adic points.

There is a stronger explicit integrality control wholly above the finite
exception range. Take r=306, A=485 and

    a_j=floor((j+1)A/r)-floor(jA/r),  Q_j=2^a_j.

The exact rational unit odometer has every coordinate nonintegral and its range
is strictly between 72058 and 143791. Its denominator is prime to six. All
306 phase equations are checked, and W=6^306/3^485>(21/20)^306 by integer
comparison. Its Green sum therefore diverges at these positive rational points.
The required distinction is the original integer lattice, not positive real
height alone.

For threshold ten, the missing predecessor of 31 is exactly 103: 3*103+1=10*31,
and no exponent a has 2^a=10. The genuine dyadic operator sends 103 to 155.
If the control's actual transition is restored with the analogous weight
6/10^s, its nine-cycle has weight 6^9/20480^s>(1001/1000)^9; its modified Green
series diverges. This inequality is checked by integer powers using s<317/200.
The modified operator lacks the dyadic cyclic-convolution law of L8129. Dropping
that extra edge would not be a valid proof about the control. The larger finite
exception check would also fail on its cycle through 31.


## Finite precision and truncated correction

The standalone exact convolution supports depths 10,9,6 for plus three, minus three and plus five. The default evidence checks rigorous fixed-point bounds for plus three through depth 15. At each level the constructed lower integers L and error E obey

    L/2^40 <= h_k <= (L+E)/2^40.

A forty-term integer-floor convolution has a separately bounded geometric tail;
the error satisfies E_new=3 E_old+2+ceil(3 max(L)/3^40). The checker compares every residue through k=7 with exact rational densities. At k=15 the absolute density
error is less than 0.000019576. This certifies densities, not the subsequent
floating-point power evaluations in the diagnostic table.

Write G_K=sum_{k=0}^K beta^(-k)h_k and g_K(y)=G_K(y)/(y+1/3)^s. The four height calibrations are H=255,1023,4095,16383. For beta=1001/1000, N=11 and K=15, the numerical numbers of negative incoming
drifts at the four heights are 1,13,32,109. The failure is not only numerical:
the genuine edge 167->251 has g_15(167)>g_15(251), so H=255 already refutes this
truncated certificate. The evidence gives

    G_15(167)/G_15(251) > 89352973/125000000,
    (89352973/125000000)^10000 > (251/377)^15849,
    2^15849 < 3^10000.

These integer comparisons prove the reversal exactly. At the stronger discount
beta=21/20 and N=1025, K=15 still has 20 and 159 numerical negative drifts at
H=4095 and 16383. The smaller two heights have no vertices in this restricted
domain; they are covered by the separate finite exception check, not a zero-drift
claim. Increasing the discount repairs the analytic acceptance condition, but
does not turn the tested finite truncation into a certificate.

There is also no height-independent bound on the densities. For

    y_k=2*3^k-1,

k inverse branches with a=1 are positive odd integers, with jth predecessor
2^(j+1)*3^(k-j)-1. Each has density weight two, so h_k(y_k)>=2^k. These are
moving positive heights, not a counterexample to a fixed-y convergence claim.
In particular a global bound G_beta(n)<=C(n+1)^t would require
t>=log_3(2/beta). The evidence checks this exact family as well.
