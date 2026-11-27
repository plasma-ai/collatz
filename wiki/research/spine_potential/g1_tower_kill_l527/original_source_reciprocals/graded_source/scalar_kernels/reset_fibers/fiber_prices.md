---
name: research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_kernels/reset_fibers/fiber_prices
desc: "Exact modular duals price every integral lift of a fixed original image, and the complete coefficient phase describes integral orthogonal sections."
tags: []
sources: []
created: 2026-10-29T17:35:00Z
updated: 2026-10-29T18:13:54Z
---

# research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_kernels/reset_fibers/fiber_prices

Let K be the entire integral contact kernel in the coefficient coordinates
of the [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_kernels/reset_fibers/literal_transport|triangular module]], E:K -> I its raw integral original-image
map, and Z=ker E its complete integral zero-image lattice. The raw image
is used throughout this page: no odd division is silently permitted.
For J in I and one integral lift u, all lifts of J are precisely u+Z.

## A modular lower bound for every lift

If a nonzero rational covector w has integral pairing with every element of Z,
then every lift S of J obeys

    ||S||_1 >= dist(<w,u>,Z_integer)/||w||_infinity.         (1)

Here Z_integer denotes the ordinary integers in the distance, not the
zero-image lattice. The pairings <w,S> and <w,u> differ by an integer,
so the distance to an integer is at most |<w,S>|, which in turn is at
most ||w||_infinity ||S||_1. This proves (1) for every integral lift,
without any shortest-vector assertion.

A full row basis B_Z of the zero-image lattice gives the positive
Gram matrix H=B_Z B_Z^t. Every row of H^(-1) B_Z pairs with B_Z as a
row of the identity, and hence gives a covector permitted in (1).
All entries, distances and bounds are rational. It is essential that
B_Z span the *whole* zero-image lattice: integrality on an independent
sublattice would not justify the assertion for every lift.

For C63,D=5,s=4,N=29 the full zero-image lattice has rank10.
Exact retained covectors and full integral lifts give:

| Original polynomial coefficients | Lower bound for minimum integral lift l1 | Upper bound |
|---|---:|---:|
| (16,17,-28,-26,20,17) | 125940 | 357915 |
| (-15,-11,-20,-16,-4,52) | 146025 | 577873 |

The first original polynomial has norm124, and the second is the
norm118 whole-image minimum proved in the
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_kernels/reset_fibers/boundary_classes|boundary-class calculation]]. The upper endpoints are norms
of explicit full45-coefficient lifts. The lower endpoints are ceilings
of the exact rational bounds in (1). No equality with the true minimum
is asserted inside either interval.

The retained rational covectors are checked directly against a freshly
reconstructed full zero-image basis. Their validity is independent of
which basis a later LLL reduction chooses. Both upper lifts are checked
against every one of the29 contact equations and all6 original-image
equations.

A weaker real-relaxation certificate is retained for comparison.
Let A_all S=b collect these35 equations. A rational vector y with
||A_all^t y||_infinity<=1 proves ||S||_1>=<b,y> for real, and therefore
integer, lifts. A retained y verifies all45 inequalities and its exact
bound has ceiling53 for the124-norm image. Floating optimization was
only a means of finding the candidate y; the retained check uses only
rational arithmetic. Neither real optimality nor an equality at53 is
claimed. Integral fiber phases give the much stronger stated bounds.

These lift bounds do not alter an already correctly computed original
image gain: auxiliary coefficient cost is not subtracted again from
that gain. They show that an image of small norm does not automatically
have a cheap integral contact representative. A construction relying
on such a representative must pay its full coefficient norm.

## The complete coefficient phase

For J in I choose an integral lift S and define

    Theta(J)=H^(-1) B_Z S^t modulo Z_integer^rank(Z).        (2)

For a rank-zero Z, the phase is the empty vector and I_perp=I.
Otherwise the Gram matrix is invertible. This is well defined:
replacing S by S+n B_Z changes (2) by the integer
column n^t. Its image is finite since a fixed integral Gram matrix gives
a common denominator. Set

    K_perp=K intersect Z^perp,    I_perp=E(K_perp).

Then

    ker Theta=I_perp.                                      (3)

One direction is immediate for an orthogonal lift. Conversely, if
Theta(J)=0, the coefficients of the orthogonal projection of S onto
the span of Z are integers in the basis B_Z. Subtracting that integral
zero-image vector leaves an integral lift in K_perp. This proves (3).
The phase depends on the specified ordinary coefficient metric, which
is precisely the metric used for the lift price.

The whole K_perp is computed by integral relations, not by rounding
a rational orthogonal projection: take a full basis of K, form its
pairings with every row of B_Z, and take the full integer kernel of
that pairing matrix. Mapping it through E gives I_perp, including all
odd index factors. Five exact finite tests give:

| Source and order | Bit length of [I:I_perp] | v2([I:I_perp]) | v2(I(C)) | v2(I_perp(C)) |
|---|---:|---:|---:|---:|
| C63, d4 to5, s4, N29 | 338 | 0 | 34 | 34 |
| Half clock, d4 to5, s4, N29 | 296 | 0 | 39 | 39 |
| C63, d6 to7, s6, N54 | 1237 | 0 | 71 | 71 |
| Unit reset, d6 to7, s6, N54 | 655 | 3 | 67 | 68 |
| C28, d6 to7, s6, N62 | 1332 | 5 | 77 | 77 |

The first numeric column is a bit length, not an exact logarithm.
For the ordinary C63 and C28 cases, the entire value ideal, including
its odd factor, is unchanged. For formal sources only the certified
binary orders at the unchanged compatible residue have the displayed
meaning; no ordinary integer value ideal is inferred for an infinite
formal tape.

In particular the C63,N29 phase quotient has odd338-bit order.
Both small polynomials in the lift-price table have nonzero phases,
as their nonzero modular dual distances certify. Exact annihilation
therefore cannot preserve either of those particular image witnesses.
It may preserve other new value classes, as the equal value ideals
show. This test does not refute approximate phase control, a different
image, or a quantitative H1-specific selection theorem. It rules out
discarding the whole phase index or assuming either displayed small
image has an exactly orthogonal integral lift.

## Control maps and the remaining link

The same complete degree-boundary calculation, with d4 to5,s4,N29,
is run on the rational horizontal sources

    G=1/(1-2z),                a=3, C=2;
    G=(1+z)/(1-2z^2),          a=3, C=-4;
    G=(1+z)/(1-8z^2),          a=5, C=4.

These represent respectively the positive3x+1 cycle, a signed3x-1
cycle, and the positive5x+1 cycle, using C=1+(a-2)x0/b for the
offset b. The general integral original image is

    sum_j (a-2)^(D-j) a^(s+j) S_j(2/a)(1-X)^j.

In all three cases the new image has rank5 in the6-dimensional
polynomial coefficient space, every polynomial vanishes at the actual
C, and the new boundary value character is zero. The complete old
kernel is retained. No generic kernel or phase argument here excludes
those cycles. The source-seven root control in the
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/_index|original-bank carry calculation]] also remains Delta(u)=9(u-7)/4096, zero at u=7;
formal nonzero determinants cannot replace their actual values.

To obtain an H1 supplier, one still needs joint control of the boundary
character, the coefficient-fiber phase and a completed coefficient norm
at the same cofinal contact orders, using the complete literal
run/reset structure of one positive integer. The exact boundary guard
and this exact phase map are tools on that target-equivalent form;
they do not make it strictly weaker. Fixed finite examples cannot
settle that missing cofinal input. The evidence supplies no new
integrality law beyond the original orbit and no claimed H1 realization
of either formal tape.

**Standing.** The general identities and exact finite bounds are
author-recorded. The [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_kernels/reset_fibers/evidence/_index|runnable evidence]] reconstructs the full
kernels, verifies all retained rational certificates and checks the
control maps. No independent review or solution of L527 is claimed.
