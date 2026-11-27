---
name: research/spine_potential/paid_excursion/paid_ancestry/asymptotic/new_lows/endpoint_budgets
title: "Endpoint budgets with actual odd cores"
desc: "The exact sparse run identity, an open endpoint budget, and counterexamples to additive or magnitude-only substitutes."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Endpoint budgets with actual odd cores

***

For a primitive V:y->z let K be its odd count and R its number
of maximal odd runs. Put H=log2(z+1), alpha=log2(3/2), and
beta=log2 3. Positive Gamma monotonicity gives, at the start of
run i with K_i prior odd inputs,

    x_t+1<=lambda_t(z+1)/c(V)<=(3/2)^K_i(z+1).

Actual integrality gives 2^k_i | x_t+1, also for a partial
terminal run. Hence

    k_i<=H+alpha K_i,
    K_(i+1)<=beta K_i+H,
    K<=H(beta^R-1)/(beta-1),    L<beta K.

Under PR this only yields a fixed positive power of z.
The conditional source-uniform height argument in L11381 is
what permits every positive power instead.

The stronger
[[theory/spine_potential/paid_excursion/L11384_primitive_endpoint_odd_budget/_index|endpoint budget EB]]
asks for K<=C R log2(z+1). The C=1 trial passed the retained
finite tests. It is elementary for R=1: the first run gives
2^K<=y+1<z+1. For growing R the arithmetic estimate is open.
PR and EB together would give a quadratic-log primitive length
bound and, by L11379, a finite-stopping exponent 143/5.
EB alone does not bound run count and is not a source-price supplier.

## Two precise failures

The additive unit trial K<=log2(z+1)+R is false on the unchanged
original 27 at the interval [26,54]:

    167 -> 244, word 1110110111111001111000101010,
    L=28, K=18, R=7, 2^18>245*2^7.

This is an actual primitive interval. Naming its state 167 does not
authorize moving an original-specific constant from 27.
An unspecified larger coefficient of R is not refuted by this
example.

Replacing divisibility by size bounds also fails. From the ordinary
initial integer 1023, formally prescribe

    1^10 0 1^14 0 1^21 0^24.

The coefficient is 3^45/2^71 in (1,3/2), below all proper
nonempty prefix coefficients. Each declared run has x+1>=2^k,
and the affine/Gamma size identities hold on the resulting
rational states. The endpoint is

    1477181540361673750391/1152921504606846976,

with ceiling 1282; 2^45>1283^3. Native parity first fails at
input time 11, where the state 29524 is even and the prescribed
letter is odd. The least positive integer admitting the whole
word is instead 1814467423431511612415, with endpoint
2270261820683109581738, and this actual word passes the trial
2^45<=(z+1)^3. The countermodel refutes only the magnitude-only
relaxation of the endpoint budget.

## The complete positive identity

Write V=1^k_1 0^e_1 ... 1^k_R 0^e_R, allowing e_R=0
for a partial terminal odd run. Let K_j=sum_(i<=j) k_i and
s_j=sum_(i<j)(k_i+e_i). Iterating the shifted odd and even
updates gives exactly

    2^L(z+1)=3^K(y+1)
      +sum_j 2^(s_j+k_j)3^(K-K_j)(2^e_j-1).

It retains both endpoints and all actual odd-core changes; terms
with e_j>0 are positive, and a zero terminal term remains present.
Its elementary size estimates do not give the growing-run
inequality. A fixed-dimensional arithmetic estimate cannot be
given a constant independent of R without a new argument.

The existing fixed-r estimate in L5196 is used only at fixed r
in L11381. The 1,2 cycle forces its epsilon=1 constants C_r>=r-2.
Finite samples of C_r, even from the long originals, do not
certify its uniform theorem or a growth rate in r.

## Native controls

For native minus, 5,7,10,5 is an actual positive cycle. Its
excursion from 7 has shifted carry -2/3 for Y=x-1, reversing
the positive monotonicity used above. Finite stopping assertions
cannot be applied to the cycle's infinite coefficient stopping.

For native five, Y=3x+1 and the primitive ceiling is 5/2.
Starting at 5, the actual word 1.(1110000)^38 is primitive,
ends at 13, has R=38 and coefficient
(5/2)(125/128)^38>1. It fails the positive-three numerical
trial 2^R<=(z+1)^8 because 2^38>14^8.
This does not refute an unspecified five-map logarithmic run
constant. A separate five-map many-run excursion
E=(111000)^r0^e has

    g(E)=56/61+1/c(E)-(117/61)(64/125)^r<3

at the fully admitted sources tested for r=1,3,5,17,41.
Its shift, coefficient and complete source congruence are kept
native throughout. None of these controls permits transporting
the positive-three arithmetic premise.
