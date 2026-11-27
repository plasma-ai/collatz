---
name: theory/models_computation/tao_power_rate/L1160_determined_phase_reduction/phase_reading
title: Exact phase reading and its limits
desc: A global cutoff makes the binary blocks exact; local carry and sloping triangle exits require separate treatment.
tags: []
sources: []
created: '2026-10-24T15:42:17Z'
updated: '2026-10-24T15:42:17Z'
---

# Exact phase reading and its limits

***

Fix `n>=1`, `0<xi<3^n`, `3` not dividing `xi`, and
`1<=j<=n`. Put `N=n-j+1`, `Q=3^N`, and

    omega=-xi/3^n in Z_2,
    z_A=(-xi/Q mod 2^A),       c=(xi 2^(-A) mod Q).

The least representatives satisfy

    c/Q=z_A/2^A+xi/(Q 2^A) mod 1.                    (1)

This follows because `Q z_A+xi` is divisible by `2^A` and its quotient
reduces to `c` modulo `Q`. The circular error is at most
`xi/(Q 2^A)<3^(j-1)2^(-A)`. Thus if this error is at most `epsilon`,
a proxy phase farther than `2epsilon` from the integers certifies white.

Put `K=ceil(n log_2 3)`. For every integer `L>=1` and `A>=K+L`,

    floor(2^L c/Q)=floor(z_A/2^(A-L)).                (2)

Indeed `2^A>xi` makes the quotient in (1) lie strictly between zero and
`Q`, so no reduction modulo one remains. The difference between
`2^L c/Q` and `z_A/2^(A-L)` is positive and less than `1/Q`.
The fractional part of `2^L c/Q` is at least `1/Q`; subtracting that
smaller difference leaves the floor unchanged. For `epsilon=2^(-L)`,
the color is black exactly when the block is all zeros or all ones;
equality at the color boundary is impossible with this odd denominator.
In the paired law use `A=B_j-1` and conductor `n-2j+2`.

## A local cutoff does not make the block exact

Take `n=6, j=2, N=5, xi=347, L=8, A=11`.
Here `p=ceil((j-1)log_2 3)=2`, so `A=p+L+1`, yet

    xi=243+104,
    -347/243 mod 2048=7,
    -104/243 mod 2048=8,
    104*2^(-11) mod 243=1.

The length-eight blocks below height eleven are zero and one. The
actual phase `1/243` is white at `epsilon=1/256`, whereas the block
read from the unreduced numerator is zero. The positive word `(5,6)`
realizes the total height. Thus the local cutoff does not replace (2).

## The high part needs its carry

For `z=2^q H+r` in `Z_2`, with `0<=r<2^q`, one has exactly

    high_q(3^t z)=3^t H+floor(3^t r/2^q).

A zero run on `[s,q)` gives `r<2^s` and hence no carry only while
`3^t 2^s<=2^q`. A run of ones instead gives the high part
`3^t(H+1)-1` before its corresponding crossing. Paired columns replace
three by nine. The low `K` bits of `omega` determine `xi`, but for a
fixed frequency those bits are deterministic; this injectivity is not
an independence or probability-cost assertion.

## A marked path can leave below the top

At `epsilon=1/256`, take `n=10`, `xi=896` and `b_1=b_2=3`.
The first marked point `(1,3)` has numerator `224=2^5*7` and phase
`224/59049<1/256`. Its remaining vertical depth is five and its top
is eight. The second marked point `(2,6)` has phase
`28/6561=252/59049>1/256`, despite its height six being below eight.
It leaves through the sloping edge. The stopped exploration's rule of
waiting until the top is crossed does not assert continued blackness.

For arbitrarily small fixed `epsilon`, the same construction works once
`n` is large: choose `r` divisible by sixteen and prime to three with
`(8/9)epsilon 3^n<r<=epsilon 3^n`, and set `xi=4r`.
The second phase is `9/8` of the first, while the first top exceeds six.
This refutes deterministic blackness below the top, not a probabilistic
top-exit estimate or the conditional stopped-crossing mixing bridge.
