---
name: theory/models_computation/growing_burst_arithmetic/L8186_native_cumulative_volume_bound/_refutation
title: "L8186: Native cumulative multiplication-volume bound \u2014 argument"
desc: "Exact argument and limitations at author standing."
tags: []
sources: []
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T02:57:58Z
---

# L8186: Native cumulative multiplication-volume bound — argument

***

The statement fails on a single positive original with a noncontracting
literal prefix. Set m=12 and prescribe the binary paired word

    010110110101010010010000.

A zero means complete bursts (k,e)=(3,1),(2,1); a one means
(2,1),(3,1). The original and its integer chart are

    x_0=7658133283591074816575985773707675714087578667039399,
    y_0=24463481322582600108506621221566186308890876297486976.

They obey 115 x_0=36 y_0-251 and y_0=106 mod115. Every one of the
48 complete conductors is checked by the literal shortcut map. All 168
literal inputs and the final endpoint are at least x_0. The next endpoint
has its actual conductor; it is not silently prescribed by the binary word.

Write P=243, Q=128, lambda=Q/P, v_j=34+9 epsilon_j. Reconstructing q
from the actual endpoints gives

    u_j=q_(2j+2)-q_(2j)=c lambda^j v_j,
    c=4/(P*2^k_0), k_0=3,
    det(v_(1+i+j))_(i,j<12)=-3985394570343.

The native good minor differs from this nonzero minor by nonzero row
and column scales. Thus every required kernel has the stated rank.

For each t=0,...,10, let n=22-t and choose any rational basis B_t of

    {r: deg r<=n, sum_i r_i v_(n+h-i)=0, h=1,...,t+1}.

This is the span of the actual next kernel, because each weighted native
constraint differs by a common nonzero row scale. Let M multiply a
polynomial by Pz-Q. The exact squared normalized volume factor is

    R_t=det Gram(M B_t)/(P^(2 dim B_t) det Gram(B_t)).

This ratio is invariant under a rational basis change. Consequently a
rational RREF basis suffices: one need not assert that it is an integral
basis or saturate it. The dimensions sum to 132=12*11; the terminal zero
kernel contributes 1. Exact rational arithmetic gives

    product_(t=0)^10 R_t < 1.

The complete reduced fraction is retained as `ratio_squared` in
`wiki/research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/evidence/assets/native_cumulative.json`.
Its logarithmic square root is approximately -0.0624822 bits. The replay
computes every RREF kernel and Gram determinant from the binary input,
checks the displayed integer minor, and compares the numerator and
denominator as integers. The decimal is not the witness inequality.
Taking positive square roots proves product gamma_t<P^132.

## Scope and controls

This refutes the universally quantified finite native bound, including its
noncontracting-prefix restriction. It is neither a divergent orbit nor a
refutation of an estimate restricted to a hypothetical infinite divergent
source. A dimension-dependent loss and a source-relative height estimate
remain distinct possible inputs.

The replay also closes the actual positive 3x-1 cycles through 5 and 17,
and 5x+1 cycles through 13 and 17. Their normalized homogeneous return
ratios are respectively 8/9, 2048/2187, 128/125 and 128/125. The signed
cycles lack the positive real-limit premise; the quinary cycles lack its
finite real-limit premise. No finite control trace is called divergent.

The witness was obtained by a finite targeted search over balanced words.
Only its mathematical input, exact rational product and direct RREF replay
are needed. This is author evidence, not an independent verification tier.
