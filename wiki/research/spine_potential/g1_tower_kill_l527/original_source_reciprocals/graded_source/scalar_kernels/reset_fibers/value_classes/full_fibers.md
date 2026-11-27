---
name: research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_kernels/reset_fibers/value_classes/full_fibers
desc: "Complete actual-value fibers, exact unrestricted dyadic gain and the finite lifetime of a binary degree-boundary guard."
tags: []
sources: []
created: 2026-10-29T21:15:00Z
updated: 2026-10-29T21:15:00Z
---

# research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_kernels/reset_fibers/value_classes/full_fibers

***

The target is L527, with depths tending to infinity at all sufficiently late
present-dominated times of one positive integer orbit. The results here are
author-derived lattice facts. They do not supply the cofinal H1 price, refute
the target or establish a strictly weaker keystone.

## Full coefficient space and the actual-root kernel

Fix one original source C=x0+1 and the literal horizontal series
G(z)=sum_k 2^E_k z^k. The full triangular contact lattice K_(d,s,N) consists
of all integral coefficient vectors S satisfying

    deg S_j <= s+j,
    sum_(j=0)^d S_j(z)G(z)^j = 0 mod z^N.

Its integral original image is

    E(S)(X)=sum_j 3^(s+j)S_j(2/3)(1-X)^j.

All contact rows and old-head coefficients are retained. Let f(S)=E(S)(C).
The zero-value lattice L=ker(f|K) contains the zero-image lattice ker E.
Correcting by L permits the original polynomial to change by a multiple of
X-C. Thus a lower bound for the lifts of a prescribed polynomial is not a
lower bound for every lift of its actual value. This distinction complements
the prescribed-image phase in [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_kernels/reset_fibers/fiber_prices|the prescribed-image phase calculation]].

Suppose f(K)=delta Z with delta>0, and take u in K with f(u)=delta. The
entire fiber of q delta is q u+L. Indeed f/delta is a surjective homomorphism
K to Z, and its kernel is L. Put V=span_R K. Then L spans V intersect ker f.
In the Euclidean coefficient metric write u=p+w, with p perpendicular to
span_R L and w in that span. Exactly

    min_(S in K, f(S)=q delta) ||S||_2^2
      = q^2 ||p||_2^2 + dist(qw,L)^2.

The intrinsic evaluation covector is delta p/||p||_2^2. A full row basis B
of L gives the phase (BB^t)^(-1)Bu^t modulo Z^rank(L). Rational projection,
individual jet orders and a finite list of modular duals do not upper-bound
its complete integral correction price.

## Exact unrestricted dyadic optimum

More generally let K be a lattice, V=span_R K, f:V to R be linear with
f(K)=delta Z and positive integer delta, and let ||.|| be any norm on V. Set

    R=min {||v|| : v in V, f(v)=delta}.

Finite dimensionality makes the minimum attained and positive. Then

    sup_(S in K, f(S)!=0) (v2(f(S))-log2||S||)
      = v2(delta)-log2 R.

For the upper bound write f(S)=q delta. Homogeneity gives ||S||>=|q|R,
and v2(q)<=log2|q|. For the lower bound choose a real minimizer v and an
integral lift u. The vector u-v lies in span_R L. A full lattice basis of L
allows rounding 2^h(u-v) to l_h in L with norm error at most B_L, where B_L
does not depend on h. Thus S_h=2^h u-l_h lies in K and satisfies

    f(S_h)=2^h delta,
    ||S_h-2^h v||<=B_L,
    R<=2^(-h)||S_h||<=R+2^(-h)B_L.

Its gain tends to the displayed supremum. No finite h need attain it, and
the torus phase need never be zero. In the Euclidean metric, backward
nearest-plane rounding in any full basis b_i gives the exact sufficient
squared-error bound (1/4)sum_i ||b_i*||_2^2. The rounding error is
perpendicular to p, so both terms of the fiber formula remain paid.

This result removes an unrestricted asymptotic phase penalty. It gives no
fixed coefficient allowance A: the sufficient inequality 2^h R+B_L<=A
can conflict with the accuracy requirement 2^(-h)B_L/R<=epsilon. A crude
B_L may also greatly exceed the selected correction. Failure of this
sufficient inequality is not a lower-bound theorem.

The same proof applies to the original-image seminorm after quotienting its
kernel, since f vanishes there. If E(K) has full rank in polynomials of
degree at most d and C>1, the least real l1 norm at value delta is
delta/C^d. Therefore

    sup raw original gain = d log2 C-log2 odd(delta).

If delta is a power of two, the full content of each image with value
2^h delta is also a power of two. Primitive division preserves its raw
gain exactly. The supremum of the primitive gain normalized by degree cap
d is log2 C; the constructed images have actual degree d for large h.
This matches the ordinary-integer consumer, not a contradiction to it.
Full-rank images already contain integer multiples of every primitive
polynomial direction. The coefficient allowance and guaranteed precision
are the additional constraints that retain the source information.

The affine comparison [[theory/g1_tower/L10742_primitive_contact_directions/_index|L10742]] already shows that unrestricted primitive division of a full-rank image admits every primitive affine direction. The argument here keeps the entire coefficient lattice, the higher-degree actual-root kernel and its real price.

## A finite boundary window

Let nested old and new contact lattices have nonzero value ideals with
binary orders nu_old>=nu_new. Put r=nu_old-nu_new. The binary boundary
character of S in the new lattice is f(S) modulo 2^nu_old. For an exact
dyadic section f(S_h)=2^h delta_new it is nonzero exactly when 0<=h<r.
If the raw quotient has an odd factor, its whole character can have a
different lifetime; this statement concerns the binary character alone.

Losing the character does not make f(S_h) zero. It loses the particular
new-class guard of the degree-boundary construction. Consequently the
unrestricted limit cannot be used as a bound for a class required to stay
new. Conversely a small r alone does not force an expensive phase.

There is a finite reduction for the best raw gain among surviving classes.
Let S* be any surviving witness, f(S*)=delta_new q*, and put
M*=||S*||/2^v2(q*). Any surviving competitor with at least its gain has

    q=2^j a, 0<=j<r, a odd, 1<=|a|<=M*/R.

Indeed the real lower bound |q|R and the required ||S||/2^j<=M* imply
this restriction. Negative values are symmetric. Each remaining value
still requires minimizing over its complete affine lattice fiber; this
finite reduction does not solve that closest-vector problem.

## Controls and the remaining implication

The fixed-source theorem uses an ordinary integer-valued functional and
its real minimum. Replacing C by compatible finite residues changes that
functional. A congruence modulo 2^B preserves evaluations only to that
precision; arbitrarily large valuations at the changing centers need not
hold at their common formal two-adic limit. Such centers do not provide
one positive integer H1 realization.

The ternary, signed ternary and quinary cycle controls retain f(K)=0 at
the tested full contact orders, so delta>0 is unavailable there. The exact
source-seven determinant remains 9(M-7)/4096. Nothing in the abstract
lattice theorem excludes those control orbits. The earlier positive
ternary contact allowance uses the multiplier separately.

The missing estimate must use eventual H1 on one integer source to control
a changing full contact lattice, its real minimum, a selected nonzero value
and the complete integral correction at the same cofinal cuts. Jointly
selecting a value and its lift is necessary to avoid an artificial
prescribed-image obstruction. Bounded phase selection within the surviving
binary window is a concrete tool, but no cofinal H1 bound on its parameters
or cost is known here. The full actual-H1 supplier stays target-equivalent
by the integer consumer and converse vacuity; no independent weaker-K
ruling is asserted.


**Verification record.** Complete author argument, without independent review. The [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_kernels/reset_fibers/value_classes/finite_tests|finite controls]] distinguish full values from fixed polynomial lifts. The [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_kernels/reset_fibers/value_classes/evidence/_index|exact evidence]] reconstructs every tested kernel and checks retained coefficients and rational certificates. No finite computation supplies the open H1 estimate.
