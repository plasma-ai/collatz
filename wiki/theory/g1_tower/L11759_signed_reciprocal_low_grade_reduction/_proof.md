---
name: theory/g1_tower/L11759_signed_reciprocal_low_grade_reduction/_proof
desc: "Fixed-scalar reciprocal contact separation is equivalent, with explicit distortion, to separation in the four-dimensional low-grade lattice."
tags: []
sources: []
created: 2026-10-29T13:35:00Z
updated: 2026-10-29T13:35:00Z
---

# theory/g1_tower/L11759_signed_reciprocal_low_grade_reduction/_proof

***

## Integer extraction, including the middle boundary

Write g=g_0+Xg_1 and v_i=(F_i,J_i). Set E_(-1),0=E_(-1),1=0 and
recursively define, for 0<=i<m,

    E_i,0=v_i-E_(i-1),1,
    E_i,1=epsilon v_(b-1-i)-E_(i-1),0.

If v=p g modulo d, then tau(v)=epsilon v implies
p_(b-2-i)=epsilon p_i, by injectivity of multiplication by g.
Induction gives E_i,0=g_0 p_i and E_i,1=g_1 p_i modulo d.
Thus E_i is in the FULL L_2. The middle column

    z=v_m-E_(m-1),1-epsilon E_(m-1),0

lies in dZ^2. Reconstruct V_i from E_i and Z from z. Direct coefficient
comparison gives the expansion in the statement. Conversely, arbitrary
pieces reconstruct a signed vector, and the recursion recovers them.
The ambient integer coefficient change and its inverse have integer
entries; it is unimodular. There is no division by 2 or excluded prime.
As det L_2=d^3 and det(dZ^2)=d^2, the determinant is d^(3m+2).

## All coefficients in the metric

Give coordinates the weight||(F,tJ)||. E_i is an alternating sum of at
most i+1 disjoint reflected coefficient pairs, so
||E_i||_t<=sqrt(i+1)||v||_t<=sqrt(m)||v||_t.
The middle column has norm at most
(1+sqrt(2m))||v||_t<=sqrt(2b)||v||_t.
For the half-cross normalization,

    ||v(U)||_t<=(t sigma_t/2)||U||,
    ||U(v)||<=(2 sigma_t/|delta|)||v||_t.

Combining gives the stated F_b bound on every extracted pair component
in the complete Q,R metric.

## Separation in both directions

If U,W are in the reciprocal graph, U+W is positive-signed and U-W
negative-signed. Their evaluated determinant is -2 det(U,W)(w), so
is nonzero. Extract all pieces from their two signed expansions. If
all pieces evaluated on a single line, so would both sums. Therefore
two of these low-grade pieces separate. Each has norm at most
2F_b max(||U||,||W||), proving the lower bound for M_rec.

Conversely, from a separating V,W in K_(c+2) form

    A=(1+X^(b-2))V,    B=(1-X^(b-2))W.

They belong to the positive and negative signed lattices respectively.
Their evaluated factors are nonzero for 0<w<1. Then A+B,A-B is a
separating reciprocal pair, each of norm at most4 max(||V||,||W||).
This proves the upper bound. The signed spaces need not be a direct sum
modulo an even d; only these sum-and-difference operations are used.

A nonzero signed contact has a nonzero extracted piece. Hence its norm
is at least lambda_1(K_(c+2))/F_b. This yields a rigorous finite lower
bound whenever the four-dimensional minimum is certified. It is not
an asymptotic lower bound for the trace family.

## Variable projective scalar and full content

If v(W)=s tau(v(U)) and p=qs modulo d, then pU+qW and pU-qW are
positive- and negative-signed respectively. Their evaluated determinant
is -2pq det(U,W)(w), nonzero by hypothesis. The same extraction gives
the inequality with the rational-lift height max(|p|,|q|).
Sublinear lift height still reduces this repair to the low-grade problem.
Large-height scalars and the other strata of L11758 remain unexcluded.

Let g be the complete content of pU+qW, viewing U,W as full coefficient
vectors with common padding. Wedging with U shows g divides q times
each coefficient minor; wedging with W shows it divides p times each.
Since gcd(p,q)=1, g divides their common gcd. Independent evaluations
imply some such minor is nonzero, and every minor has absolute value
at most||U||||W|| by the exterior-product bound. The same argument
applies to pU-qW. This pays content of the combinations, not a new
lower bound on the primitive output W.
