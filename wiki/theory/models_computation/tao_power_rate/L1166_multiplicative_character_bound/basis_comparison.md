---
name: theory/models_computation/tao_power_rate/L1166_multiplicative_character_bound/basis_comparison
title: Oscillation, additive transport and multiplicative averages
desc: Fine oscillation dominates every surviving character; changing basis or using energy on a multiplication-by-two line does not remove the actual additive phase gap.
tags: []
sources: []
created: 2026-10-24T17:53:25Z
updated: 2026-10-24T17:53:25Z
---

# Oscillation, additive transport and multiplicative averages

***

For a complex measure lambda on Z/3^n, let P_(m,n)lambda be its
projection modulo 3^m followed by uniform lift, and put
Osc_(m,n)(lambda)=||lambda-P_(m,n)lambda||_1.
Every additive character of conductor greater than 3^m averages to zero
on each lifted fiber. Thus

    |hat(lambda)(xi)|<=Osc_(m,n)(lambda)               (1)

for every such character, by pairing with lambda-P_(m,n)lambda.
This argument is valid for complex measures. The untwisted primitive
case is already the observation in Tao's Remark 1.18; it is not a new
lower bound. The [[../library/tao_2019_almost_all_orbits/remark_1_18|source account]]
identifies that source; the proof of (1) is included here.

On the units, additive fibers r+3^mZ equal multiplicative fibers
r(1+3^mZ), for m>=1. The same argument bounds every multiplicative
character of conductor greater than 3^m by the oscillation.
The oscillation is not made smaller by changing the character basis.

For the size-twisted Syracuse measures, a bound
Osc_(m,n)<=C exp(-c m), uniform in n>m and in the twist, implies
the primitive joint Fourier hypothesis by taking m=n-1 for n>=2;
the single bounded level n=1 is absorbed into the constant.
Conversely [[theory/models_computation/tao_power_rate/L1150_twisted_mixing_power_density/_proof|the Fourier-to-oscillation argument]]
derives such exponential oscillation from the joint hypothesis.
This does not identify untwisted Fourier decay with joint decay, and
does not rule out a direct bound for a special smaller class of tests.

## Exact additive transfer and its relaxation

For N=n-k, define at the original conductor

    c_k(A;xi,tau)
       =E[e(-xi Y_k/3^n)exp(i tau A_k)1_(A_k=A)].

Independence gives

    Phi_n(xi,tau)
       =sum_A c_k(A;xi,tau)Phi_N(xi 2^(-A),tau).      (2)

The actual head phase remains in this equality. Dropping it gives the
height-transport inequality modeled by
[[theory/models_computation/tao_power_rate/L1164_height_transfer_countermodel/_index|L1164's counterexample]].
That counterexample does not apply to every argument using (2).

The powers of two run through all units modulo 3^N with period
P_N=2*3^(N-1). Parseval gives the counting bound

    #{r mod P_N: |Phi_N(xi 2^(-r),tau)|>=eta}
       <=T_N eta^(-2).

This bounds a whole cycle, whereas the geometric height law samples a
short, concentrated part of it. Uniform energy and height transport do
not supply exponential decay on that part.

For comparison, the unproved bound max P(Y_N=y)<=C2^(-N) alone would
give a weak polynomial argument: choose N=ceil(log_3(5n))+1,
k=n-N, so heights below 4n occupy distinct line positions. The
negative-binomial largest atom is O(k^(-1/2)), whence

    |Phi_n|<=eta+C T_N eta^(-2)k^(-1/2)+exp(-c n).

Using T_N<=C(3/2)^N and optimizing eta gives exponent
(1/2-log_3(3/2))/3, approximately 0.0436. This is conditional and
weaker than Tao's recorded superpolynomial estimate. It does not
advance the exponential input; its role is to expose where the phase
information was lost.
