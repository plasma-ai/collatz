---
name: research/models_computation/annular_gluing/coupled_payment/original_bank/native_inputs/localized_counts
title: "Localized native counts and the separation gap"
desc: "A corrected Fourier scope, an explicit positive kernel, exact carry refinement, and a multiscale tail bound isolate a quantitative native separation input."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Localized native counts and the separation gap

***

For a binary word w of length L, let Z_w be its least nonnegative native
residue modulo M=8^L:

    Z_w=-sum_(s<L) e_s 8^s 9^(-s-1) mod M.

A high-frequency nondecay argument does not obstruct every localized count.
Put N=2^L and

    Phi_L(a) = sum_w exp(2 pi i a Z_w/M)
           = product_(s<L) (1+exp(-2 pi i a 8^s 9^(-s-1)/M)).

At a=c*8^(L-1), the normalized magnitude is |cos(pi c/8)|; it does not decay.
But an interval Fourier term is weighted by reciprocal frequency. For c=1,
the corresponding raw-count scale is bounded by a constant times

    N/a = 8*4^(-L),

which tends to zero and is smaller than one raw atom. Nondecay at these moving
frequencies alone does **not** show that an interval-count error exceeds one
atom. The displayed resonances do not supply a useful global Fourier bound.
Global discrepancy is large in the finite sample (at L=12 its
raw value is 1215386062848/68719476736), but that also does not settle a
localized signed count near one fixed original.

## Concrete positive kernel, with the exceptional atoms removed

Let H=4^L and let

    K_H(theta) = (1/H^2) |sum_(j=0)^(H-1) exp(2 pi i j theta)|^2.

It is nonnegative, K_H(0)=1, and its Fourier coefficients are
(1/H)(1-|a|/H) for |a|<H. For 1<=Y<M-1 define

    E_L(Y) = sum_(w not constant) K_H((Z_w-Y)/M)
           = (1/H) sum_(|a|<H) (1-|a|/H) exp(-2 pi i aY/M) *
                    [ Phi_L(a)-1-exp(-2 pi i a/M) ].            (F)

The subtracted terms are exactly the two known atoms Z=0 and Z=M-1. If Y
survives L steps, it is one of the retained residues and E_L(Y)>=1.
Consequently E_L(Y)<1 certifies exit before L. This is a proved finite consumer.
The open native input is a cofinal strict bound for every fixed positive
integer Y. It remains OPEN. H=4^L is a tested choice, not a claimed necessary
scale or a theorem that the criterion is equivalent to GE.

No floating point or unproved Fourier bound is used in the first test. For
circular distance d=min(|Z-Y|,M-|Z-Y|)>0, sin(pi d/M)>=2d/M gives

    K_H((Z-Y)/M) <= min(1, D^2/d^2),  D=M/(2H)=2^(L-1).

At d=0 the term is 1. Each rational term is rounded upward on the grid
2^(-64); summing gives a certified upper bound U_L(Y)>=E_L(Y).
For every L=4,...,12 the test enumerates its 2^L residues and retains the
same chosen Y throughout the horizons for which Y<M-1. It tests
Y=1,3,7,56,63,53304,198535 and the actual smallest positive survivor at each
horizon. At L=12 all seven fixed sources have U<1. For example,

    U_12(7) = 13306946873545/18446744073709551616 < 1.

The smallest surviving source is 5545023. It correctly fails the test:

    U_12(5545023) = 18446944262223061516/18446744073709551616 > 1.

The latter is an actual positive integer control, not a detached
predicate. At 3/2 the length-8 cylinders fill every residue modulo 256;
source 1 remains a nonexceptional atom, so any such nonnegative kernel sum
retains at least 1. The 9/8 exceptional coordinates 0,-1 are expressly outside
the consumer's positive interval, never declared excluded by subtracting them.

## Native carry recursion

There is an exact way to recurse (F) without optimizing a new original. For a
length-L word take its least nonnegative residue Z and its endpoint
v=(9^L Z+C_w)/8^L, where
C_w=sum_(i<L) e_i 8^i 9^(L-1-i). On appending digit e,

    k_e = -v-e mod 8,  chosen in {0,...,7},
    Z' = Z+k_e*8^L,
    v' = (9v+9^(L+1)k_e+e)/8.

This is a refinement of the residue tree, not a change of original in an
actual path. The two possible lift digits are adjacent cyclically. All 1020
lifts through L=8 were checked against independently reconstructed sources
and endpoints. A bound obtained from it must keep the endpoint phase coupled
to the residue; an independent average over lift digits is not justified.

Even the nonnegative rational envelope is not monotone after the tested source
exits. At the same Y=7 its dyadic numerators for L=10,11,12 are
6852880191177, 6859863483748, 13306946873545 (common denominator 2^64).
The increases exceed the total rounding error, so the unrounded rational
majorant also increases. A universal one-step contraction of this envelope is
false. The localized construction needs a multilevel, phase-sensitive bound;
it does not replenish a bank at each refinement.

## Multiscale consumer and remaining supplier

[[theory/models_computation/annular_gluing/L12840_localized_native_kernel/_index|L12840 proves the multiscale tail estimate]].
For the unrounded rational majorant A_L and least distance delta_L(Y),

    delta_L(Y)>=8^k  ==>  E_L(Y)<=A_L(Y)<=(32/31)2^(2L-5k).

The projected native residue set has 2^h classes modulo 8^h. Each distance
annulus [8^j,8^(j+1)) therefore contains at most 2^(j+2) residues; summing
its inverse-square tail gives the constant 32/31. The proof retains the
coupled residue restriction and assumes no independent distribution of lift
digits. At L=12, Y=7 has delta=5545016>=8^7, giving A_L(Y)<=1/1984.
The surviving source Y=5545023 has delta=0 and is not excluded.

**Open sufficient separation:** for every fixed positive Y, at arbitrarily
large L with Y<8^L-1, prove delta_L(Y)>=8^ceil((2L+1)/5). This is a
quantitative sufficient input, not a necessary condition or a C-implied
estimate. A direct cofinal E_L(Y)<1 bound could replace it. The successful
finite test proves neither supplier. The exact carry recursion above is an
available construction tool, while one-step envelope contraction is false.
Neither kernel localization nor residue refinement replenishes the original
bank or pays arbitrary later languages.
