---
name: theory/models_computation/weak_proper_interpretations/L5318_homogeneous_finite_interpolation/_proof
desc: "Cardinal homogeneous polynomials fit finitely many projective states and have an explicit uniform lower bound."
tags: []
sources: []
created: 2026-10-26T19:20:00Z
updated: 2026-10-26T19:20:00Z
---

# theory/models_computation/weak_proper_interpretations/L5318_homogeneous_finite_interpolation/_proof

***

## Distinct projective states

Remove the common factors of 2 from each letter. The two maps then send
positive coprime coordinates to (x,x+y) or (x+y,y). From either output,
the larger coordinate identifies the last letter, and subtraction recovers
the preceding state. This process ends at (1,1), so distinct finite
words give distinct coprime pairs. Two positive coprime pairs on the same
projective ray are equal. Therefore distinct words give distinct
projective directions even with the factors of 2 restored, and all
det(v_j,v_i) in the construction are nonzero.

## Cardinal interpolation and positivity

Each B_i has degree d=M-1, and B_i(v_j) is one for j=i and zero
otherwise. At a nonzero z at most one of the M distinct linear factors
det(v_j,z) can vanish. If none vanishes every B_i is nonzero. If exactly
one vanishes, the B_i omitting that factor is nonzero. Hence R(z)>0
for every z!=0.

The homogeneous polynomials of degree d in two variables have dimension
d+1=M. The M cardinal polynomials form a basis because their evaluations
at the v_i are the identity matrix. In particular

    x^d=sum_i (v_i,1)^d B_i(z),
    y^d=sum_i (v_i,2)^d B_i(z).

By Cauchy--Schwarz, after adding these two squared identities,

    x^(2d)+y^(2d) <= C R(z),
    C=sum_i ((v_i,1)^(2d)+(v_i,2)^(2d)).

Convexity of u->u^d on nonnegative reals gives

    x^(2d)+y^(2d) >= 2^(1-d)(x^2+y^2)^d.

Thus R(z)>=2^(1-d)||z||^(2d)/C. For F the Gram difference
F^T F-(3/2)I is ((13/2,4),(4,5/2)), with positive leading entry and
determinant 1/4; the T difference interchanges the diagonal entries.
Consequently ||A_w s||^2>=(3/2)^|w| ||s||^2 and ||s||^2=2, proving

    R(A_w s)>=(2/C)(3/2)^(d|w|).

This proves uniform properness on every binary word, while R(v_i)=1
proves every comparison between the chosen states.

## Explicit finite fit and its failure

Take all endpoints of literal steps with sources 2,...,17, together with
the pairs (27,445),(41,167), and include 1. The 24 integers are

    1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,
    20,23,26,27,41,167,445.

Use their actual binary words to construct the degree-46 R above.
`evidence/main.py` reconstructs the cardinal polynomials over the rationals,
checks both coordinate interpolation identities, all chosen node values
and all selected comparisons, then verifies R(z(31))<R(z(47)). No
precomputed success flag or approximate ratio is read. The general lower
bound is the proof above; finite checking alone does not establish it.
