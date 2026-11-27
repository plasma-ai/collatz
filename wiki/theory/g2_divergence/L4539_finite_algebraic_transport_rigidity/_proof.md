---
name: theory/g2_divergence/L4539_finite_algebraic_transport_rigidity/_proof
title: "Finite nonvertical algebraic covers force normalized merger \u2014 argument"
desc: "An exact normalized affine path on a word-complete tape cannot avoid identity inside a fixed finite nonvertical algebraic cover, even at unbounded height."
tags: []
sources: []
created: 2026-10-27T18:15:00Z
updated: 2026-10-27T18:15:00Z
---

# Finite nonvertical algebraic covers force normalized merger — argument

***

The statement is [[theory/g2_divergence/L4539_finite_algebraic_transport_rigidity/_index|L4539]].

**Proposition A — author-recorded.** In the normalized exact
transport rule (N), use a finite union Gamma of algebraic curves defined
over Q. Assume that none of the retained irreducible components is
vertical (a polynomial depending only on A). Every rational-state
path in Gamma with positive 2-adic-unit A and 2-adic-integral B,
on a word-complete input tape, reaches (1,0). A literal synchronous
transport then merges. No bound on the coefficient heights, degrees
along the path, or real sizes is imposed beyond this one fixed finite
curve bank. Curves of arbitrary finite degree and multiple algebraic
branches at a slope are allowed.

The nonvertical condition is essential to the argument below. No
claim about arbitrary vertical covers or arbitrary infinite families
is made.

### Zero cycles of algebraic curves

It is useful to prove this simultaneously for an odd multiplier Q>1
and c=1 or -1. The normalized branch transformation is

    A'=Q^(delta-e) A,
    B'=(Q^delta B+c delta-c e A')/2.

For each input e and output delta this is an invertible rational
affine map of the plane. Call a curve transition generic if this map
sends the whole source irreducible curve to the target curve.

A cycle of k generic zero-input transitions, with q output ones,
has the affine form

    A'=Q^q A,          B'=Q^q B/2^k+C.

If q>0, translate B by the rational fixed intercept beta so that
Z=B-beta transforms to Q^q Z/2^k. If an irreducible polynomial
P(A,Z) defines an invariant curve, then P after this substitution
is a scalar multiple of P. The weight of its monomial A^i Z^j is

    Q^(q(i+j)) 2^(-kj).

Two such weights are equal only if their j's agree, by the
2-adic valuation, and then their i's agree. Hence P has only one
monomial. Irreducibility makes the curve A=0 or Z=0. The first is
vertical and contains no permitted positive slope. The second is
horizontal.

If q=0, C=0 and the transformation is (A,B)->(A,2^-k B).
The same weight argument says P=B^j R(A). An irreducible
nonvertical invariant curve must again be horizontal, namely B=0.
This argument uses polynomial identities, not rational parametrizations
or a claimed classification of arbitrary real functions.

Let N be the number of irreducible curves. A generic path on 0^N
must end on a horizontal component: otherwise a repeated component
would give a nonhorizontal zero cycle. A zero-input transformation
and its inverse both preserve horizontality, so entering a horizontal
component from a nonhorizontal one is not an escape from this count.
An input-one transformation sends a horizontal line to a line of
slope -c/2 in (A',B'), which is nonhorizontal. A further 0^N
cannot remain generic. Consequently

    U=0^N 1 0^N

is unreadable in the generic curve graph.

### Exceptional points and a killing word

Two distinct irreducible plane curves with no common factor have
only finitely many intersection points. In this application this
also follows by eliminating B: coprime defining polynomials give
a nonzero polynomial in A, and the nonvertical fibers are finite.
Thus the rational source points of all nongeneric curve transitions
form a finite set E.

Every path reading U inside Gamma has a nongeneric transition. Its
state at the end of U therefore lies in a finite set F: start at
one of the points of E and apply one of the finitely many suffix
branch maps. This statement allows intersections, singular points
and switches between components.

There is no nonidentity subset P of Gamma closed under both actual
normalized input transitions. If P were infinite, some component
would contain infinitely many P points. For each input, splitting
these points by the two outputs and the finitely many target curves
would give a generic edge to a component again containing infinitely
many P points. The resulting finite graph would be complete for the
two inputs and could read U, a contradiction. Hence P is finite.

For completeness, finite closed normalized sets consist only of the
identity. At maximal A, an odd B would let input zero raise A to
QA. Thus B is even there; repeated zeros divide B by two until it
is odd unless B=0. At B=0, input one produces the same A and
B'=c(1-A)/2, so the same argument forces A=1. At minimal A an
odd B would let input one lower A to A/Q. Repeating the preceding
argument forces the minimum slope to be one also, and then B=0.
In fact this argument needs only finitely many possible slopes for
a fully closed set, not finitely many intercepts.

It follows that each nonidentity point has a finite input word that
leaves Gamma or reaches the identity. Apply such words successively
to the finitely many survivors in F; each word removes at least its
chosen survivor. Their concatenation W eliminates F without adding
new starting states. Thus UW forces exit or identity from every
start in Gamma. Word completeness supplies an occurrence of UW.
An infinite path staying in Gamma must reach the absorbing identity.

### Boundary and first tests

The vertical cover A=1 has no uniform finite killing word. For any
word of length L, start at (A,B)=(1,2^L). Through its first L
transitions B_t=2^(L-t) Q^(number of input ones so far), so delta=e,
A remains one, and B is nonzero. These are literal positive integer
pairs y=x+2^L after choosing an input cylinder. This does not provide
an infinite word-complete nonmerge in a vertical cover; it refutes
only the uniform-word step used above if vertical components are
silently included.

algebraic_cover.py constructs six irreducible curves including
B^2=A and several of its affine images, as well as rational-graph
components. It computes the entire generic transition graph and
checks U=0000001000000. Exact CRT lifts test 129 ordinary positive
input/output pairs for 3x+1 and 131 for each control, respectively
1677,1703,1703 literal steps. It also checks 247 zero-cycle monomial
weight patterns per map and the vertical finite-word witness.

**Controls.** The proof and the generic graph test apply to 3x-1
and 5x+1 as well. They classify this type of exact commuting
coefficient description; they are not an argument against cycles or
divergence of those maps. A merger still needs an original paid
source before it helps the target.

**Post-mortem.** Replacing rational formulas by finitely many
algebraic branches does not repair the nonmerging W route. Infinite
families, vertical components, and pointwise nonexact transports
remain outside the theorem. In particular the vertical finite-word
example explains why this is not a proof that every coefficient
description is exhausted.
