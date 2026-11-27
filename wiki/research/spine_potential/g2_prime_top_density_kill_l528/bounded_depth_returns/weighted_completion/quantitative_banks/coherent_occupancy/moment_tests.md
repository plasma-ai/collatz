---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/quantitative_banks/coherent_occupancy/moment_tests
title: "Exact moment tests and the remaining arithmetic structure"
desc: "Higher moments certify a local bound where variance does not; an explicit causal model prevents deriving the needed estimate from the one-point law."
tags: []
sources: []
created: 2026-10-28T11:54:18Z
updated: 2026-10-28T11:54:18Z
---

# Exact moment tests and the remaining arithmetic structure

***

## Exact finite comparison

For a period-one indicator of mean mu, set
h_w(t)=w^(-1) integral_t^(t+w) f(y)dy. Its 1/w Lipschitz bound gives

    integral |h_w-mu|^p >= 2w(max h_w-mu)^(p+1)/(p+1)

for even p>=2 and w<=1/2. This is the peak estimate used in
[[theory/g2_divergence/L4578_coherent_moment_occupancy_reduction/_index|the conditional growing-moment theorem]].

On the first M=12 sector, selected rows 0,3,4,6,7,12 have frequencies
4096,4608,6912,5184,7776,6561, with signed sum one. For their three-digit
zero indicator, mu=22759777/181398528. The exact moving maxima are:

| U, where w=U/4096 | Maximum | Second moment certifies less than 1/3 |
|---|---|---|
| 1 | 50888/177147 | no |
| 2 | 39356/177147 | no |
| 4 | 139463/708588 | no |
| 8 | 83657/472392 | no |
| 16 | 28202/177147 | no |
| 32 | 436531/2834352 | no |

The last maximum is below 0.155, so failure of this second-moment
criterion is not a large-occupancy counterexample. The criterion needs
variance proportional to w=U/2^M and loses too much on these examples.

Exact integration of the piecewise-linear moving average gives moments
of orders 2,4,8,16,32. At U=1, orders 16 and 32 certify maximum less
than 1/3; 2,4,8 do not. At U=8, orders 4,8,16,32 certify it, while
2 does not. Each certification is a rational inequality. The power-two
calculation agrees with the separate variance integration. On a half-circle
interval convolved with width 1/2, all five powers agree with the exact
centered moment 1/((p+1)2^p).

The five-row SIX-digit theorem also tests the proposed moment hypothesis
itself. Its unit-u moving averages and its mean all lie between zero and
3005/59049<1/16. Every positive integer-U average is an average of
these unit averages. Therefore its centered Lp norm is below 1/16
for every p>=1 and every positive integer U, on all five sectors.
This proves the moment condition for this support, not all supports.

## Conditional digit laws do not suffice

Take a lowest frequency m=2^M. Allow the higher target at layer l to be
an arbitrary function zeta_l of 3^(l+1)y mod 1, l=0,...,5. On
I=[0,1/1458], all six future maps are injective. Define zeta_l on the
image of I to equal the layer-l digit parity of m y, extending it
arbitrarily elsewhere. All six equations then hold on I.

Conditioning successively on the future still gives mu<=64/729,
because 3 does not divide m and either prescribed bit has conditional
probability at most 2/3. But for w<=1/2916, h_w=1 on an interval of
length at least 1/2916. Thus for p>=6,

    integral |h_w-mu|^p >= (1/2916)(665/729)^p > 16^(-p).

The last inequality holds already at p=6. This model satisfies the
one-point digit law but fails the required moments. The target functions
have not been realized by legal clock rows. Thus the repair must retain
the actual common frequency and offset structure at nearby phases;
arbitrary causal relaxation cannot supply it.

The exact missing input is a uniform growing-moment estimate with
affordable U(M), not a finite support census. Rotation near-returns also
need their explicit cost. This is a live sufficient route to the phase
estimate, still distinct from S2's original-source selection.
