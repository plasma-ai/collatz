---
name: theory/g1_tower/L3724_residual_block_moments/_proof
title: Block roots and signed fourth moments
desc: Affine root separation, independent root phases and exact coefficient coalescence prove the residual moment formula.
tags: []
sources: []
created: 2026-10-27T20:08:25Z
updated: 2026-10-27T20:08:25Z
---

# Block roots and signed fourth moments

This proves [[theory/g1_tower/L3724_residual_block_moments/_index|L3724]]
at author standing. All torus measures are normalized Haar measures.

## Distinct roots

Apply the fixed parity word to an indeterminate source nu. Every state
and every mark is a nonconstant affine function of nu. Inside an odd
block the mark multiplies by a/2; inside an even block it multiplies
by 1/2. Thus its root is constant inside each block.

At a putative root rescale the state by w=(a-2)x/c. The two branches
are w/2 and (a w+a-2)/2, with fixed points 0 and -1. An even-block
root has w=0; after the next odd step it is positive forever, so it
cannot be a later block root. An odd-block root has w=-1; after the
next even step it is -1/2, and both branches preserve w>-1. It cannot
subsequently reach zero: a first nonzero preimage of zero would be
-(a-2)/a, which is not dyadic, whereas every state reached from -1/2
is dyadic. It cannot reach -1 either. Distinct blocks therefore have
distinct roots. This proof uses both signs of c without alteration.

Unique factorization of rational functions now makes the B root
characters independent circle variables. Their rational scalar
coefficients may involve the same rational primes; conditional on
those prime characters, the root phases remain independent.

## The block moment

Write W^0 as the sum of its B block contributions. After multiplication
by Q, an odd block of length d has, up to a unit character and starting
time, amplitude (1-X^d)(1-Y). An even block has amplitude
(1-Y^d)(1-X). The variables X,Y have joint Haar distribution on two
circles: a multiplicative relation in a/2 and 1/2 forces both
exponents to vanish because a is odd and exceeds one.

For q_beta equal to the squared modulus of the corresponding
amplitude, integration over independent root phases gives

    integral |W^0|^2 = sum_beta integral q_beta = 4B,
    integral |W^0|^4 = sum_beta integral q_beta^2
                       +4 sum_(beta<gamma) integral q_beta q_gamma.

The circle identities, for positive integers d,e, are

    integral |1-z^d|^2 = 2,
    integral |1-z^d|^4 = 6,
    integral |1-z^d|^2 |1-z^e|^2 = 4+2[d=e].

Using the independent variables X,Y gives integral q_beta^2=36.
Equal-parity blocks give 6(4+2[d=e]); opposite-parity blocks give
(4+2[d=1])(4+2[e=1]). This proves the stated formula. Each pair
contributes at most 36, giving 72B^2-36B. All lengths one attain
this bound, so its quadratic coefficient is sharp.

## Actual-source specialization

Expand and collect the formal square as

    (W^0)^2 = sum_(T,P) c_(T,P) s^T chi(P(nu)),

where P is an exact quadratic polynomial, including its rational
scalar, and the coefficients c are integers. Distinct P need not
remain distinct after evaluation at n. Parseval in the actual
rational-character group gives exactly

    S2-S2^0 = 2 sum_T sum_(P<P', P(n)=P'(n)) c_(T,P)c_(T,P').

The ordering only counts each unordered pair once. All terms belonging
to a fibre are summed before squaring. Their signs cannot be replaced
by absolute values.

For ternary positive sources, (n,N)=(9,11),(27,20),(123,32) give,
respectively, (S2,S2^0)=(3776,3664),(6540,6540),(18380,18396).
Their extra collision-pair counts are 10,4,25. In each case every
nonzero primitive equation is nu-n. These exact fixtures establish
positive, zero and negative excess with source relations present.
The [evidence](evidence/_index.md) reconstructs each formal square
and its complete actual specialization from the integer orbit.
