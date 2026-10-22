---
name: theory/g2_divergence/L965_simultaneous_output_quotient/_proof
title: Proof of the actual output quotient and its paid correction space
desc: |
  Bounded polynomial growth supplies exactly the correction space of
  the smaller joint-division lattice. Local determinant division removes
  all polynomial relations and isolates the remaining integral image.
tags: []
sources: []
created: 2026-10-21T17:15:01Z
updated: 2026-10-21T17:15:01Z
---

# Proof of the actual output quotient and its paid correction space

***

Use the notation of the [[theory/g2_divergence/L965_simultaneous_output_quotient/_index|claim]].
All dimensions are over Q, and a pair's degree is the larger component
degree. The argument is author-recorded by Plasma AI. Its conclusions
are algebraic identifications and an integral lifting estimate; no
uniform small escaping class is claimed.
For the consumer comparisons below, put `epsilon=h-t` and
`H_p=n^(4p)3^(pr)`. These are not additional small-class assertions.

A few polynomial-module facts used below follow directly from leading
terms. Start from `(1,trunc_(N-1) F)` and `(0,X^N)`, a basis of
A_N. Repeatedly cancel the larger leading term when two rows have
it in the same component, breaking degree ties in favor of P. This
preserves the module and decreases the ordered leading term. The
result has distinct leading components, so polynomial combinations
have predictable degree. At a normal index s, no nonzero member of
A_N has degree below s: its equations from s through 2s-1 give
the nonsingular reversed Hankel matrix on its Q coefficients.
The two reduced degrees add to N and therefore lie between s and
s+2. Applied to generators of M, the same elimination gives a
basis with both degrees at most D_0. Its degrees add to N+delta.
This proves the dimension formulas used below; r>=128 puts D_0
above both reduced degrees of A_N.

## Qualification of the whole lower-degree family

For `D_0+1<=j<=3r`, the order equations in original coordinates
have the normalized entries, with `z=j-a` and
`v=S_(j-k)-S_(a-k)`,

~~~text
2^v 3^(z-v)      if z>=0,
2^(-z+v)3^(-v)   if z<0.
~~~

They are positive integers bounded by `3^|j-a|`, and their
height exponents sum to

~~~text
sigma=floor(r^2/4)+h ceil(r/2)+h(h-1)/2.
~~~

If rho is their rank, the integer-box fiber argument gives
`(H_mid+1)^kappa < (D_0+1)^rho 3^sigma`, with `rho<=r+h`.
Set `k_0=s-r-h`. Alignment implies

~~~text
h<=r/4+3/4, k_0>=r/4-5/4,
sigma<=13r^2/32+9r/16+9/32,
(7r/4)k_0-sigma >= (r^2-88r-9)/32 > 0,
7k_0-(r+h) >= r/2-19/2 > 0.
~~~

Thus kappa is less than k_0. The full slice has dimension
`2D_0-N+2=r-2h+1`, so U has dimension greater than
`D_0-s+1`, the maximum for a rank-one polynomial module.
It has rank two. Predictable degrees give `delta<=kappa`, and
`kappa<=k_0-1<=t`. Finally
`ceil(7r/4)+t<=2r+1` gives `3^t H_mid<=H_2`.
Evaluation rank zero is impossible under forcing: a nonzero
least-degree member of S could divide jointly by C, decrease
degree and norm, and remain in S. Rank one implies
`1<=e<=delta`. This reproduces the required elementary
qualification without a private dependency.

## Exact polynomial growth supplies the correction space

A reduced basis of A_N has degrees adding to N, each between
s and s+2. A reduced basis of M has both degrees at most D_0.
These are the elementary leading-term arguments in the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/module_saturation/_index|polynomial
module analysis]]. Thus, for j at least zero,

~~~text
dim M[D_0+j]=dim U+kappa-delta+2j.
~~~

Put `g_j=dim U_j-dim U_(j-1)` for j at least one.
For j at least two, multiplication by X maps `U_(j-1)/U_(j-2)` onto
`U_j/U_(j-1)`, so the g_j are nonincreasing. They are at
least two: otherwise all later growth is at most one, whereas
the shifts of two polynomially independent elements of U have
dimension `2(j+1)` in U_j. The preceding dimension bound gives

~~~text
sum_(i=1..j)(g_i-2)<=kappa-delta.
~~~

Consequently `g_j=2` for every `j>=kappa-delta+1`. Since t is
at least kappa and delta is at least e, all e increments from
U_(t-e) to U_t are two. In particular

~~~text
dim U_t-dim U_(t-e)=2e.                            (1)
~~~

Choose R_0 in U with `Q_0(x)!=0`. All minors with R_0 are
divisible by C^e. Hence a pair in U_t whose Q component is
divisible by C^e has its P component divisible too. The Q-jets
of `R_0,XR_0,...,X^(e-1)R_0` have rank e, so the joint-root
subspace of U_t has codimension exactly e. Division identifies
it with V. Therefore

~~~text
W=U_(t-e) subset V, dim(V/W)=e.                    (2)
~~~

The inclusion follows directly by multiplying W by C^e:
only shifts through t occur. It requires no integral coefficients
in a selected generating presentation.

The space W is spanned by actual integral pairs
`Y^j R`, R in S, `0<=j<=t-e`, of norms at most

~~~text
H_corr=3^(t-e)H_mid.
~~~

They have degree at most `D_0+t-e`. The coordinate multiplier
for Y is `2L_(k-1)/L_k`, either two or three. Thus the
correction space is proved inside this specific output lattice;
it is not an application of the larger preimage's correction lemma.
Under forcing, the source functional vanishes on W.

Let pi be any rational quotient map on V with kernel W, and let
`Gamma=pi(V intersect Z^(D_0+t-e+1))`, with the integer
intersection understood in original centered coordinates. Its rank
is e: the integer intersection spans the rational space V, and pi
has rank e. A common denominator for pi puts its integer image in
a scaled copy of Z^e, so Gamma is discrete. Define the quotient
gauge by minimizing the centered sup norm
over all real lifts in V. Every gamma in Gamma of gauge B has
an integral lift of norm at most

~~~text
B+(dim W)H_corr/2.                                 (3)
~~~

Indeed choose an integral lift and a minimizing real lift. Their
difference is a real combination of an independent short integral
spanning family of W. Subtract the nearest integer multiple of
each member from the integral lift. Its remaining coefficients
have absolute value at most one half. No saturation of that
spanning family is required, but membership of gamma in the
actual image Gamma is required.

The correction in (3) is paid by a polynomial multiple of H_2,
well within H_4. What remains is a small escaping class in this
rank-e lattice, including all its prime-power costs. The rank
statement alone supplies no estimate for that minimum.

## An explicit class map with all polynomial relations removed

Write `D_mid=C^e E`, with `E(x)!=0`, choosing any nonzero
rational normalization. Define the C-saturation

~~~text
M^sat={R in A_N: C^e R in M}.
~~~

Then

~~~text
V intersect M=W, V/W = M^sat/M, dim_Q(M^sat/M)=e.      (4)
~~~

Here the equality of quotients means the natural inclusion induces
an isomorphism. To prove the first assertion, U_t surjects onto
`M/C^e M`: express a module element in generators from U and
reduce every coefficient polynomial modulo C^e. Only shifts
through e-1 are needed. As M is free of rank two, this quotient
has dimension 2e. Thus `U_t intersect C^e M` has dimension
`dim U_t-2e`, which is exactly `dim W` by (1). It contains
`C^e W`, so the two spaces are equal.

At the prime C, the row R_0 has a unit component. Elementary
elimination over the ring of rational functions regular at x
therefore puts M in the form generated by `(1,0)` and
`(0,C^e)` up to units. This follows by clearing the second
coordinate of the other basis row; its remaining coordinate has
valuation e because the determinant does. At every other
irreducible polynomial, multiplication by C is a unit. Hence
`M^sat/M` has dimension e. This also proves that the injective
map in (4), between spaces of dimension e, is onto.

There is a concrete quotient coordinate:

~~~text
theta(V)=remainder modulo C^e of det(R_0,V)/(X^N E)
          in Q[X]/(C^e).                              (5)
~~~

The division in (5) is polynomial division without remainder:
`C^e V in M` makes `det(R_0,C^e V)=C^e det(R_0,V)`
divisible by `X^N C^e E`. Cancel C^e to obtain the divisor
`X^N E` in (5). The local elimination just given shows that
theta has kernel W and rank e. Away from C, V already belongs
to M locally; at C its determinant with the unit row R_0 detects
the missing second coordinate. Thus (5) removes every exact
polynomial relation, not only constant relations among selected
generators. It gives an exhaustive rational image description.

The actual arithmetic object is still

~~~text
Gamma=theta(J_e),
escape <=> theta(V)(x)!=0.                             (6)
~~~

The escape equivalence follows from `E(x)!=0`, `x!=0` and
`Q_0(x)!=0`, since R_0 lies on the source line. To compute
Gamma from a given complete description of U, first impose the
original order equations and the rational linear equations for
`C^e V in U_t` on the centered integer coordinates. Clear each
equation's denominators and take its full integer kernel. Apply
theta to that kernel, then take an integer lattice basis of its
image. This construction includes all primes. Clearing a chosen
presentation's denominators, or saturating only its scalar
coefficients, need not compute this image.
The image lattice itself must not be enlarged to its saturation
in an arbitrarily chosen integral coordinate system on the quotient;
that would change which classes have integral centered lifts.

Every rational class in (4) has a representative of degree at
most D_0-1. Indeed write `C^e V=sum f_i R_i` with R_i in U
and divide `f_i=C^e q_i+r_i`, `deg r_i<e`. Subtracting
`sum q_i R_i` leaves `sum r_i R_i/C^e`, of degree at most
D_0-1. Its root lies in U_(e-1), hence in U_t. This operation
does **not** prove an integral representative of that degree.
The image of `J_e intersect A_N[D_0-1]` in Gamma is a
full-rank sublattice, but its index and lift heights are unpaid.
Indeed the rational low-degree space maps onto every class, and
clearing a rational basis's coordinates gives integer vectors in
that same degree slice. This proves full rank, not index one.

In particular, applying (3) to a real representative of low degree
may raise the final degree to `D_0+t-e`. That lift receives only
`729^(epsilon+e)H_4`, up to fixed polynomial factors. The
larger `729^(h+1)H_4` allowance requires an integral output
whose actual final degree is at most D_0-1. The two savings
cannot be combined without this additional integral argument.
