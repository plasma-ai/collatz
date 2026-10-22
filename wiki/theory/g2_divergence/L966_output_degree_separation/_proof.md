---
name: theory/g2_divergence/L966_output_degree_separation/_proof
title: Proof of the finite output-degree comparison
desc: |
  Exact order-module reduction and a primitive integral splitting
  certify both full normal-degree lattices. Gauss inequalities give
  whole-lattice lower bounds; retained larger slices give the replacement.
tags: []
sources: []
created: 2026-10-21T17:15:01Z
updated: 2026-10-21T17:15:01Z
---

# Proof of the finite output-degree comparison

***

This is an author-recorded computational proof by Plasma AI of
the [[theory/g2_divergence/L966_output_degree_separation/_index|claim]].
All coefficients and comparisons are exact integers or rationals.
The [[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/simultaneous_output_selection/evidence/_index|evidence
page]] identifies the literal inputs and complete command.

## The whole degree-s plane

The pairs `(1,trunc_(N-1) F)` and `(0,X^N)` form a basis of
A_N over Q[X]. Cancel leading terms in a common component
until the two rows have distinct leading components, breaking
ties in favor of P. Every cancellation preserves the polynomial
module and determinant. The checker verifies the final order
identities, determinant X^N, distinct leading components and
two degrees equal to s, with N=2s.

Predictable degree shows that no nonzero member of A_N has
degree below s, and that its degree-s slice is exactly the rational
span of these two rows. The order equations at indices s through
2s-1 then show the Hankel matrix is nonsingular: a null vector
would give a nonzero pair of degree below s. Thus the claimed
normality is checked from a complete module basis.

Divide the two Q coefficient vectors by their original L_k and
clear their rational denominators and scalar contents. Call the
resulting independent integer vectors u,v, with u primitive.
The checker constructs an integral covector alpha with
`alpha(u)=1`. Put

~~~text
b=alpha(v), g=gcd(v-bu), w=(v-bu)/g.
~~~

Then alpha(w)=0 and w is primitive. The complete integer lattice
of the rational plane is `Z u+Z w`. Indeed, for any integral
z in that plane, alpha(z) is an integer and
`z-alpha(z)u` is an integral rational multiple of primitive w,
so its coefficient is an integer. This proves saturation at
every prime without a prime inventory or a basis-dependent
index assumption. Numerators reconstructed by exact convolution
are integral and obey all N order equations.

An integer basis reduction has its transformation and determinant
checked exactly. Subsequent swaps and integral row subtractions
give a Gauss basis u,v, with

~~~text
A=<u,u>, B=<u,v>, D=<v,v>, 0<A<=D, 2|B|<=A.
~~~

For every nonzero integer pair (a,b),

~~~text
||au+bv||_2^2 >= A(a^2-|ab|+b^2) >= A.
~~~

Thus A is the exact squared Euclidean first minimum of the
entire plane. Every centered vector has s+1 possibly nonzero
coordinates, so its sup norm is at least `sqrt(A/(s+1))`.
The checker establishes the following exact comparisons:

| r | Squared minimum lower comparison | Two basis sup norms | Actual-degree allowance |
| --- | --- | --- | --- |
| 129 | `A>(195)2^(2*1463)` | both `<2^1466` | `[2^1554,2^1555)` |
| 171 | `A>(258)2^(2*2183)` | both `<2^2187` | `[2^2027,2^2028)` |

At r=171 it also directly checks
`A>(258)(343^16 3^684 729^85)^2`. This is the universal
failure of that finite allowance on the whole degree-257 plane.
At r=129 both reduced outputs fit their degree-194 allowance.
The determinant evaluated at x is nonzero in both cases, so
the two rows cannot both lie on any prescribed evaluation line.

## The larger slice on the same source

For each retained row the checker reconstructs Q using the same
original L_k, reconstructs P by exact truncated convolution,
checks every formal order equation and the actual pair degree,
and bounds the centered sup norm. The 66 rows for r=129 have
rank `2*226-388+2=66`. The 84 rows for r=171 have rank
`2*298-514+2=84`. The reduced order bases above prove that
these are the full dimensions of the two slices.

The respective norm bounds are `2^41` and `2^50`, both much
smaller than Hmid and the actual-degree allowances. Exact
evaluation of their two components gives rank two. At r=171,
adding shifts by 2X raises the spanning slice from degree 298
to D0=299, at a norm cost at most three: the centered shift
factor is `2L_(k-1)/L_k`, either two or three. The checker
verifies rank 86 of this enlarged short family. At r=129 the
66 rows already span the D0=226 slice.

Consequently both entire Hmid spans equal A_N[D0]. Their
polynomial modules are A_N, since D0 contains its two reduced
basis degrees. Their extra determinant factor D_mid is a unit;
in particular e_mid=0. These examples do not model the
forced-line antecedent of the uniform output question.

## Positive finite cylinders and their limit

Expand each symbol into the required individual depths (2+eta,2,2)
and expand a depth k into k odd shortcuts followed by one even
shortcut. If B is that finite parity length, k its number of
odd steps and c its affine carry, the ordinary shortcut relation is

~~~text
2^B y_B=3^k y_0+c.
~~~

Choose the least nonnegative residue
`y_0=-c/3^k mod 2^B` and set Z_0=y_0+1. Its initial odd
step makes y_0 positive. The checker follows each depth directly:

~~~text
Z=2^k mod 2^(k+1),
Z_next=(3^k Z+2^k)/2^(k+1)>0.
~~~

All these statements hold over the integers. For the resulting
finite A=217-128Z_0, the rank-two short evaluations include an
escaping pair. These finite anchors depend on their prefixes;
no infinite realization or fixed-source forcing is inferred.
