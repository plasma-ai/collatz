---
name: theory/g1_tower/L3281_three_phase_higher_jets/_proof
desc: |
  Complementary-minor inequalities use partial packets safely, and an
  increasing packet-increment formula replaces exact-jet concavity.
tags: []
sources: []
created: 2026-10-26T11:30:00Z
updated: 2026-10-26T11:30:00Z
---

# theory/g1_tower/L3281_three_phase_higher_jets/_proof

***

## Partial packets give lower bounds

Put `q=3/2`, `z=4/3` and use the moment expansion in
[[theory/g1_tower/L1464_three_phase_hankel_valuation/_proof|L1464]].
At the compatible seed, `v_j=z^(j+1)u_j`. The sequence u has three
Fourier nodes at each level l not divisible by three, and one at a
level divisible by three. A level-l node has valuation `l/3`; its
weight has valuation

    w(l)=2(l-1)+phi(l)-(2/3)1_(3 does not divide l).

The valuation of a difference of distinct nodes is the smaller of
their valuations. In particular the sorted first r levels are the
`kappa_i` in the statement, whether or not the last packet is complete.

For consecutive row and column exponents `0,...,r-1`, each
Cauchy--Binet term has valuation

    2r(r+a)+sum_i [w(l_i)+(2(r-1-i)+a)l_i/3].

Here `l_i>=kappa_i`. For `a>=0` the coefficient of `l_i` is
nonnegative and w is strictly increasing on integer levels. Thus every
term has valuation at least `R_r(a)`. This is only a lower bound when
several subsets meet it. It remains valid after summing the convergent
moment expansion. For `r=n` and `r=n-1`, all packets are complete and
the values used in L1464 and L3001 are exact.

More generally, take increasing exponent sets U and V of size r in
`{0,...,n-1}`, and put

    d=sum U+sum V-r(r-1)>=0.

Each generalized alternant is its ordinary Vandermonde times an
integral Schur polynomial. The two Schur degrees sum to d. Every node
has valuation at least `1/3`, so their product has valuation at least
`d/3`. The extra z powers contribute `2d`. Consequently the tail minor
with these exponent sets has valuation at least `R_r(a)+7d/3`, and in
particular at least `R_r(a)`. This argument requires no nonvanishing
assertion for a partial-packet minor.

## Bound each mixed cofactor

Write the determinant pencil at its seed as

    D_(n,a)(rho+Y)=det(T+Y A),
    T_ij=v_(i+j+a)(rho),  A_ij=-3q^phi(i+j+a).

The coefficient of `Y^k` is the sum over row and column subsets I,J of
size k of the signed products `det A_(I,J) det T_(I^c,J^c)`.
Set `r=n-k`. The tail factor has valuation at least `R_r(a)` by the
preceding argument.

Discrete convexity of phi gives the exchange inequality

    phi(i+j+a)+phi(i'+j'+a)>=phi(i+j'+a)+phi(i'+j+a)

for `i<=i'`, `j<=j'`. Therefore a permutation term in the homogeneous
minor has exponent sum at most its order-preserving pairing. If
`I={i_0<...<i_(k-1)}` and `J={j_0<...<j_(k-1)}`, then
`i_t,j_t<=r+t`, and phi is increasing on nonnegative integers. Hence

    sum_t phi(i_t+j_(pi(t))+a)<=sum_(t=0)^(k-1) phi(2(r+t)+a).

Since `v2(q)=-1` and 3 is a unit, every homogeneous permutation term,
and thus the homogeneous minor, has valuation at least the negative
of the right side. A zero minor causes no problem. Every mixed
cofactor consequently has valuation at least

    R_(n-k)(a)-sum_(i=n-k)^(n-1) phi(2i+a).

The same lower bound holds for `D_(n,a)^[k](rho)`. This proves the
sharper bound before normalization, without isolating a leading term.

## Increasing increments and alignment

The difference between consecutive packet bounds is

    R_r(a)-R_(r-1)(a)=4r-2+2a+w(kappa_(r-1))+a kappa_(r-1)/3+(2/3)sum_(i=0)^(r-2) kappa_i.

It is increasing in r for `a>=0`: the levels and w are nondecreasing,
and the first term strictly increases. Thus

    R_n(a)-R_(n-k)(a)<=k(R_n(a)-R_(n-1)(a)).

Also `phi(2i+a)<=phi(2n-2+a)` for the k terms at issue. It follows that

    Gamma_(n,a,k)<=k[R_n(a)-R_(n-1)(a)+phi(2n-2+a)].

The bracket is L3001's exact first-jet loss `Delta_(n,a)`. More
precisely, the successive k-increments of Gamma are
`R_(n-k)(a)-R_(n-k-1)(a)+phi(2(n-k-1)+a)`; they decrease with k.
This proves concavity of the bounding profile, not concavity of the
exact losses.

For fixed k, `R_n(a)-R_(n-k)(a)` is affine in a with nonnegative slope
`2k+(1/3)sum_(i=n-k)^(n-1) kappa_i`, and each added phi term is
nondecreasing in a. Thus Gamma is nondecreasing in a. In particular,
for `0<=a<=n` its upper bound is `Gamma_(n,n,k)<=k ell_n`.

The scalar taking the raw determinant to its aligned primitive form
has dyadic valuation `V*-R_n(a)`. Multiplication by this scalar changes
every Hasse valuation by the same amount. Each generator therefore
satisfies the asserted bound, and the bound survives integer linear
combinations. Integral coefficients and `rho in Z_2` give the additional
lower bound zero. Nothing here requires that the generators span all
degree-at-most-n polynomials.

## Integer roots and controls

If `M=rho` is a fixed positive integer, then `Q^[k](M)` is an ordinary
integer and

    |Q^[k](M)|<=binom(n,k)||Q||_1 M^(n-k).

When the strict bound in the statement's corollary holds, that integer
is smaller than the power of two dividing it, so it is zero. The first
K zero Hasse values are exactly divisibility by `(X-M)^K`. The space
of these multiples in degree at most n has dimension `n+1-K` for
`1<=K<=n+1`. A rational seed can be treated by clearing its fixed
denominator; finite prefix realizers alone do not give this premise.

For multiplier 5, `v2(q)=-1`, `v2(z)=2`, and all Fourier weight and
node-difference valuations above are unchanged. The homogeneous
prefactor is again a unit. Either offset sign changes that prefactor
by a sign and changes the compatible seed accordingly. Thus the same
jet bounds hold. They supply no height bound and exclude no control
cycle. In particular no cyclic bank or original-seed-seven root is
discarded. Arbitrary nonperiodic reset tapes do not supply this
Fourier expansion and are outside the theorem's scope.
