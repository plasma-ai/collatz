---
name: theory/models_computation/pair_trace/L1402_repeated_return_budget/_proof
desc: "Unequal-frequency shadows force positive height cost, whereas repeated expanding adjacent returns force the same cost to be nonpositive."
tags: []
sources: []
created: 2026-10-24T19:10:00Z
updated: 2026-10-24T19:10:00Z
---

# theory/models_computation/pair_trace/L1402_repeated_return_budget/_proof

***

This is the author-recorded proof of
[[theory/models_computation/pair_trace/L1402_repeated_return_budget/_index|L1402]].
All limiting deductions are mathematical arguments below; finite checks are
arithmetic evidence, not independent verification of the theorem.

## Prefix transfer

Extend T to rationals with odd denominator, using numerator parity in
lowest terms. If two such numbers differ by an element of 2^K Z_(2),
their first K parities coincide: each step divides their difference by 2
and multiplies it by either 1 or 3. Along a prefix with A odd entries,
the difference after t steps is 3^A 2^(-t) times the initial difference.
No random choice of high bits is involved.

The negative pair (-18,-17) enters, respectively, the exact cycles

~~~text
(-7,-10,-5),
(-17,-25,-37,-55,-82,-41,-61,-91,-136,-68,-34).
~~~

Their odd frequencies are 2/3 and 7/11. Neither hits -1. Therefore at
the ordinary positive adjacent start n=2^K-18,

~~~text
d_K=K/33+O(1), L_0=2K log 2+o(1).
~~~

Let ell=2 log 2. Summing the assumed drift bound to time K and applying
coercivity gives

~~~text
V_0 >= c d_K^2-C_0-C_1 K.
~~~

The common-beta hypothesis at this start consequently implies
beta ell^2>=c/1089>0. In particular beta is strictly positive.

## An expanding rational adjacent return

Put A=3^14, M=2^22, C=10623730. The two parity words

~~~text
0111111111001101101000,
1111111111011000000011
~~~

have length 22 and 14 odd entries each. Composing their affine branches
gives intercepts C and C+M-A, respectively. These are the actual words
at starts 1817598 and 1817599. Their return is 2072698 and 2072699.
Thus the same words, wherever realized, give

~~~text
T^22(x)=(Ax+C)/M,
T^22(x+1)=T^22(x)+1.
~~~

The fixed point and multiplier are

~~~text
alpha=-C/(A-M)=-2124746/117733, mu=A/M>1.
~~~

Direct rational iteration verifies these same words at alpha and alpha+1,
so both are period-22 points. Their a-valuations have maxima 9 and 12;
neither orbit hits -1. These finite statements are recomputed in the
evidence, including the affine coefficients. Minimality of the period
is unnecessary.

For the positive integers n_K in the statement,
n_K-alpha=2^K b_K/117733. Prefix transfer makes every first-K parity
agree with the rational cycle. With R_K=floor(K/88), at every 22-step
return up to time 22R_K<=K/4 one has

~~~text
Y=X+1, d=0,
T^(22r)(n_K)-alpha=mu^r(n_K-alpha).
~~~

Since 1<=b_K<=117733, log(n_K-alpha)=K log 2+O(1), uniformly in K.
Consequently

~~~text
L_0/K -> ell,
L_(22R_K)/K -> ell+eta, eta=log(mu)/44>0.
~~~

Summing the upper drift over 22R_K=O(K) steps, then dividing by K^2,
the common-beta hypothesis gives

~~~text
beta[(ell+eta)^2-ell^2]<=0.
~~~

The bracket is strictly positive. This contradicts the positive beta
forced by the unequal-frequency pair and proves the theorem. The
[reservoir bounds](reservoir_bounds.md) verify the claimed applications.

## Scope of the arithmetic witnesses

Both limits are taken through explicitly constructed positive integers.
Negative rational cycles provide finite parity certificates only. They are
neither positive counterexamples nor new inputs replacing a fixed annulus.
The theorem refutes a uniformly quantified supplier; it does not refute
universal convergence or its equivalent signed-reset estimate. The cyclic
controls in the linked research argument remain unchanged.
