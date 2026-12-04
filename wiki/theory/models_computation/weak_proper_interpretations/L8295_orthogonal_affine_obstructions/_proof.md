---
name: theory/models_computation/weak_proper_interpretations/L8295_orthogonal_affine_obstructions/_proof
desc: "Orthogonal fixed drift, exact complement-word comparisons, and full native covariance certificates."
tags: []
sources: []
created: 2026-10-27T22:41:00Z
updated: 2026-10-27T22:41:00Z
---

# theory/models_computation/weak_proper_interpretations/L8295_orthogonal_affine_obstructions/_proof

Write C for the shortcut map and L(n)=floor(log_2 n). Let
v be the orthogonal projection of c_1 onto Fix(R_1). The remaining
component of c_1 has the form (I-R_1)a with a perpendicular to v,
because an orthogonal matrix has no nontrivial Jordan blocks.
Consequently

    G_1^k z=k v+a+R_1^k(z-a),
    ||G_1^k z||^2=k^2||v||^2+2k<v,z>+O_z(1).

If v=0, the actual odd orbit of the seed is bounded. The native
segments from 2^(k+1)-1 to 2*3^k-1 contradict W>=L, as proved in
[[theory/models_computation/weak_proper_interpretations/L8283_translation_drift_obstruction/_index|the bounded-odd-orbit obstruction]].
Thus a weak format requires v!=0.

## 1. Two tail conditions

The actual odd edge from (m+1)2^k-1 to
(3m+3)2^(k-1)-1 compares G_1^k z(m) with
G_1^(k-1)z(3m+2). Its linear coefficient gives

    <v,z(3m+2)-z(m)> <= ||v||^2.                              (1)

For a fixed h>=0, apply (1) to m_N=2^N-(h+1).
The binary numerals of m_N and 3m_N+2 consist of a fixed leading
prefix, a long run of ones, and the complements of h and 3h.
If P_bar(h) is the product obtained by reading the complement of
the ordinary binary word of h, their leading vectors are
P_bar(h)v and P_bar(3h)v. Padding the word of h with leading
zeros adds initial R_1 factors and does not affect v. Division by N
therefore gives

    <v,P_bar(3h)v> <= <v,P_bar(h)v>.                           (2)

All bounded oscillatory terms disappear in this coefficient limit.
The leading prefix at the second endpoint may be 10; it contributes
only bounded terms before the long odd run.

If R_0 v=v, apply the even native comparison after a long odd tail.
Both leading vectors equal v, and its linear coefficient yields
<v,c_0>>=0. Then the scalar

    u(n)=<v,z(n)>/||v||^2

satisfies u(2m)>=u(m), u(2m+1)=u(m)+1, and
u(3m+2)<=u(m)+1. These are inconsistent: the finite cycle in
L8283, Section 3,

    47 ->31 ->62 ->41 ->20 ->13 ->26 ->53 ->107 ->71 ->47,

has total positive weight one. The arrows mean lower bounds on u,
with weights zero except 41->20 of weight -1 and 26->53,
53->107 of weight +1. Thus it remains to force R_0v=v.

## 2. Commuting and two-dimensional pairs

For commuting matrices, P_bar(h)v=R_0^popcount(h)v. Put
b_j=<v,R_0^j v>. Equation (2) gives
b_popcount(3h)<=b_popcount(h). The exact h=5,23,11 have count
pairs (2,4),(4,3),(3,2), so b_2=b_3=b_4. Concatenating each
with 2^j-1 across a sufficiently large zero gap adds (j,j) to
these pairs; hence b_j is constant for all j>=2. These are the
same carry-free count identities used in L8283. The coefficient
sequence of the invertible matrix R_0 has a linear recurrence
with nonzero last coefficient. Apply that recurrence to first
differences and run it backwards: b_0=b_1 as well. Orthogonality
now gives ||R_0v-v||^2=0.

In dimension two, if R_1 has no fixed direction its odd affine
orbits are bounded. If R_1=I, the translation theorem L8283
applies because R_0 is invertible. Otherwise R_1 is a reflection,
and orthonormal coordinates give R_1=diag(1,-1), with v horizontal.

If R_0 is also a reflection, h=1 in (2) reads
||v||^2<=<v,R_0v>, so R_0v=v. If R_0 is a rotation through
theta, reading a complemented zero rotates the angle and reading
a complemented one reflects it. Explicitly,

    P_bar(h)v=R_0^kappa(h)v,
    kappa(h)=sum_(i: bit_i(h)=1) (-1)^(i-popcount(h mod 2^i)).

The integers 35 and 105 have kappa values 1 and 0. Equation (2)
again forces ||v||^2<=<v,R_0v>, hence R_0v=v. The identity matrix
is included as a rotation. Dimension one is already commuting.
This proves both general classes.

## 3. Full covariance certificates for the three fixed pairs

For dimension d put theta=(s,c_0,c_1) in R^(3d) and write
z(n)=F(n)theta. The coefficient matrix F(n) is obtained from the
actual leading digit and the given affine digit recursion. Each
retained witness consists of positive rational weights lambda_n
on distinct actual starts n>=3, with

    sum lambda_n [L(Cn)-L(n)]=0,
    sum lambda_n [F(Cn)^T F(Cn)-F(n)^T F(n)]=T.                (3)

The complete rational data and every entry of (3) are replayed by
the evidence entry point. The three targets are:

| Pair | Support | Target T on (s,c_0,c_1) |
| --- | --- | --- |
| Three-cycle and transposition | 20 | diag(0_6,P^T P), P=I+R_1 |
| Rotations about x and z, cosine 3/5 | 34 | e_8 e_8^T, with zero-based index 8 |
| The modulo-five permutations | 63 | diag(0_10,P^T P), P=I+R_1+R_1^2+R_1^3 |

Summing weak native inequalities with these positive weights gives
theta^T T theta<=0. Each target is a square. For the first pair,
P c_1=0 removes the fixed drift of the order-two odd matrix. For
the third, P c_1=0 removes the fixed drift of its order-four odd
matrix. For the second, (c_1)_z=0 removes the fixed-axis drift;
I-R_1 is invertible on the xy plane. In every case the odd affine
orbit is bounded, which contradicts the finite all-ones segments.
This excludes all seeds and translations for each specified pair.

The rational rotation pair has infinite order. If its eigenvalue
were a root of unity, 2 cos(theta)=6/5 would be a rational algebraic
integer and hence an integer, a contradiction. Thus the certificate
is not restricted to finite permutation groups.

## Scope and controls

The three matrix identities use the displayed Euclidean Gram
matrices, not an arbitrary positive quadratic form for the same
fixed pair. A simultaneous change of coordinates and inner product
preserves the general orthogonal statements.

The five-dimensional pair also furnishes the counterexample to
deriving a common fixed drift from (2) alone. Its full covariance
certificate uses additional native information. Nothing here proves
that every noncommuting orthogonal pair has such a certificate.
All comparisons use actual positive finite numerals. Constants
remain weak on bounded 3x-1 and 5x+1 cycles, and no growing finite
segment or word orbit is called divergence.
