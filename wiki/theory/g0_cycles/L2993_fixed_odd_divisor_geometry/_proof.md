---
name: theory/g0_cycles/L2993_fixed_odd_divisor_geometry/_proof
desc: "Finite complete divisor bounds and an uncapped planar feasibility test for a form and its prescribed shift."
tags: []
sources: []
created: 2026-10-29T04:23:05Z
updated: 2026-10-29T04:23:05Z
---

# theory/g0_cycles/L2993_fixed_odd_divisor_geometry/_proof

***

The endpoint representation and native fixed divisor have their literal class meanings. A zero form may be assigned any positive divisor; it is handled in the parallel branch.

Use adjacent class-point coordinates t=(X-m_-)/Q, with paid interval
[t_l,t_h], epsilon=t_h-t_l>0. Write f for F's endpoint vector, o for O's,
and f_plus=f/2+kappa*o, where kappa=(mu-1)/2. The target has kappa=1;
the native multiplier-five identity has kappa=2.

Suppose both forms are strict with their positive native divisors a,b.
Then z=f/a and w=f_plus/b are integer vectors, strictly bounded by one
at both paid endpoints. If f and o are independent, so are z,w, and
det(z,w) is a nonzero integer. Put

    Z=(|O(t_l)|+|O(t_h)|)/epsilon.

The change from class coordinates to paid endpoints has determinant
epsilon, giving

    |det(z,o)| < Z,
    det(z,o)=(b/kappa)*det(z,w).

The analogous identity with w yields the complete bounds

    b<kappa*Z, a<2*kappa*Z.                         (DG1)

Thus the nonparallel branch has finitely many native divisor pairs for
every paid interval, regardless of image rank or coefficient size.
The necessary congruence gcd(a,2b) dividing 2*kappa*gcd(o_-,o_+) is also
retained. No fixed-polynomial uniformity in a moving word is asserted.

For the parallel branch let g=gcd(o_-,o_+) and u=o/g, a primitive integer
vector. Every nonzero class-integral affine form parallel to O is an integer
multiple of u. Its native-normalized height is at least

    E=max(|O(t_l)|,|O(t_h)|)/g.                      (DG2)

Hence E>=1 excludes joint strictness in that branch, including the case
where one of the two forms is identically zero. If E<1, O/g itself is a
strict class-integer quotient. It excludes a source where O is nonzero.
For the intended odd-phase difference, source primitivity supplies that
nonvanishing; it is an additional condition when O is an arbitrary form. This quotient uses its **full proved
integer divisor**, possibly with nonnative primes. It is a separate
integer-valued repair, not permission to erase those primes from a raw
two-prime norm. The changed-forcing class and divisor must be recomputed
after literal clearing.



## Exact affine-lattice feasibility

For rational paid endpoints, after the divisor congruences and image-lattice
intersection, a candidate
is f_0+Z*u+Z*v in two strict endpoint strips. Normalize the two strips to
the square (-1,1)^2 and Gauss-reduce the basis in its Euclidean metric.
Let nu=||u||^2 and h^2=||v_perp||^2. Reduction gives h^2>=3nu/4.

Round the perpendicular coordinate and then the parallel coordinate
(Babai's construction). Its squared distance from the center is at most
(nu+h^2)/4. If it is not in the open square, nu+h^2>=4, so h^2>=12/7.
Every point in the square then has its second basis coordinate within
sqrt(2/h^2)<=sqrt(7/6)<2 of the center's coordinate. There are at most
six integer second coordinates to inspect. For each, intersect the two
exact open intervals for the first coordinate. This is complete even when
that interval contains very large integers; no search radius is capped.

The normalization sends the rectangle center to zero and its two positive
half-widths to one; it is an invertible rational affine transformation.
Nearest-plane rounding costs at most half of each of the perpendicular and
parallel basis lengths, which are orthogonal. If the resulting point fails
the open square, its norm is at least one. With h^2>=3nu/4, nu+h^2>=4 gives
h^2>=12/7. Thus every feasible point lies on one of the finitely many stated
lines. Each line gives two exact linear strict inequalities; zero slopes
either impose no constraint or exclude the entire line. Intersect these
intervals and take the least admissible integer, if any. Rank one reduces
directly to one such interval, and rank zero to testing the single point.

In the fixed-odd-part problem, once a,b are chosen, the integer congruences
a|f and 2b|f+2*kappa*o are intersected with the full affine image coset.
Hermite normal form or exact linear Diophantine elimination yields either
the empty set or an affine lattice of rank at most two. The preceding box
decision therefore treats each divisor pair exactly. Formula (DG1) gives
only a finite reduction on each input, not a uniform small bound over moving
words. The parallel quotient in (DG2) uses the full gcd and remains a separate
source exclusion when its value at the source is known to be nonzero.


## Verification record

Author-recorded proof, tier 0. The executable checks are author checks of the
declared finite instances and algorithms. They confer no independent tier and
no uniform positive-cycle conclusion.
