---
name: theory/g0_cycles/L2176_localized_moment_fibres/_proof
desc: >-
  Complete author-recorded proof, with exact hypotheses, controls and limitations.
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# theory/g0_cycles/L2176_localized_moment_fibres/_proof

***

## The face condition

Set A_i=(1,p_i), b=(1,p), R=Z[1/m]. Dividing a population by
m^h gives module membership. A supporting hyperplane for the
minimal face forces any positive weight to lie on that face.

Conversely module membership gives a particular solution w_0 in
R^s of A w=b. Relative interior gives a strictly positive real
solution w_* on all source points of the face. To see this even
with redundant source points, for each such point p_i choose a
small epsilon>0 so that (p-epsilon p_i)/(1-epsilon) stays in the
face, represent that point by its vertices, and average the
resulting representations over i. Every coordinate is positive.

The rational nullspace of the integer matrix A has a basis of
integer vectors, obtained by clearing denominators after rational
elimination. It spans the real nullspace as well. Express
w_*-w_0 in that basis, and approximate its real coefficients by
elements of R. The ring R is dense in the reals. Sufficiently
close approximation stays strictly positive and preserves A w=b
exactly. Clearing a common denominator m^h gives the required
nonnegative integer population. This proves existence for some
h, with no uniform bound on h.

Signed coefficients need no face or approximation: clear the
denominator of any full-module solution directly.

## A planar exact membership test

On a two-dimensional face, subtract one point p_0 and let L be
the lattice of differences p_i-p_0. Its index in Z^2 is

    delta=gcd_(i,j) |det(p_i-p_0,p_j-p_0)|.

Adjoining p-p_0 changes the index to

    delta'=gcd(delta, { |det(p_i-p_0,p-p_0)| }_i).

For completeness, integer column operations from the Euclidean
algorithm reduce the first row of a generator matrix to
(g,0,...,0). Reducing the second coordinates of its remaining
columns gives a lattice basis (g,t),(0,k). Both the determinant
gcd and the lattice index are |gk|, and the operations preserve
each. This proves the formula without an imported normal-form
theorem. The quotient (L+Z(p-p_0))/L is cyclic of order
delta/delta'. Localization admits p precisely when this order
has no prime factor outside the primes dividing m. For prime
m=3 or 5, strip powers of m from both indices and compare.

For a line face require collinearity and use the gcd of all
coordinate differences instead. Relative to a primitive integer
direction this is the one-dimensional index. A vertex admits
only itself. Ignoring the minimal face can falsely admit a
boundary point.

## All masses in one graph

For positive odd-integer source rows m y_i+c=p_i y_(i+1), with odd
m>=3, odd integer c and p_i=2^(e_i), e_i>=1, use the moment points
(y_i,p_i). On a bounded positive interval I keep ordinary odd
integers z with m z+c>0 whose actual moment
(z,2^v_2(m z+c)) passes the appropriate module test. Keep an edge
only when its actual successor is also retained.

[[theory/g0_cycles/L2175_population_integer_closure/_index|L2175's
path integrality]] puts every recurrent population mean in these
integer vertices. Conversely each vertex of a finite graph cycle
has a representing population at some mass m^h. Choose the
largest of the finitely many h and replicate the others to that
mass. The exact moment and successor equations give balanced
corrections by L2175. This lifts the whole cycle. Positivity of
the means is supplied by I; nonnegative coefficients additionally
constrain I to the value hull.

Repeated deletion of vertices without incoming or outgoing
support leaves exactly the cycles of a finite functional graph.
An infinite backward chain repeats a vertex, and determinism
prevents leaving its cycle. This graph theorem is a finite
characterization for each given source, not uniform exclusion.

## Controls

For the offset-59 source (217,355,281,451,353,559), the exponent-one
face has values 217,281,353, all 1 modulo 8. An integral mean at
mass 3^h on that face keeps this residue. The seventeen otherwise
admissible hull points 221,229,...,349 are excluded at every mass;
the source cycle survives. Negative forcing and multiplier-five
controls also survive. Literal positive forcing one has not
entered a recurrence-supplier theorem.
