---
name: theory/g1_tower/L3724_residual_block_moments/source_budget
title: Necessary signed source budget and a periodic control
desc: A layer-cake lower bound forces large signed fourth-moment excess under a small-energy supplier, without turning it into a count of primitive equations.
tags: []
sources: []
created: 2026-10-27T20:08:25Z
updated: 2026-10-27T20:08:25Z
---

# Necessary signed source budget and a periodic control

This is an author-derived consequence of
[[theory/g1_tower/L3724_residual_block_moments/_index|the exact reference moment]],
using the actual residual norm and character consumer of
[[theory/g1_tower/L3712_shared_character_consumers/_index|L3712]].
It is a necessary condition, not a complete-energy upper construction.

## A mass lower bound

Let W=Q Phi, S1=integral|W|^2=4B, S2=integral|W|^4, and
M=integral log(1+|Phi|^2). Time Jensen gives integral log|Q|^2=0.
Since |Q|^2<=16, off its null zero set,

    1+|Phi|^2=(|Q|^2+|W|^2)/|Q|^2,
    M >= integral log(1+|W|^2/16).

For V=|W|^2 and 0<=y<S1/16, Cauchy--Schwarz gives

    S1 <= 16y + sqrt(S2 measure(V>16y)).

Layer cake, integrated against dy/(1+y), therefore gives

    M >= I_16(S1)/S2,
    I_16(S)=(S+16)^2 log(1+S/16)-(3/2)S^2-16S.

For any admissible complete multiplier energy E, scalar Jensen and
time Jensen give log E>=M. In particular a bound E<=C, C>1,
requires

    Sigma_src >= I_16(4B)/log C - S2^0.

More generally E<=sqrt(J), J>1, requires

    Sigma_src >= 2 I_16(4B)/log J - S2^0.

These inequalities retain signed multiplicities. They assert neither
that Sigma is always nonnegative nor that a large Sigma is sufficient
for a small E.

For one fixed positive ternary source put H0=log2(n+1) and
kappa=log2(3/2). A homogeneous block starting at t has length at most
H0+kappa t: its mark has that binary height and each homogeneous
step removes one factor of two. Iterating this bound over B blocks yields

    N <= H0 ((1+kappa)^B-1)/kappa.

Thus B grows at least as a positive multiple of log N for fixed n.
The [arithmetic ladder](../L3717_ordered_character_corrections/switching_ladder.md)
has J=O(log log N). Consequently a cofinal E<=sqrt(J) supplier forces
Sigma_src/B^2 to tend to infinity along those cuts, since
I_16(4B)/B^2 grows proportionally to log B whereas log J grows more
slowly. This is still only a necessary condition on that same source.

## One primitive equation can carry cubic excess

For the positive 3x-1 cycle 5,7,10 and N=3m,

    S1=8m,
    S2=112m^3+56m,
    S2^0=240m^2-72m,
    Sigma_src=16m(m-1)(7m-8).

To compute S2, write Phi=A(s)D_m(s^3), with
A=chi(4)+s chi(6)+s^2 chi(10) and D_m(z)=sum_(j<m)z^j.
The five rows of K=QA are

    chi(4), -chi(2), chi(10)-chi(9),
    chi(9/2)-chi(15)-chi(5), chi(15/2).

Each monomial s^t chi(q) satisfies t=2+v5(q)-v2(q). Consequently
the character integral of |K|^4 is independent of s. Squaring the
five displayed rows and collecting equal rational characters gives
168. Since integral|D_m|^4=(2m^3+m)/3, the actual formula follows.
The reference formula follows from the block lengths in L3724.

All nonzero timed product relations here reduce to the single
primitive equation nu-5. Indeed put delta=nu-5 and lambda=9/8.
The marked affine states in period k are

    4+lambda^k delta,
    6+(3/2)lambda^k delta,
    10+(9/4)lambda^k delta.

A monomial of Q multiplies a mark by 3^i/2^j and adds j to its
time. Equality of two actual products fixes the number of phase-two
labels by v5, and fixes the number of phase-one labels plus the Q
powers of three by v3. Equality of v2 and total time fixes the sum
of the period indices. These conditions also equate the coefficients
of delta^2. The constant coefficients already agree, so every
nonzero difference is a scalar multiple of delta. Thus no number of
distinct primitive equations is forced by the cubic excess.

## Finite compatibility has a limited implication

A finite word has ordinary realizers in one residue class modulo a
power of two. Its formal square has finitely many distinct quadratic
labels. A pair of unequal labels agrees at only finitely many sources.
Sufficiently large realizers in that residue class avoid every such
exceptional source while remaining positive. Hence finite word
compatibility alone cannot force extra fourth-moment collisions.
This does not construct a single integer realizing an infinite word.
The all-level fixed-source hypothesis in the L527 supplier is still
available and still unused in the missing upper estimate.
