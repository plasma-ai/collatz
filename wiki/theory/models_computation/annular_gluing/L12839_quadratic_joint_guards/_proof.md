---
name: theory/models_computation/annular_gluing/L12839_quadratic_joint_guards/_proof
title: "Quadratic modular lifts and joint integer-root guards: argument"
desc: "Exact author-recorded argument, controls and limitations."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Quadratic modular lifts and joint integer-root guards: argument

***

## Exact normalization and lifting

[[theory/models_computation/annular_gluing/L12838_nonlinear_source_comparisons/_index|L12838 supplies divisibility and the full triangle cost]]
for every row. Dividing D_i by its odd coefficient content preserves
integrality and Q^N divisibility, since Q is a power of two. Dividing
the cost by the same positive integer preserves its inequality. This
normalization need not preserve integrality of the formal Psi; only
the evaluated dividend is being normalized. Even content is not free.

Choose a basis of r<=3 normalized evaluated vectors over F_ell and
write any root-free member in that basis. Centering its coefficients
gives integers a_i with |a_i|<=(ell-1)/2. Their integral combination
has no integer root, remains divisible by Q^N on an actual source,
and satisfies

\[
0<|d_*(Y)|<(Y+1)^2\sum_i|a_i|t_i.
\]

This proves the price bound. It does not bound the cost of obtaining the
basis itself. Full rational rank and one short row are insufficient.

## Root-free members of quadratic subspaces

The forward implication is immediate. Dimensions zero, one and three
give the reverse implication directly. A two-dimensional space containing
a nonzero constant also does. Otherwise projection to the quadratic and
linear coefficients is an isomorphism, so the space has the form

\[
\{aY^2+bY+\alpha a+\beta b:a,b\in\mathbb F_\ell\}.
\]

Put delta=alpha+beta^2. If delta=0, every polynomial vanishes at
-beta. If delta!=0, the monic polynomials have discriminants
(b-2beta)^2-4delta, at least one of which is a nonsquare. Otherwise
t^2=x^2-4delta would have at least 2ell-2 solutions (at most two
values are zero), whereas (x-t)(x+t)=4delta gives exactly ell-1.
An odd characteristic allows both divisions by 2. This contradiction
produces an irreducible quadratic. Exactly the ell planes with normal
(1,a,a^2) fail the criterion.

As a construction example, on actual Y=63608 at 9/8, N=8, two
normalized rows combine to 18306Y^2+2696Y-64 with charged cost 22362.
Modulo 5 it is Y^2+Y+1, with nonsquare discriminant 2. Their plane
contains no constant. The resulting price squared is 8388608/11181.

## Joint guards and the sharp size bound

Start with any nonzero degree-at-most-k polynomial. It has at most k
candidate roots in the admissible class. For each choose one member of
the collection not vanishing there. These at most k further rows, together
with the initial row, have no common admissible root. One must be nonzero
at the actual source, so its price inequality applies. Without knowing
which row it is, retain the minimum price. This proves the tuple bound
without a prime or a combination cost. It also proves that prices cannot
be added. Different prefix lengths are allowed only on the same original.

For sharpness at k=2 use actual Y=56, word 0110, P=9,Q=8,N=4,d=2.
The actual states are 56,63,71,80,90. Set a=4152,b=8248,c=12344,
all congruent to 56 modulo 8^4 and hence compatible with this whole
prefix. For r in {a,b,c} put

\[
L_r(X,Z)=(72r-(81r+8)X)Z-72rX.
\]

Since F_N=X+O(X^2), each L_r(X,F_N) has order at least two.
The products L_aL_b,L_aL_c,L_bL_c are comparisons to order four,
with cleared dividends 576^2(Y-a)(Y-b), 576^2(Y-a)(Y-c), and
576^2(Y-b)(Y-c). Every pair shares an admissible compatible root;
the triple has none. The actual original remains 56 throughout. Its
fully charged tuple price squared is 1/3724016413761, so this example
establishes the need for a third row, not an efficient clock.

## Remaining supplier

The positive 3/2 source 1 forces every normalized row with t_i<2^N/4
to vanish at 1. Therefore neither its affordable modular span nor its
affordable tuple can exclude that source. The finite tests on the three
target ratios do not prove uniform cheap common-root avoidance. Constant
words retain roots 0 or -1, harmless for positive integer guards but
present modulo every prime. Native restrictions and the all-prefix bank
remain separate open obligations.
