---
name: theory/models_computation/L9662_guarded_affine_orbit_selection/_proof
desc: "A zero-free affine family has an exact finite orbit minimum and explicit coefficient costs."
tags: []
sources: []
created: 2026-10-28T20:20:00Z
updated: 2026-10-28T20:20:00Z
---

# theory/models_computation/L9662_guarded_affine_orbit_selection/_proof

***

## Guarded family

All original coordinates have odd numerators and D is prime to six.
Thus b>=1 in the stated factorization. The exponent-one relation
u=-3E_h+2E_(h+1) has image one. Direct evaluation gives

    F_t=(r-epsilon t)+t a=r(D+tV)/D.

D+tV is odd for every integer t. It cannot vanish, and v_2(F_t)=b-1.
The displayed mass and height bounds follow from mass(u)=5,
height(u)=3 and the triangle inequality. They remain upper bounds
when the coordinate a coincides with an endpoint of u.

## Exact finite orbit minimum

More generally let U be odd, V be nonzero and even with 3 not dividing V,
and let D>0 be prime to six. Put M=|V|. Multiplication by 3^(-1)
is a permutation of the odd residue classes modulo M. Its centered
representatives h_j lie in (-M/2,M/2] and are odd and nonzero. There
are M/2 possible states. They can be computed by

    h_(j+1)=(h_j+delta_j M)/3,

where delta_j in {-1,0,1} is the unique choice making the numerator
divisible by three. This representative is still centered.

Let m be the least absolute value in the full orbit starting from U.
It is prime to three: if a minimizing h were divisible by three,
its next representative would be h/3, a smaller nonzero value.
For any integer t, write U+tV=3^j z with 3 not dividing z. Then
z=U*3^(-j) modulo M, so |z|>=|h_j|>=m. Conversely an index j attaining
m gives the integer

    t=(3^j h_j-U)/V,

and the value U+tV=3^j h_j has normalized numerator exactly m.
This proves

    min_(t in Z) sigma((U+tV)/D)=m/D.

Multiplication by r, a product of powers of two and three, leaves
sigma unchanged. Taking U=D proves the source theorem. The bound
on t follows from |h_j|<=|V|/2. If the first tested representative is
already in the band |h_j|<D but still divisible by three, it also
supplies a successful form; the first band index need not be the
least valuation or the cheapest successful coefficient.

## Ordinary controls and the pointwise failure

If a is an odd integer, then D divides B and, since D is prime to six,
D divides H. Thus every h_j is a nonzero multiple of D, while h_0=D
because |V|>=2D. The minimum is exactly D. Removing the zero fibre
has therefore not forced a strict small norm on an ordinary source.
The same reasoning works with the native {2,p} norm for p=3 or 5;
for p=5 use centered digits -2,-1,0,1,2.

For a=151/5 the plus channel has B=156=2^2*3*13, V=26 and full orbit

    5, -7, -11.

The minus channel has B=146=2*73, V=146 and full orbit

    5, -47, 33, 11, -45, -15, -5, 47, -33, -11, 45, 15.

In each case the least absolute value is five, so both minima equal
one even though gcd(151,5)=1. This is a rational point counterexample
to pointwise forcing, not a counterexample on a complete source.

## Conditional supplier

A complete source whose channels include some h_j with |h_j|<D
has a nonzero small-norm certificate with all costs above explicit.
[[theory/models_computation/L9663_source_local_smooth_division/_index|Source-local division]] compiles it to a literal even-sum
residual. On one ordinary positive source such a residual is an even
integer strictly between zero and one, a contradiction. The assertion
that every nonterminal ordinary source supplies a channel remains
open and target-equivalent by this consumer and vacuity. The theorem
above is not that assertion.
