---
name: theory/g0_cycles/L2186_unit_denominator_certificates/_proof
desc: >-
  Common reduced denominators, primitive numerators, bounded row-difference
  reduction and the covolume calculation, with explicit offset controls.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/L2186_unit_denominator_certificates/_proof

***

## Common denominator and the unit gcd

Multiplying 2^e_i=3+1/y_i gives 2^E>3^K. Iterating the actual rows
gives D*y_i=N_i, with positive odd integers N_i and D=2^E-3^K prime
to six. Thus every reduced denominator divides D.

For p prime to six, a negative valuation of y_i is unchanged by
y_(i+1)=(3y_i+1)/2^e_i. A nonnegative valuation remains nonnegative.
Around a connected cycle, either all valuations are nonnegative or all
negative valuations are the same. Consequently all reduced denominators
coincide, say q. Every n_i=qy_i is individually prime to q. A common
divisor g of the n_i divides q, by 3n_i+q=2^e_i*n_(i+1). Since g is
also prime to q, g=1. This is where the literal unit forcing is used.

## Bounded representative

Let w_i=3 delta_i-2^e_i delta_(i+1). The row matrix W has determinant
of absolute value D, including the K=1 convention w_0=3-2^e_0.
Every w_i.y=-1. For K>=2 the K-1 vectors

    u_i=w_i-w_(i-1),       1<=i<K,

are independent: a dependence would be a dependence among the rows of
the invertible W. They lie in y-perp and hence form a real basis of it.

Since gcd_i n_i=1, choose an integer c_0 with c_0.n=1. Its component
normal to y-perp is n/||n||^2. Write its remaining component as
sum beta_i u_i and round each beta_i to a nearest integer z_i. Then

    c=c_0-sum z_i u_i

is integer and c.y=1/q. Each coordinate of n/||n||^2 has absolute value
strictly below one when K>=2, since all n_i are positive integers.
Each column of W contains a 3 and a term of magnitude at most 2^e_max.
Each row occurs at most twice in the u_i, so

    sum_i |(u_i)_j| <= 2(3+2^e_max).

Therefore |c_j|<1+3+2^e_max. Integrality gives
|c_j|<=3+2^e_max. If K=1, gcd n_0=1 makes c_0=1 sufficient.

When q>1 this representative has value and core exactly 1/q<1. When
q=1, every integer combination is integer; any nonzero such value has
integer two-prime core at least one. Both stated equivalences follow.
No conclusion that q>1 has been proved.

## Exact kernel index

Replacing the rows of W by w_0,u_1,...,u_(K-1) is an integer row
operation of determinant one. Its volume is D. The normal height of
w_0 over y-perp is |w_0.y|/||y||=1/||y||. Thus the lattice L generated
by the u_i has covolume D||y|| inside y-perp.

The full integer kernel Lambda={c in Z^K:c.n=0} has covolume ||n||.
To see this without a primitivity assumption left implicit, elementary
integer column operations reduce the primitive row n to (1,0,...,0).
Their unimodular inverse gives an integer v with n.v=1 and a basis
of Lambda which, together with v, has volume one. The normal height
of v is 1/||n||, so Lambda's covolume is ||n||=q||y||.
The covolume ratio is [Lambda:L]=D/q. For K=1 both kernels are zero,
their index is one, and q=D because the single numerator is one.

## Offset scope and controls

For rows m y_i+c=2^e_i*y_(i+1), when a common reduced denominator
q is available, the same elementary row argument only gives
g=gcd_i(qy_i) dividing c. The value module is (g/q)Z, not necessarily
(1/q)Z or (c/q)Z. The offset-59 integer control
(217,355,281,451,353,559) has g=1, so its module is Z, not 59Z.

A sharper counterexample to arbitrary-offset detector equivalence is
the positive 3x+25 rational cycle (125,275)/7 with exponents (1,3).
Its module is (25/7)Z. Since 25 and 7 are prime to six, every nonzero
element has two-prime core at least 25/7>1 despite nonintegrality.
The unit gcd step cannot be omitted. Changing multiplier also requires
stating which primes a generalized core removes.

For all integer controls, including 3x-1, 5x+1 and the trivial cycle,
integer combinations remain integer and have no subunit nonzero core.
The theorem uses the same rational value in both incident equations and
connected closure; independent row lifts do not provide its hypotheses.
