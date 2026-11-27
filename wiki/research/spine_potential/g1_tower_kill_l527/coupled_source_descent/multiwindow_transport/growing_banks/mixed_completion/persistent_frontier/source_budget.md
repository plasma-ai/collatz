---
name: research/spine_potential/g1_tower_kill_l527/coupled_source_descent/multiwindow_transport/growing_banks/mixed_completion/persistent_frontier/source_budget
desc: Full original price and native affine expenditure give an exact descent inequality that common suffixes cannot improve.
tags: []
sources: []
created: 2026-10-28T04:10:31Z
updated: 2026-10-28T04:10:31Z
---

# research/spine_potential/g1_tower_kill_l527/coupled_source_descent/multiwindow_transport/growing_banks/mixed_completion/persistent_frontier/source_budget

***

## Native inverse expenditure

For odd multiplier a and additive term b in the three cases
(3,1), (3,-1), (5,1), use the native shifted coordinate
Z(x)=(a-2)*x+b. Odd steps multiply Z by a/2; even steps send Z to
(Z+b)/2. The quinary lattice is Z=1 modulo 3.

At an original endpoint x_t set A_t=a^s/2^t, initialize the incoming
relative price lambda=A_t, and put R_t=Z(x_t)/A_t. At any reverse
state x let R=Z(x)/lambda. Direct substitution gives

```text
inverse odd:  x'=(2*x-b)/a, lambda'=2*lambda/a, R'=R;
inverse even: x'=2*x,       lambda'=2*lambda,   R'=R-b/(2*lambda).
```

An odd inverse is used only when its division is integral and its source
is positive and odd. Every whole word must still preserve the native
lattice. These identities do not relax any guard.

For a complete incoming word v let B_v sum b/(2*lambda_before) over
its inverse even steps. With source u and final original price lambda_v,

```text
Z(u)=lambda_v*(R_t-B_v).
```

For the actual original word w the final price is one, so with Y=Z(n),

```text
B_w=R_t-Y,
u<n  iff  B_v>R_t-Y/lambda_v.
```

All quantities are exact. In positive 3x+1, the conditions lambda_v<1
and B_v>=B_w suffice for descent, provided the head is fully positive and
integral. They are not necessary.

The literal merger T^35(871)=797=T(531) has lambda=3^21/2^34,
B_v=0 and B_w=18262412872/10460353203>0. It is a strict source
descent that the equal-expenditure criterion loses. Conversely
T^28(108)=167=T(111) has lambda=129140163/134217728<1 and no
numerical descent. Price alone loses the affine requirement.

## Passive suffixes preserve the exact margin

The difference of incoming and original expenditures is

```text
B_v-B_w=Y-Z(u)/lambda_v.
```

Appending any common future suffix preserves u, n and their relative
price. It therefore preserves that difference and the exact descent slack

```text
B_v-(R_t-Y/lambda_v)=(Y-Z(u))/lambda_v.
```

This does not constrain the price of a newly seeded head. It says that
following further windows with a fixed head cannot improve its original
source margin. The
[[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/multiwindow_transport/growing_banks/mixed_completion/persistent_frontier/_index|persistent frontier supplier]] must create new admissions.

## Completion and the limits of a decaying potential

For positive 3x+1, B_v>=0, so lambda_v<Y/R_t is sufficient for
numerical descent. Conditional on
[[theory/g1_tower/L3907_proper_completion_clock_spectrum/_index|L3907's proper completion]],
R_t increases to Phi(n) and lambda_v<Y/Phi(n) suffices at every
endpoint. The latter claim depends on L3907's author-standing reciprocal
premise L6000. No such cheap incoming head is supplied by this identity.

The normalized quantity R_t itself cannot be the proposed vanishing
weight: R_t>=Y and its completion limit is positive. Subtracting B_w
gives the constant Y. The full state yields the exact crossing inequality;
it does not yield growth of a crossing margin from disjoint window mass.

The exact finite product is also useful for keeping numerical and
completion orders separate:

```text
R_t=(n+1)*kappa_t(n),
kappa_t(n)=product_(j<t, x_j even)(1+1/(x_j+1)),
lambda=(u+1)/(n+1)*kappa_L(u)/kappa_t(n).
```

There is no general finite-prefix assertion that kappa is close to one:
kappa_20(1)=(4/3)^10>10. This cyclic example does not refute the
divergent-source completion premise.

## Native controls and checked scope

For the signed cycle at 5, word 110, Y=4, lambda=8/9 and B_v=-1/2.
The negative toll leaves u=n. For the quinary cycle at 13, word 1110000,
Y=40, lambda=128/125 and B_v=15/16; again u=n. A positive toll alone
does not distinguish the ternary and quinary positive maps. The seed-seven
admissible value remains 9*(7-7)/4096=0.

The [[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/multiwindow_transport/growing_banks/mixed_completion/persistent_frontier/evidence/_index|exact evidence]] replays complete native
words, the 2247/2047 excursion, seven persistent discoveries and 224 common
suffix extensions. Success verifies these finite controls and identities.
The H1 assertion that a new head crosses the exact source budget is open.
