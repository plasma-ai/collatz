---
name: research/models_computation/tao_power_rate/arithmetic_limits
title: Limits of capacity and logarithm estimates
desc: An effective pairwise depth bound, a fixed-description count and exact staircase witnesses leave the growing common-frequency budget open.
tags: []
sources: []
created: '2026-10-24T15:50:03Z'
updated: 2026-10-24T19:49:20Z
---

# Limits of capacity and logarithm estimates

***

The [[theory/models_computation/tao_power_rate/L1152_sparse_crossing_budget/_index|sparse-entry budget]]
requires a strict linear margin below total depth `2n` for a growing
number of actual entries. The following observations identify missing
inputs; neither forbids every arithmetic repair.

## Capacity saturation is only a relaxation

Put `lambda_0=log_2 3`. If a restart at conductor `N` is allotted depth
`lambda_0 N` and its climb is four per pair, the next allotted conductor
is `(1-lambda_0/2)N`. The sum of allotted depths is exactly

    lambda_0 N sum_(j>=0)(1-lambda_0/2)^j=2N.

This explains why that capacity bound cannot give a fixed linear saving.
It does not realize the schedule at one frequency, prove that every local
inequality fails, or show that a compatible path has only logarithmically
many white marks. A constant number of marks at each of logarithmically
many restarts gives only a polynomial bound; Tao's arbitrary polynomial
exponents use additional structure.

## The effective pairwise estimate retains the height gap

In [[theory/models_computation/tao_power_rate/L1154_entry_budget_recurrence/_index|the exact entry identity]],
write `rho_i` for the odd numerator, `d_(i+1)` for the next remaining
depth, and `g_i=e_(i+1)-l_i` for the gap above the old top. Then
`D_i=d_(i+1)+g_i` and

    rho_i-2^D_i rho_(i+1)=h_i 3^N_(i+1).

If `|rho_i|<=3^N_(i+1)`, next-entry blackness gives
`2^d_(i+1)|rho_(i+1)|<=epsilon 3^N_(i+1)`. The triangle inequality then
gives only `|h_i|<=epsilon 2^g_i+1`. Thus a proposed real-logarithm bound still
retains `log|h_i|=O(g_i+1)`. Small odd numerators alone do not bound
that gap. The proposed `N=O(log^2 n)` consequence would require
`g_i=O(log n)` as well, plus the stated logarithm estimate; it is not
proved merely by making the odd numerators small. The
[[theory/models_computation/tao_power_rate/L1170_effective_entry_bound/_index|explicit logarithmic-form specialization]]
does establish the pairwise depth bound, with
H=max(1,log|rho_(i+1)|,log|h_i|) and K_0=2^40:

    d_i<=log_2(3)(N_i-N_(i+1))
           +(K_0/log 2)H(1+log max(D_i,N_(i+1),3))+1.

The sum of these H terms is uncontrolled for a growing entry count.
A probability cost
for large gaps has not been summed uniformly along an actual chain.

## A fixed-description count and a tautological potential

Set L_i=l_i-l_1. For a fixed entry geometry and fixed transition integers
h_i, the exact identity iterates to

    rho_1=2^L_K rho_K+sum_(j<K)h_j 2^L_j 3^N_(j+1).

The first black bound confines rho_K to an interval of length
2 epsilon 3^N_1 2^(-d_1-L_K). Each possible integer gives at most
3^(n-N_1) lifts of the initial frequency. Consequently

    number of xi mod 3^n
      <=3^(n-N_1)[1+2 epsilon 3^N_1 2^(-d_1-(l_K-l_1))].

This counts one fixed description. It neither counts the potentially
exponentially large transition integers nor excludes the one integer
which may remain in a short interval. A claimed global polynomial
description count does not follow.

For the remaining staircase sums

    P_i=rho_1-sum_(j<i)h_j 2^L_j 3^N_(j+1)=2^L_i rho_i,

the proposed mixed potential is identically

    v_2(P_i)-log_2|P_i|+(log_2 3)N_i
          =(log_2 3)N_i-log_2|rho_i|.

It is the existing triangle size up to the fixed blackness constant;
there is no new conservation estimate. Large resonance gains still
require an amortized bound using the common frequency.

## Geometric schedules and actual witnesses

Let sigma=log_2 3, x=2-sqrt(4-2sigma), and q=1-x/2.
The real geometric schedule d_i=xN_i, N_(i+1)=qN_i satisfies
(sigma-x)(1+q)=sigma q and sum_i d_i=2n. Numerically x is about
1.08892 and q about 0.45554. This is a consistent real inequality
model; it is not a single integer-frequency realization.

A bounded lattice search tested compatibility instead of choosing
separate corner residues. It used 971 valid two/three-entry geometries
at epsilon=1/128. Its three-entry part gave the following finite data:

| n | valid geometries | geometries with witnesses | largest attained depth sum |
| --- | --- | --- | --- |
| 30 | 36 | 6 | 27 |
| 40 | 53 | 7 | 41 |
| 60 | 86 | 16 | 75 |
| 80 | 120 | 19 | 105 |
| 120 | 139 | 18 | 171 |
| 200 | 148 | 15 | 301 |

All these attained sums are below sigma n. The search is not exhaustive
over geometries or lattice points and proves no asymptotic budget. The
[[research/models_computation/tao_power_rate/evidence/reached_energy/assets/_index|accepted frequencies and positive words]]
are checked directly by the evidence entry point; its optional producer
repeats the bounded discovery search. Thus no absence claim relies on LLL.

Even an O(K log n) depth error would only handle K=o(n/log n), leaving
an intermediate range where the many-entry discount is subexponential.
A useful target is instead sigma n+C K log(en/K)+o(n), uniformly over
the relevant sparse chains, or a fixed margin below 2n with O(K) cost.
Neither estimate is established. The actual-phase observation is a
separate live alternative.

## Black visits need not form one interval below a top

At epsilon=1/256, n=19, xi=2^24, take pair sums (3,3,5,3), then twos.
The marked heights 3,6,14 have exact phases

    4194304/1162261467,  524288/129140163,  2048/1594323.

They are respectively black, white and black. The two black points belong
to the same core-one triangle with top 25. This is a sloping exit and
reentry below the top, not two entries under the stopped rule. Mean
negative drift does not make the relative phase monotone at every step.
The [[research/models_computation/tao_power_rate/evidence/reached_energy/assets/_index|exact word and phases]]
are replayed by the evidence. Keep exploring until the top is crossed,
retaining actual colors; this is the convention used in L1152--L1154.

## Positive excess is sufficient, not equivalent

Telescoping logarithmic size terms bounds the total depth by an initial
conductor term plus positive excesses. Bounding that excess sum is
sufficient for a sparse depth budget. It is not an equivalent reformulation:
negative excesses and unused conductor have been discarded, so the
inference cannot be reversed.

These failures point to the missing quantitative input: cumulative
compatibility of actual integer phases, with walk costs retained.
They do not identify the problem with a named digit conjecture or rule
out a probability estimate by another method.
