---
name: theory/spine_potential/paid_excursion/L12960_backward_source_cancellation/_proof
title: "L12960: Backward carry cancellation pays a different scalar until the multiplier vanishes"
desc: "Backward carry cancellation pays a different scalar until the multiplier vanishes."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# L12960: Backward carry cancellation pays a different scalar until the multiplier vanishes

***

## Backward expansion with the original scalar retained

Use the four-block notation of
[[theory/spine_potential/paid_excursion/L12959_full_weighted_source_reserve/_index|L12959's full-source system]],
including lambda_j=3^O_j/16^j. Iterating the affine equation gives

    X_j=m lambda_j
      +sum_(l=0)^(j-1) b_l 3^(O_j-O_(l+1))/16^(j-l).

Multiply by c_j and set k=j-l. All sums are finite, so rearrangement gives

    S=mP+sum_(k>=1)16^(-k)B_k,
    B_k=sum_(j>=k)c_j b_(j-k)3^(O_j-O_(j-k+1)).         (1)

When S!=0 and beta_j=c_j lambda_j/S, substitution of
h_(j-k)=16^(j-k)b_(j-k)/3^O_(j-k+1) also gives

    B_k=S16^k sum_(j>=k)beta_j h_(j-k).                (2)

If B_1,...,B_s vanish and J>=s, every remaining exponent for k>s
satisfies O_j-O_(j-k+1)>=O_j-O_(j-s)>=r. Since 16 is a unit at 3,
(1) gives v_3(S-mP)>=r. The forward binary divisibility is a statement
about S itself. Multiplying the two gains without canceling mP is invalid.
Imposing P=0, equivalently sum beta=0, repairs this: 3^r divides S,
and the forward transport in L12959 gives 16^h 3^r|S.

## The exact normalized cost of that repair

Suppose h_n>=0, Gamma_n tends to finite Gamma, and let
t_n=Gamma-Gamma_n. The forward h rows make the source pairing invariant
under shifts up to h. If beta is supported on [J,J+K] and sum beta=0,

    1=sum beta_j Gamma_(h+j)=-sum beta_j t_(h+j).

Monotonicity of t gives 1<=t_(h+J)||beta||_1. A zero tail makes the
system infeasible; otherwise the claimed lower bound follows. Since
||beta||_1<=sqrt(sum (j+1)^2 beta_j^2) sqrt(sum (j+1)^(-2)), the energy
also cannot stay bounded as h grows. The additional ternary gain may
still serve a direct integer-height contradiction, but that would need
a full upper bound |S|<16^h 3^r, including all coefficients and endpoints.
No such bound is proved here.

## Infinite two-sided scope

Extend h_j by zero for j<0. If beta belongs to l1 and kills every
forward shift, its source pairing equals Gamma sum beta. If it also
kills every right shift h_(j-k), k>=1, absolute convergence allows
summing those equations:

    sum_j beta_j (Gamma_j-m)=0.

The source pairing also equals m sum beta. If sum h=Gamma-m>0, the
two equalities force sum beta=0 and source zero. This is an infinite
statement: finite two-sided systems can have nonzero source.

## Admitted finite systems and controls

The exact evidence solves the rational equations, clears beta/lambda,
divides the integer content, and verifies the actual source and every
row through the full terminal. Five positive-source examples are:

| m | h,s,J,K | r | S/(16^h 3^r) | terminal time |
| --- | --- | ---: | ---: | ---: |
| 27 | 1,1,1,3 | 2 | 78926 | 20 |
| 31 | 1,1,1,3 | 2 | 5764 | 20 |
| 27 | 3,2,2,6 | 5 | 7984916914 | 44 |
| 31 | 3,2,2,6 | 5 | 72185354 | 44 |
| 63728127 | 4,3,3,8 | 8 | 1336495650577067644 | 60 |

Every listed paid prefix is coefficient-live. Negative controls from
m=-5 and m=-17 obey the same finite identities, with source quotients
9860 and 25687694. Their full vectors are retained; positivity is not
silently assumed in (1). The real finite-Gamma positive consumer has
separate hypotheses. These calculations are not a reflection-invariant
exclusion of negative cycles or of native-five behavior.
