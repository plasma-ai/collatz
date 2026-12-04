---
name: research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/conventions
desc: "Mixed block law, actual source geometry and exact supplier conventions."
tags: []
sources: []
created: "2026-10-28T04:30:00Z"
updated: 2026-10-28T04:37:06Z
---

# research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/conventions

***

[[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/conventions|The original-family and recipe conventions]] are unchanged. [[theory/g0_cycles/L8581_mixed_one_drop_sources/_index|The mixed source construction]] defines BOD; it does not redefine UOD.

For the mixed law BOD, Keep the same
upper convergent E/K, ell, M=(K-ell)/4 and

    k0=E-6M-(ell-1).

Choose independent fair bits tau_b, b=0,...,M-1. When tau_b=0 choose one of
the four permutations of 1113 uniformly and independently. When tau_b=1 use
1111. Append ell-1 ones and the closing exponent

    k=k0+2 sum_b tau_b.

The period and total exponent sum are exactly K and E for every draw. Thus
D=2^E-3^K and rho=3^K/2^E are deterministic. The cyclic numerator formula
constructs a positive literal rational orbit with its exact valuations.
Coprimality of E,K gives primitive period K as in L8569. All states are
odd 2-adic units with denominator prime to six; no relaxed orbit is used.

Block multipliers are 81/64 or 81/16, both at least 81/64. The interior
partial multipliers remain in [3/8,27/8]. Thus L8569's height occupation,
bounded return offset, growing minimum height b0 and maximum height O(K)
arguments apply with the same kind of absolute constants. In particular
k>=k0~(log2(3)-3/2)K. The UOD upper bound k<K/8 is false
for this law. For all cylinder arguments below use r<=k0 instead. The
cyclic multiplier rho and its bound rho>1/2 are unchanged.

Conditional on all tau bits, all complete blocks have fixed multipliers.
Each tau=0 block still has four independent affine constants. Its forward
map is (81x+beta)/64 with beta in {65,89,125,179}; a tau=1 block is
(81x+65)/16. Reverse signed virtual maps are (64a-beta)/81 and
(16a-65)/81. Their absolute-value invariant remains bounded by 179/17 at
block boundaries and by 64 inside a block.

The finite inputs retain all block types and all permutation choices explicitly. Seed labels name those inputs; no random-number library is needed to reconstruct them.
