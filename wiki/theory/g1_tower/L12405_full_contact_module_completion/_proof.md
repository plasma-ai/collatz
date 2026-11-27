---
name: theory/g1_tower/L12405_full_contact_module_completion/_proof
desc: Predictable shifted degree and exact column-dual integrality prove complete contact construction.
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# theory/g1_tower/L12405_full_contact_module_completion/_proof

***

## Rational module and predictable degree

Write F_<N for the entire prefix through degree N-1. If QF-R is
zero modulo z^N, then QF_<N-R=z^N S for some S in Q[z]. Hence

    (Q,R)=Q(1,F_<N)-S(0,z^N).

Conversely both displayed generators satisfy the contact. Their
determinant is z^N, so they are independent over Q[z].

For a nonzero row use shifted degree max(deg Q,1+deg R), breaking
a tie in favor of the second position. If the two rows have the
same leading position, subtract a suitable monomial multiple of the
lower-degree row from the other, cancelling its leading term there.
The pair (shifted degree, leading position), in lexicographic order,
strictly decreases for the changed row. It is bounded below, so this
process terminates. Elementary row subtraction and multiplication by
a nonzero rational scalar preserve the Q[z]-module. Thus primitive
integer normalization after each subtraction is allowed over Q[z].
The two final leading positions differ.

For these rows U_0,U_1, a nonzero combination f_0 U_0+f_1 U_1 has
shifted degree max(deg f_i+deg_shift U_i). Terms of equal shifted
degree have distinct leading positions; the largest such position
cannot cancel. This is the predictable-degree assertion. Consequently
every row of grade n is a rational linear combination of exactly the
shifts stated on the card. They are independent because U_0,U_1 are
independent over Q[z]. The coefficient order is Q's degrees 0..n,
then R's degrees 0..n-1. If there are no shifts, the space is zero.

## Entire integral completion

Let G have r independent integer rows spanning the rational contact
space. Its columns generate a rank-r lattice in Z^r. Write its row
basis as Hc, so the column lattice is the integer span of the rows of
Hc, viewed as column vectors. For a rational row a of coordinates,

    aG is integral <=> a pairs integrally with every column of G
                   <=> a Hc^T is integral.

Therefore all allowable coordinates are precisely Z^r Hc^(-T).
The rows of B=Hc^(-T)G are integral and span every integer point of
the rational contact space. That intersection is exactly K(n,N).
This proves completeness, not just membership or rational rank.

Since G=Hc^T B, the original row sublattice has index |det Hc| in
the complete integer lattice. This is the exact omission made by
normalizing the two rational generators separately.

Choose Hc in upper-triangular row Hermite form, with positive diagonal.
The identity Hc^T B=G can be solved one row at a time: subtract the
already solved integer rows with their Hc coefficients, then divide
by the diagonal entry. Each division is exact by the integral
completion just proved. No rational inverse with a large common
denominator needs to be formed. The reconstruction identity and
comparison with an independent saturated contact kernel give finite
implementation checks.

## What the completion does not prove

This construction keeps the full original prefix and every contact
direction, including directions in the kernel of the evaluation image.
It supplies no bound on a completed basis, a chosen residue class,
or a primitive final image. The algebra works for signed and quinary
sources as well. It therefore supplies no unjustified cycle exclusion.
One positive ordinary integer is needed only when a later supplier
uses a fixed-integer size consumer.
