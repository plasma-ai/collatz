---
name: research/models_computation/arithmetic_frieze/geometric_tests
title: "Literal diamonds, Plucker incidences and matrix closure"
desc: "Exact restricted gluing obstructions and the distinction between geometric holonomy and telescoping changes of basis."
tags: []
sources: []
created: 2026-10-27T09:20:01Z
updated: 2026-10-27T09:20:01Z
---

# Literal diamonds, Plucker incidences and matrix closure

***

A literal positive-unit step 3x+1=qy has the determinant-one block
B=((q,x),(3,y)). The
[[research/models_computation/outside_lookout/frieze_mutation|direct A3 and positive-gauge tests]]
already exhibit missing divisibilities 12/7 and 3/7 and a cyclic
nonnegative-gauge obstruction. These concern their explicit imports,
not arbitrary quivers or surfaces.

## Integral shared-arc gluing

Fix a unimodular frame A=e_1,D=e_2 for each diamond, put B=(d_2,3),
C=(x,d_1), and choose (d_1,d_2)=(q,y) or (y,q). Glue the next
diamond by identifying its x-side with the preceding y-diagonal.
The four orientation-preserving transition matrices are

    [[1,0],[(3-r)/y,1]],
    [[1,0],[(3-z)/y,1]],
    [[(1-rx)/y,x],[-r,y]],
    [[(1-xz)/y,x],[-z,y]],

where 3y+1=rz. Together with orientation reversal, their integrality
requires y to divide one of r-3, 3r-1, r+3, 3r+1. To reduce the
divisors use 3x=-1 and rz=1 modulo y; both 3 and r are invertible
modulo y. Every listed numerator is nonzero for dyadic r. Therefore
y<=3r+1 and z=(3y+1)/r<=9+4/r<=11. A cyclic chain of this kind
has only odd labels in {1,5,7,11}. Since 5 maps to 1 and 7 maps to
11 then 17, the only native cycle confined to this set is {1}.

This is conditional on **all cross determinants used by the gluing
being integral**. For a general surface that must be proved, for
example by identifying those determinants with allowed arc values.
Unspecified deck transformations, punctures and self-folded diagrams
are not covered. The obstruction does not establish a universal
integral surface embedding. With literal unit -1 the Ptolemy relation
is rearranged as 3x=qy+1, moving the coefficient to a diagonal; that
is a different hypothesis, not a generic positivity contradiction.

## Moving the core of a short Plucker relation

The [[theory/models_computation/L5625_two_short_diamond_integral_obstruction/_index|complete local incidence test]]
handles two short diamonds sharing one coordinate in ranks 3 and 4,
including reused columns and all cyclic core placements. All 4352
compatible prescribed systems for 7->11->17 and 11->17->13 have
exact integer interval contradictions. Their unknown minors have no
upper cap. These are stronger statements than a bounded lift scan,
but they are only statements about the named local model and inputs.

Two short diamonds sharing a coordinate have at least k-4 common
core columns in rank k; contraction reduces their local relation to
rank at most four. The same-core case gives the two-dimensional
divisor test. A higher rank by itself therefore does not remove the
tested short-relation obstruction. This does not prove its analogue
on every hypothetical cycle or on other exchange relations.

An integral positive 3-by-7 example for 29->11->17 is retained as a
matrix witness, and every one of its 35 maximal minors is checked.
The even-middle-label example with columns
(1,0,0),(0,1,0),(0,0,1),(1,-5,8),(1,-2,3) has all ten minors
positive and realizes 3*5+1=2*8, 3*8+1=5*5. Thus a proposed
obstruction depending only on q<3 and x>1 is false when native odd
valuation is removed. Whether the analogous obstruction holds for
all actual odd steps remains open here.

Ordinary-quiver leaf gadgets have a related missing congruence. A literal
exchange yq=mx+1 makes y a leaf on x. Changing its other neighbors
while retaining y requires a mutation of x. If that exchange is
x x'=y^d M_1+M_2, integrality requires

    M_1+q^d M_2=0 modulo x.

The original literal diamond does not supply this congruence. Bounded
small-rank seed and auxiliary searches do not establish a universal
obstruction, and no such classification is consumed here. The cyclic
LP construction changes the exchange class and supplies a direct global
embedding instead; its remaining obstruction is the native decoder.

## Rational shared-arc monodromy is not automatically integral

The all-first-labeling forced gluing has total lower shear

    -sum_i 1/(x_i x_(i+1)).

Indeed (m-q_i)/x_i=m/x_i-m/x_(i+1)-1/(x_i x_(i+1)), so its first
two terms telescope. The monodromy has trace 2 independently of the
cycle. For the coefficient-5 controls its shear is -43/11869 and
-29/6579. Local determinant-one blocks therefore do not supply an
integral global gluing. A dyadic-specific integrality theorem is an
additional missing input.

## Full-basis transitions telescope for a different reason

For any invertible bases B_i, the product of B_i^(-1)B_(i+1)
around a closed list is I. This is true independently of native orbit
arithmetic. A homomorphism or quasimorphism evaluated on this product
cannot add a closure condition. A sum of quasimorphism values of the
individual factors is a different observable and needs a defect estimate.

For the actual prefix 7->11->17->13 put

    B_0=[[2,7],[3,11]], B_1=[[2,11],[3,17]], B_2=[[4,17],[3,13]].

Exact multiplication gives

    B_0^(-1)B_1=[[1,2],[0,1]],
    B_1^(-1)B_2=[[35,146],[-6,-25]],
    B_0^(-1)B_2=[[23,96],[-6,-25]].

The last matrix has determinant 1 and trace -2.
Unequal exponents do not force hyperbolicity. The decoder is the full
matrix equality B_0(B_0^(-1)B_2)=B_2, recovering q=4,x=17,y=13.
Its fractional-linear action instead sends 7 to -257/67. Appending
B_2^(-1)B_0 gives identity even though the arithmetic prefix is open.
This screens that proposed closure invariant, not arbitrary arithmetic
embeddings or the separate shared-arc monodromy above.
