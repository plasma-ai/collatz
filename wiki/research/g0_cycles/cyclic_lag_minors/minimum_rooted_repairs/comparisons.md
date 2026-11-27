---
name: research/g0_cycles/cyclic_lag_minors/minimum_rooted_repairs/comparisons
desc: "Full cyclic exchanges, an elementary mechanical-word certificate, and exact pair and mixed-product tests with their height costs."
tags: []
sources: []
created: 2026-10-27T19:44:44Z
updated: 2026-10-27T19:44:44Z
---

# research/g0_cycles/cyclic_lag_minors/minimum_rooted_repairs/comparisons

***

The following arguments have author standing. They distinguish a
failure of bare pair differences from the unresolved selection of a
general mixed-context certificate. The
[[research/g0_cycles/cyclic_lag_minors/minimum_rooted_repairs/evidence/_index|shared evidence]]
uses exact integers and fractions for all comparisons.

## A complete rotation difference

Let w and v be actual rotations of one word of odd length K and
weight A, with prefix weights B_i,B'_i. Its unit translations satisfy

    S(v)-S(w)=sum_{i=1}^{K-1}3^{K-1-i}(2^{B'_i}-2^{B_i}). (1)

For each unequal prefix put b_i=min(B_i,B'_i), d_i=|B'_i-B_i|
and let sigma_i be the sign of B'_i-B_i. Its term is
sigma_i 3^{K-1-i}2^{b_i}(2^{d_i}-1). Let G be the common product
of powers of two and three in these terms, and R=(S(v)-S(w))/G.
Then

    |R|<=sum_i 3^{K-1-i}2^{b_i}(2^{d_i}-1)/G.             (2)

For a positive ordinary unit source D=2^A-3^K divides both
translations. Since gcd(D,6)=1, it divides R. Therefore a proved
0<|R|<D excludes that word. Extra cancellation can increase the
divisor, but it must be paid for by a separate exact calculation.
Both seams are included in the full rotations. This is a pair
difference certificate; (2) is not a uniform bound on its height.

## The mechanical special case

Suppose K>=2, gcd(A,K)=1, D>0 and

    e_i=floor((i+1)A/K)-floor(iA/K).

Let h be the inverse of A modulo K, 1<=h<K. Rotation by h has
prefix weights floor((iA+1)/K). They differ from floor(iA/K)
only at t=K-h, where the difference is one. Consequently

    S(rot_h w)-S(w)=3^{K-1-t}2^{B_t}.                    (3)

Ordinarity forces D=1. But positive defect and K>=2 imply A>=4,
and 2^A-3^K is 5 or 7 modulo eight, never one. Noncoprime
mechanical words repeat a reduced word. A reduced word of length
one has positive fixed point 1/(2^e-3), integral only for e=2.

This is an elementary proof of a restricted case already covered
by [[theory/g0_cycles/L1064_one_carry_mechanical_cycle_exclusion/_index|L1064]].
Its exchange is within the scope of
[[theory/g0_cycles/L2220_cyclic_smith_transfer/_index|L2220]].
It does not resolve arbitrary switching words. The finite check
replays (3) on 288 coprime words with 2<=K<=160 and A the least
positive-defect total or one of its next two values.

For literal forcing c, the same reasoning only gives D dividing c.
The word (1,2,1,2,2) has D=13 and the ordinary forcing-13 cycle
(319,485,367,557,421). The positive 3x-1 cycle (5,7) has word
(1,2) and D=-1; it is also compatible with the argument. These
controls locate the use of positive unit forcing.

## Exact pair certificates and a mixed repair

Use N(z)=|z|_infinity |z|_2 |z|_3. The two short rational words
have minimum nonzero pair norms 1/5 for (1,1,3), through 19/5,
and 1/7 for (1,3), through 5/7. The minimum-rooted word

    (1,1,1,1,2,2,1,2,1,1,2,1,1,1,2,3,4)

has minimum 207736163/5077565 and the pair

    x_4-x_16=-33941748/5077565,
    v_2(x_4-x_16)=2,  v_3(x_4-x_16)=1,
    N(x_4-x_16)=2828479/5077565<1.

Those phases share no adjacent past or future row. Their exact
divisor twelve is larger than the bare common-context divisor two.

On the retained L2171 306-state word, every nonzero pair difference
has norm greater than one; the smallest is between 1478/1000 and
1479/1000. This refutes a strict-pair selector over all positive
rational words. It does not refute a selector restricted to
hypothetical ordinary countercycles or to a larger certificate menu.

At this word's minimum m, the actual context is

    (e_{-1},e_0,...,e_6)=(2,1,1,1,1,1,2,1).

The [[theory/g0_cycles/L2957_partial_quadratic_context/_index|partial-context mixed certificate]]
has

    Q=x_{-1}x_4-3x_0x_2=-(m+65)/48,
    m=1471 modulo 1536 on ordinary context labels.

Thus Q is an ordinary multiple of 32 and is nonzero for positive
m. Its sufficient strict interval is m<1471. On the rational
fixture, 1438<m<1439 and exact evaluation gives
N(Q)=(m+65)/1536<1. The pair failure therefore does not obstruct
this quadratic certificate. A literal denominator clearing by q
changes its forcing to q and its raw value to q^2 Q; the cleared
integer norm is at least one. The degree-two charge is essential.

The [[research/g0_cycles/cyclic_lag_minors/_index|basic cyclic-lag evidence]]
also retains the 19/5 mixed triangle of norm 19/25, whose literal
clearing has norm 19, and the 5/7 base of norm 1/7, whose clearing
has norm one. All phase-pair divisors, the full conductors and
translations, last-exponent perturbations, and native controls
belong to that evidence's declared domain.

## A parameterized mixed-product identity

Retain the native equations mu x_i+c=2^{e_i}x_{i+1}, where mu
is odd and at least three. Suppose the exponent preceding m=x_0
is p and the next r exponents are one. For
1<=s<=min(p,r) and s<=j<=r, set

    lambda=mu^{s-1}2^{p-s},
    Q=x_{-1}x_j-lambda m x_{j-s}.

The actual affine rows give

    x_{-1}=(2^p m-c)/mu,
    x_j=(mu/2)^j m+c*((mu/2)^j-1)/(mu-2).

The quadratic terms cancel, leaving

    Q=c(alpha m+c beta),
    alpha=[2^p*((mu/2)^s-1)/(mu-2)-(mu/2)^j]/mu,
    beta=-((mu/2)^j-1)/(mu*(mu-2)).                       (4)

The raw homogeneous degree is two, the largest forward lag is j,
and one preceding row is used. On a unit ordinary context
m=rho+Delta t, the full fixed divisor of the affine value is

    g=gcd(alpha rho+beta,alpha Delta),                    (5)

whose two arguments are integers. If alpha,beta<0, nonvanishing
holds for positive m. For a justified upper height H, the inequality
(|alpha|H+|beta|)/g<1 then contradicts the ordinary nonzero integer
Q/g. If g has primes outside two and three, this conclusion uses
the integrality of Q/g; those primes cannot simply be counted in
the two-prime norm of Q. Restricting g to its two-prime part is a
weaker sufficient test directly on that norm.

For mu=3,p=2,r=5,s=2,j=4 and the subsequent exponents 2,1,
(4)--(5) recover rho=1471,Delta=1536,g=32 and the preceding
quadratic. At the ordinary open lift m=1471 its norm is exactly
one. Excluding this lift requires a further closed-minimum fact,
as in [[theory/g0_cycles/L2960_descent_guarded_context_polynomials/_index|the guarded polynomial repair]].

Forcing changes require a new context and fixed divisor. A literal
clearing still multiplies the raw expression by q^2. The displayed
factor c in (4) does not justify dividing an ordinary value by c
without an additional divisibility proof.

The finite domain checks 5840 identities at two whole ordinary
lifts for mu=3,5; c=1,-1,5,7; p=1..4; r=1..9; the next exponent
2 or 3; and every allowed s,j. All nonzero ordinary raw values
retain their norm floors. The identity is general; a theorem
selecting parameters whose strict threshold exceeds the same
source's justified height remains open.
