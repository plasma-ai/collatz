---
name: theory/g1_tower/L3754_independent_head_barrier/_proof
title: Independent phases and compatible integer heads
desc: Fourth moments give a full-correction lower bound; private divisors and finite-word affine resultants establish the exact independence witnesses.
tags: []
sources: []
created: 2026-10-28T19:54:03Z
updated: 2026-12-09T08:21:53Z
---

# Independent phases and compatible integer heads

All measures are normalized Haar. First condition on w and put
f_b=1-w^(L_b). Independent phases give

    E_c |sum_b c_b f_b|^2=sum_b |f_b|^2,
    E_c |sum_b c_b f_b|^4=2(sum_b |f_b|^2)^2-sum_b |f_b|^4.

Integration in w gives integral |f_b|^2=2 and integral |f_b|^4=6.
For unequal lengths the product of two squared moduli has integral 4;
for equal lengths it has integral 6. Thus

    integral |R|^2=2B,
    integral |R|^4=8B^2-2B+8E<=12B^2-6B.              (1)

## Mass and every normalized full correction

For any nonnegative random variable Y with mean r and second moment A,
Cauchy--Schwarz above level z<r gives Pr(Y>z)>=(r-z)^2/A. Layer cake
then gives

    integral log(1+Y)>=r^2 I(r)/A,
    I(r)=integral_0^r (1-z/r)^2/(1+z) dz.

This is the general moment estimate in
[[theory/g1_tower/L3715_lag_correlation_mass_bounds/_proof|L3715's proof]],
and needs no positivity of the coefficients of R. Apply it with r=2B
and (1). Since I(2B)>0 and A<=3(2B)^2, M_R>=I(2B)/3.
For distinct lengths A=8B^2-2B, so M_R>=I(2B)/2 is also valid.

The residual comparison in
[[theory/g1_tower/L3752_shifted_character_consumer/_proof|L3752's proof]]
uses only R=(1-w)Z and uniform w; it applies here and gives
M_Z>=M_R-log4. The elementary estimate
I(r)>=log(r+1)-3/2 for r>=2 now yields

    M_Z>=(1/3)log(2B+1)-1/2-log4.

For any full h with the stated integrable logarithm, Jensen gives
log integral |h|^2(1+|Z|^2)>=M_Z+2 integral log|h|>=M_Z.
This proves the energy bound without a degree or support restriction.
It excludes a B-uniform supplier in the independent model, not a bound
depending on one fixed integer source.

## A certificate without factoring the large source

The integer source is

    n=33900343219744368874648456251823985774726782171489042407263334407935.

Its nine globally present-dominated anchors are certified by
[[theory/g1_tower/L3751_deep_return_positive_cost/_index|L3751]]. The
complete block heads are at times 0,9,22,39,60,85,114,147,184, with
lengths 9,13,17,21,25,29,33,37,41. For each shifted head y_b remove
powers of 2 and 3. Repeatedly divide the remaining core by its gcd with
the product of all other cores. The final divisor p_b divides y_b and
is coprime to 6 and every other head. The retained exact divisors all
exceed one; their bit lengths are

    217,217,219,219,230,239,246,264,280.

In any multiplicative relation among the heads and 2,3, valuation at a
prime divisor of p_b forces the coefficient of head b to vanish. This
holds for every b. A relation among w and the c_b then has all head
coefficients zero, and its time coordinate forces the w coefficient
zero. The character homomorphism therefore has full torus image, proving
the product Haar law. The retained divisors and their coprimality, not
their bit lengths, are the certificate. Formula (1) gives 18 and 630;
the evidence also recomputes these by exact sparse convolution.

## Arbitrary finite compatible words

Fix a finite word with total length L and full blocks 1^(d_i)0. Its
initial parity residue r modulo 2^L can be constructed one bit at a
time: changing the next unused input bit toggles the next parity because
the relevant odd numerator multiplier is invertible modulo 2. Thus all
n=r+2^L k realize the word. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) At its block heads the shifted values have
the form y_i=A_i k+B_i, with positive integer A_i.

Along an odd step both A and B scale by 3/2. Along an even step they
become A/2 and (B+1)/2, so B/A increases by 1/A>0. Hence B_i/A_i
strictly increases from one head to the next. All pairwise resultants
A_i B_j-A_j B_i are nonzero integers.

Choose distinct primes p_i avoiding 6, every A_i and every pairwise
resultant. Only finitely many primes are forbidden. Modulo p_i the
choice k=-B_i/A_i makes exactly head i zero, since all other linear
forms have different roots. The Chinese remainder theorem imposes these
choices simultaneously. Adding a sufficiently large multiple of the
product of the primes gives a positive integer n with the prescribed
word. Each p_i is private to its head. The preceding valuation argument
proves independence of all joint block characters.

The retained examples have depths [3,5,7,9] and
[4,8,12,16,20,24,28,32], with word lengths 28 and 152. Exact replay
checks the actual integer parities and the private prime lists
[5,11,13,17] and [13,29,31,37,41,47,53,61]. These finite examples test
the construction; the proof applies to every such finite word.

No common n across arbitrarily long words is supplied. Global
present-dominated status is asserted only for the fixed L3751 source,
not for the varying examples. This preserves the integrality distinction
needed by the H1 target. The result and its witnesses are author-recorded.
