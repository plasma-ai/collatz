---
name: theory/g2_divergence/L9433_ternary_refinement_character_law/_proof
title: "Proof: Ternary refinement character law"
desc: "Exact two-refinement correlations, a product digit law and an eight-over-twenty-seven bound for three successive digit annihilators."
tags: []
sources: []
created: 2026-10-28T03:48:09Z
updated: 2026-10-28T03:48:09Z
---

# Proof: Ternary refinement character law

***

## Two-refinement correlation

Fix a clock sector and rows s=0,...,M. Put

    a_s=ceil(s rho-theta), n_s=3^a_s 2^(M-s),
    y=3^h R 3^theta / 2^M,
    F_lambda(y)=(-1)^(sum_s lambda_s floor(n_s y)), lambda in F_2^(M+1).

Here a_0=0, increments of a_s are zero or one, and a plateau has at most
two rows because 2rho>1. The aligned row multiplier is either one or
three, so it does not change parity. Increasing the refinement from h to
h+1 replaces y by 3y.

For every nonzero lambda, F_lambda has average zero on [0,2). Indeed let
k be the least 2-adic valuation among its selected n_s. Translating by
2^(-k) flips precisely that selected factor and leaves the others fixed.
The same applies to F_lambda(3y).

Set g(x)=(-1)^(floor(x)+floor(3x)), a function of period one. Apart from
endpoints, direct division of [0,1) into six pieces gives the pointwise
identities

    sum_(j=0)^2 g(x+j/3)=1,
    sum_(j=0)^2 g(x+j/3)g(2x+2j/3)=-1.

Group the selected n_s by their exponent a_s of three. Each nonempty
group has one row or two adjacent rows, the latter with frequency ratio
two. Average over translations by 1/3^(a+1) for the lowest remaining
group. Every higher group is invariant, and the displayed identities
replace the lowest group by +1/3 or -1/3. Induction gives exactly

    E[F_lambda(y) F_lambda(3y)] = (-1)^e / 3^g,

where g is the number of occupied a-levels and e the number occupied by
both rows. In particular, the uniform-period measure of

    lambda.W^h = lambda.W^(h+1) = 0 mod 2

is (1+(-1)^e/3^g)/4, at most 1/3. This is uniform in M and lambda.
It is an arithmetic statement about the clock's two-prime frequencies,
not an independence assumption on the original orbit.

## Digit law and successive refinements

The actual refined difference at any legal level is

    p_t^(h+1)-3p_t^h=(0,2^t d_t^h), d_t^h in {0,1,2}.

Its aligned window column is D^h=W^(h+1)-3W^h. On clean phase windows
every entry is in {0,1,2,3,6}, hence is at most six. Its parity character
is F_lambda(y)F_lambda(3y).

The exact joint law of the bits of D^h on a period follows from all the
Fourier moments above. Different a-level groups are independent. A
single-row group has probabilities 2/3,1/3 on 0,1. A two-row group is
uniform on (0,0),(0,1),(1,0). For any affine subspace of codimension r,
this product law assigns mass at most (2/3)^r. To verify the tensor step,
eliminate one group from r independent equations. If its coefficient
block has rank k, each consistent fiber has mass at most (2/3)^k;
the consistency equations on the other groups have rank r-k. For a
two-row group the rank-two fiber has mass 1/3<=4/9, so induction applies.

There is a stronger useful way to remove the last defect. Put
G_lambda(y)=F_lambda(y)F_lambda(3y). Remove any common factor 3^a from
the n_s; this does not change its distribution. The lowest a-level is
now zero. Conditional on 3y mod 1, the identities above show that
the conditional expectation of G_lambda(y) is either +1/3 or -1/3,
times a fixed sign contributed by the higher groups. Hence

    Pr(G_lambda(y)=+1 | 3y mod 1) <= 2/3.

Conditioning repeatedly on the future tripling coordinate proves

    Pr(G_lambda(y)=G_lambda(3y)=G_lambda(9y)=+1) <= 8/27.

These are exactly the three equations annihilating the digit columns
between refinements h,h+1,h+2,h+3. Thus their simultaneous zero set
has period measure at most 8/27 for every nonzero lambda. No fresh
original seed has been introduced.

These are uniform-period laws, not a claim that the actual orbit samples
that period uniformly. L9434 supplies the phase-weight conversion.
The ternary plateau length at most two is essential. With multiplier
five, plateaus can have length three and the analogous conditional sums
take more than one value. The finite changed-multiplier tests assert no
quinary exclusion theorem.
