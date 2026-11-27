---
name: research/models_computation/ct_finite_orbits/four_thirds
title: Three class transpositions and the 4/3 termination problem
desc: |
  An explicit triple has only finite integer orbits exactly when the
  Dubickas--Mossinghoff 4/3 map terminates on every positive integer.
  The equivalence includes the negative half-line and the exceptional points.
tags: []
sources: []
created: 2026-11-04T00:00:00Z
updated: 2026-11-25T07:59:17Z
---

# Three class transpositions and the 4/3 termination problem

***

This author-recorded proof gives a concrete three-generator instance of
[[problems/class_transposition_groups/kourovka_18_47_three_class_transpositions/_index|Kourovka
18.47(a)]]. It does not assert independent verification or an undecidability
reduction. The published termination question is recorded on the
[[../library/dubickas_mossinghoff_2009_lower_bounds_z_numbers/_index|source card]].

## The two canonical edge families

Let G be the undirected graph on all integers with edges

    H: 3t <-> 4t,
    F: 2+3t <-> 3+4t,              t in Z.

Both families are canonical. Their rational affine formulas are

    H(x)=4x/3,    F(x)=(4x+1)/3.

Thus their slopes coincide, alpha=beta=4/3, and the second offset is 1/3.
The helper H alone has only finite components.

The union of the forward maps H and F is the injective partial map

    T(x) = 4x/3       if x=0 (mod 3),
           (4x+1)/3   if x=2 (mod 3),
           undefined  if x=1 (mod 3).

The source classes are disjoint, and so are the image classes 0 mod4 and
3 mod4. The inverse, where defined, is

    T^-1(y) = 3y/4       if y=0 (mod4),
              (3y-1)/4   if y=3 (mod4).

The graph G is exactly the undirected graph of T, including its two loops.
There is no hidden choice of forward branch at a vertex.

## Positive inputs and connected components

For every positive x where T is defined, T(x)>x. If a positive y has a
predecessor, it is positive and strictly smaller than y. Therefore every
backward trajectory of a positive integer terminates. In particular an
infinite component in the positive half-line must have an infinite forward
trajectory; the converse is immediate.

Equivalently, if every positive forward trajectory stops, then each positive
component is a finite path. Starting at any vertex, there are finitely many
predecessors by strict descent and finitely many successors by the assumed
termination. Injectivity ensures these account for its entire component.

Thus

    all positive components of G are finite
        iff every positive T trajectory reaches 1 mod3.       (A)

This is the exact 4/3 termination problem in Dubickas and Mossinghoff,
*Lower bounds for Z-numbers*, Section 1, printed page 1837.

## The negative half-line is the same problem

The involution R(x)=-1-x interchanges the two edge families. Indeed,

    R(3t)   = 2+3(-t-1),
    R(4t)   = 3+4(-t-1),

while applying R to the endpoints of an F edge gives an H edge with
parameter -t-1. Thus R is a graph automorphism.

It exchanges positive integers x>=1 with integers x<=-2. The vertices 0
and -1 are isolated apart from loops: H fixes 0 and F fixes -1, and no
other edge is incident to either. Therefore (A) is equivalent to

    every connected component of G on Z is finite.             (B)

No additional negative-input premise is needed.

The alternative pair

    H0: 3t <-> 4t,
    F0: 1+3t <-> 1+4t

is isomorphic to G by x->x-1, which exchanges its two edge families.
Explicitly, F0 becomes H, while H0 becomes F after reindexing t->t-1.
On its positive inputs x>=2 this alternative gives the partial iteration
floor(4x/3), with STOP at x=2 mod3. Its isolated vertices are 0 and 1.

## Three individual canonical class transpositions

Use the two copies E(x)=2x and O(x)=2x+1, and define

    J = tau_{0(2),1(2)},
    A = tau_{0(6),1(8)},
    B = tau_{4(6),7(8)}.

These are exactly three distinct individual canonical class transpositions.
The two exchanged progressions of each are disjoint by parity, and all
displayed residues are canonical.

For every t in Z, their edges have the following meanings:

    J: E(x) <-> O(x),
    A: E(3t) <-> O(4t),
    B: E(2+3t) <-> O(3+4t).

Contract every J pair to its payload x. The A and B edges become exactly H
and F. Consequently, the inverse image of a G component C is one orbit of
<J,A,B>, containing exactly 2|C| points if C is finite. No extra orbit can
occur, since every integer has a unique form E(x) or O(x).

We have therefore proved the all-integer equivalence

    < tau_{0(2),1(2)}, tau_{0(6),1(8)}, tau_{4(6),7(8)} >
       has only finite orbits on Z

    iff the Dubickas-Mossinghoff 4/3 map terminates on
        every positive integer.

Using H0,F0 instead gives the equally canonical representative triple

    tau_{0(2),1(2)}, tau_{0(6),1(8)}, tau_{2(6),3(8)}.

This establishes an exact instance equivalence, the claim card
[[theory/models_computation/L13482_four_thirds_triple_equivalence/_index|L13482]].
A single fixed instance cannot establish algorithmic undecidability for the
class of all triples.

## Evidence and remaining question

The [finite checker](evidence/four_thirds.py) checks 20,001 signed inputs,
the reflection and shifted formulas, and the canonical parity lift. It also
compares 201 complete sample components with their group orbits. These are
consistency checks of the equivalence, not a proof of universal termination.
The shared [evidence entry point](evidence/main.py) runs these checks.

The published 4/3 question is still presented as unresolved in
[Andrieu--Eliahou--Vivion, arXiv:2510.11723v2, Question 3.12](https://arxiv.org/abs/2510.11723v2),
posted 7 April 2026. This status statement is limited to that source version;
it is not an exhaustive search for later resolutions. No publication novelty
is claimed for the reformulation.

For the broader problem, the
[[research/models_computation/ct_finite_orbits/few_generators|few-generator
sketch]] isolates the missing computational construction. The
[[research/models_computation/ct_finite_orbits/nine_generators|nine-generator
reduction]] does not resolve this explicit triple.
