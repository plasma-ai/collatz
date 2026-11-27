---
name: research/g0_cycles/cyclic_lag_minors/selected_contexts/boundary_profiles
desc: "Balanced and single-interval depth-one profile arguments with exact norm indices, qualified height input and paid filter repairs."
tags: []
sources: []
created: 2026-10-28T04:00:00Z
updated: 2026-10-28T04:00:00Z
---

# research/g0_cycles/cyclic_lag_minors/selected_contexts/boundary_profiles

***

## Ordered profile and actual phase identity

Assume gcd(A,K)=1, 1<A/K<2, D=2^A-3^K>0 and write
r_t=At mod K, B_t=floor(At/K)-n_(r_t), with n_0=0. Let theta^K=2,
F=sum_t theta^(K B_t-A t) and G=cF/(theta^A-3). Its coefficient at
r=(-At mod K) is 2^(B_t-ceil(At/K))x_t, an actual-label coefficient.
This is the coprime specialization of
[[theory/g0_cycles/L2968_full_phase_algebra_cofactors/_index|L2968]];
ordinary labels make G dyadic integral. Noncoprime sources require that
claim's full algebra and are not covered by the field argument here.

For n_r=0 throughout, F_0=sum_{r=0}^{K-1}theta^(-r), so with
C=2(theta-1)/theta one has CF_0=1. For a depth-one defect set I,

    CF=1-sum_(r in I)(theta^(-r)-theta^(-r-1)).

If b=max I and P=theta^(b+1) CF, then

    cP=2 theta^b (theta-1)(theta^A-3)G,
    |Norm G|=|c|^K |Norm P|/(2^(K+b) D).

Every factor is retained: |Norm theta|=2, |Norm(theta-1)|=1 and
|Norm(theta^A-3)|=D. For an ordinary unit source D divides the integer
|Norm P|. Literal denominator clearing multiplies this degree-K norm by
q^K. Six complete power-basis identities are replayed from actual labels,
including the native multiplier-five example; checking a resultant alone
would not establish this lift.

## Excluded profile classes

[[theory/g0_cycles/L2971_balanced_profile_unit_exclusion/_index|L2971]] proves that the balanced profile has gcd(D,S)=1. Its only ordinary positive unit instance is (A,K)=(2,1). The elementary modular proof needs no height bound.

[[theory/g0_cycles/L2972_single_interval_profile_exclusion/_index|L2972]] treats a nonempty interval I=[a,b] at gap-free totals. Positive exponents are equivalent to b<A-K. The boundary polynomial is 1-theta^(b+1-a)+theta^(b+1); its second moment is less than 28/5 for K>5. Together with the expressly assumed bound m<(2^18433/3)K^(17/3), this gives N<D for K>=65536, contradicting ordinary divisibility. The exact finite reduction exhausts 35 records below that cutoff and four small exceptions. The full proof, including all constants, is on the claim.

The quantitative premise is the same-minimum bound in [[theory/g0_cycles/L2921_uniform_sector_cycle_minimum/_index|L2921]], at that claim's author standing and source qualifications. The conditional profile theorem does not independently certify this input and supplies neither a maximum bound nor a bound on K. No full-target conclusion follows from excluding this class.

## Two intervals: paid first filter repair

For any I contained in {1,...,s-1}, the positivity argument still applies.
At (A,K)=(27,17),(46,29),(65,41), take I={1} union [3,s-1]. With b=s-1,

    P=1+theta^(b-2)(theta^3-theta^2+theta-1),
    (1+theta)P=1+theta-theta^(b-2)+theta^(b+2).

The raw second moment exceeds nine, so that bound cannot provide the
previous argument. Exact norms are 347441, 39853971 and 717652978801,
each below its D. Multiplication by 1+theta pays norm index 3 for odd K
and 1 for even K, a two-three unit. Upward rational second-moment bounds
for the product are 1576741/250000, 6365973/1000000 and 639717/100000;
each satisfies E^K<9D^2. All filters (theta-1)^u(theta+1)^v with
0<=u,v<=3 are checked with their full indices; only (u,v)=(0,1) passes
this particular norm majorant. No uniform two-interval theorem follows.

## Many intervals: exact full-norm failure and selected repair

Two retained valid depth-one profiles give the counterexamples in
[[theory/g0_cycles/L2974_depth_one_full_norm_cover/_index|L2974]].

| A,K | Minimum display | Bits of D | Bits of N | v_2(N),v_3(N) |
| --- | --- | --- | --- | --- |
| 149,94 | 2019.727159 | 143 | 183 | 0,0 |
| 485,306 | 59951.961006 | 476 | 855 | 0,0 |

Thus their two-three full norm N/D exceeds one. Multiplication by any
field element whose norm is a two-three unit cannot alter this exact
normalized norm. A different real majorant cannot reverse that failure.
This does not cover every selected minor. On the same sources, all pair
sums from labels within [m,2m] give strict degree-one forms:

| A,K | Available labels / distinct sums | F | v_2,v_3 | Norm display |
| --- | --- | --- | --- | --- |
| 149,94 | 68 / 2346 | -z_39-z_42+z_72+z_74 | 23,6 | 5.1984094e-9 |
| 485,306 | 216 / 23436 | -z_50+z_134-z_191+z_462 | 22,10 | 9.4677829e-9 |

Each has l1 cost four, positive coefficient sum two and no pair-sum
coincidences in the declared support. Even the direct paid span bounds
are strict, about 3.113e-7 and 5.218e-8. Literal q-clearing restores the
floor for each degree-one form and degree-K full norm. These tested
repairs keep the selected-context construction live; they do not prove a
uniform dichotomy between few and many boundary components.

## Native controls

For native 5x+1 through 17, word (1,3,3), A=7,K=3,D=3 and I={1},
the same polynomial 1-theta+theta^2 has N=9. Its native two-five norm
is 3; incorrectly removing prime 3 would produce the false value 1/3.
The balanced native 3x-1 and negative 3x+1 word (1,2) has signed D=-1
and ordinary norm floor one. These examples explain where target sign,
multiplier and positive-unit hypotheses matter.
