---
name: theory/models_computation/weak_proper_interpretations/L8292_quadratic_odd_projection_obstruction/_proof
desc: "Projection normalization, scalar tail constraints, a full rational covariance identity, and a matched-prefix properness pump."
tags: []
sources: []
created: 2026-10-27T22:05:00Z
updated: 2026-10-27T22:05:00Z
---

# theory/models_computation/weak_proper_interpretations/L8292_quadratic_odd_projection_obstruction/_proof

Assume a weak W of the stated form exists. Its actual reached affine
hull is invariant under both digit maps. If that hull has dimension at
most two, restrict the maps and complete the square in the restricted
positive quadratic readout. An additive constant has no effect on
weakness. The restriction is contradicted by
[[theory/models_computation/weak_proper_interpretations/L8289_two_dimensional_unipotent_obstruction/_index|L8289]];
dimension one is also covered by L8288, and dimension zero fails 3->5.
We may assume that the reached affine hull is all of R^3.

By a real linear coordinate change put N=E12. Since Nc1!=0, a further
scaling of x,y and a shear in y,z put the odd map in the form

    G1(x,y,z)=(x+y+u,y+1,z).

The readout remains positive definite. The coefficient of k^3 in
the squared-norm comparison of G1^k z(m) and G1^(k-1) z(3m+2)
gives the necessary scalar inequality

    y(3m+2)<=y(m)+1.                                            (1)

Indeed the common quadratic leading vector is e1/2, and the next
coefficient differs only in its first coordinate, by
y(3m+2)-y(m)-1. The coefficient is Q11 times this difference.

## 1. Restricting and normalizing the projection

Rank at most one is already excluded by
[[theory/models_computation/weak_proper_interpretations/L8288_unipotent_rank_one_obstruction/_index|L8288]].
If rank(A)=3 then A=I, so y has constant zero increment and odd
increment one. Equation (1) at m=1 and m=4 forces that zero increment
both <=0 and >=1. Hence rank(A)=2.

By
[[theory/models_computation/weak_proper_interpretations/L8291_unipotent_mod_three_visibility/_index|L8291]],
the blocks 1^k0 and 1^(k-1)00, for even positive k, have equal
clipped radii on the full reached space. Since A^2=A, their linear
parts are A J^k and A J^(k-1). Write b=A21. Directly, for a rank-two
projection and N=E12, the characteristic polynomial of A J^t is

    z (z-1) (z-(1+t b)).                                        (2)

For example its trace is 2+t b, its determinant is zero, and its
second characteristic coefficient is 1+t b, using A^2=A and
(AN)^2=b AN. Equality of the clipped radii at adjacent exponents
for arbitrarily large even k forces b=0.

Write A=I-v ell with ell(v)=1. The condition A21=0 says v2 ell1=0.
If v2=0, the second row of A is the identity row, so the y coordinate
again has constant zero increment; (1) gives the same contradiction.
Thus ell1=0. The projection has block form

    A=[[1,r],[0,P]],  P^2=P, rank(P)=1, rP=0,

where P acts on (y,z). The shear x -> x+r(y,z), which commutes with
N=E12, removes r. The x seed and x translations remain arbitrary.
Write the bottom zero translation as c and the bottom odd translation
as e=(1,0). Put a=(Pe)_y and b0=(Pc)_y.

For any numeral containing a zero after the leading digit, idempotence
and the translation bottom odd map give

    y(n)=C+a O(n)+b0 Z(n)+(1-a) r(n),                            (3)

where O,Z omit the leading digit and r is the trailing-one count.
The constant C depends on the initial state and zero translation.
This is the direct expansion into P and I-P components. For m not
all ones, both m and 3m+2 contain a zero, and r(3m+2)=r(m).

Use m=(4^j-1)/3, j>=2. Its changes in (O,Z) under m -> 3m+2 are
(2-j,j). Use also m=4(4^j-1)/3, whose changes are (j+1,-j).
Equation (1) and j tending to infinity give b0<=a and a<=b0.
Therefore b0=a. The comparison m=2 has length gain two and now
gives a<=1/2.

If a=0, the remaining case has a simpler degree contradiction. If the
first row of P is zero, y resets to a constant at every zero. If that
row is nonzero, rank one and b0=a=0 imply Pe=Pc=0. In that case the
P component of the bottom state is constant, while its other component
depends only on the bounded trailing run after a zero. In either case,
the source words 11(01)^(j-1)001 have norm O(j), but the target words
100 1^(2j) 0 have a nonzero quadratic x coordinate. They form the
native edge (20*4^j-5)/3 -> 10*4^j-2, contradicting weakness.

Assume a!=0. Both Pc and Pe lie on the same rank-one image and have
equal nonzero y coordinate, hence Pc=Pe. A translation of the bottom
origin in ker(P) makes c=e. If P12=0, idempotence forces a=1, already
inconsistent with a<=1/2. Thus P12!=0, and rescaling z puts P into

    P_a=[[a,a],[1-a,1-a]].                                      (4)

Finally translate the bottom origin along im(P_a) to make the initial
sum y+z equal to two. These translations preserve c=e. Write the
initial bottom state as (2a+eta,2-2a-eta). Changes to the x increment
caused by moving the y origin are absorbed into its arbitrary odd
translation. The normalized family is therefore

    G0(x,y,z)=(x+p, a(y+z)+1, (1-a)(y+z)),
    G1(x,y,z)=(x+y+u, y+1, z),
    s=(s_x,2a+eta,2-2a-eta).                                   (5)

The coordinate changes can make the readout an affine quadratic rather
than a homogeneous one. It remains the original positive quadratic
form evaluated on an affine function of (x,y,z). The constant feature
in the next section handles this exactly.

## 2. Eight universal features

For the actual binary numeral of n define L=bitlength(n)-1,
O=popcount(n)-1, r=nu_2(n+1), q the indicator that n is all ones,
and I its leading-one run length minus one. For each appended one
after the leading digit, let m be the prefix just before that digit.
Define

    X_a(n)=sum_(these prefixes m) [L(m)-r(m)+1+2q(m)],
    X_c(n)=sum_(these prefixes m) [r(m)+1-2q(m)],
    f(n)=(X_a,X_c,I,L,r,q,O,1).

In (5), the bottom coordinates and x are exactly

    y=a(L-r+1+2q)+eta q+r+1-2q,
    z=L+2-y,
    x=s_x+p(L-O)+u O+a X_a+X_c+eta I.                           (6)

For words with a zero, compute y at the last zero and then append r
ones. For all-ones words, use r=L+1 and q=1. This proves the first
line. Both bottom digits increase y+z by one. Summing the first
line over appended ones proves the last line, since the sum of q(m)
over those prefixes equals I. Thus (6) uses the actual leading state,
including the exceptional initial ones run.

Every original positive quadratic readout in (5), including all the
affine coordinate changes, is therefore f(n)^T H f(n) for some
positive semidefinite eight-by-eight matrix H. This is a relaxation:
allowing all such H can only enlarge the candidate class.

## 3. Exact positive covariance and the properness contradiction

The retained 28 positive rational pairs (n,lambda_n) in
`evidence/assets/certificate.json` satisfy the full identities

    sum lambda_n [L(C(n))-L(n)]=0,
    sum lambda_n [f(C(n))f(C(n))^T-f(n)f(n)^T]
       =diag(1,1,0,0,0,0,0,0).                                 (7)

Every n is an actual integer at least three. The evidence entry point
recomputes every feature and every matrix entry over the rationals.
No optimizer status or approximate positive-semidefinite test is used
as a premise. Summing the weak native inequalities with these weights
gives H00+H11<=0. Since H is positive semidefinite, both diagonal
entries are zero and their complete rows and columns vanish. The
readout is independent of X_a and X_c.

Use the matched-prefix transfer from L8288. For every even b>=22,

    n_b=5*2^b+3774,
    C^6(n_b)=1215*2^(b-6)+14336=:y_b.

The numerals y_b and n_(b+2) both start with 10, have equal length,
equal popcount and trailing-one count zero. Thus their remaining
coordinates (I,L,r,q,O,1) are identical: I=q=r=0, L=b+4 and O=10.
Equation (7) gives W(y_b)=W(n_(b+2)). Weakness then implies
W(n_b)>=W(n_(b+2)) for every even b>=22. These values are bounded
above by W(n_22), whereas W=L+f^T H f>=L tends to infinity.
This is a contradiction and proves the theorem.

## Scope and controls

The covariance certificate covers every real a,eta and every x seed
and translation in (5), not just a fitted point. The normalization is
specific to the stated three-dimensional rank-one shear with Nc1!=0.
It does not cover Nc1=0, a size-three Jordan block with lower odd degree,
or general higher-dimensional projections. The use of a full positive semidefinite
matrix in (7) is essential; finitely many directional cuts would not
justify removing its rows.

The equality transfer changes the integer and is not a divergent
native orbit. Its carries and the scalar comparisons belong to 3x+1.
Bounded 3x-1 and 5x+1 cycles admit constant weak values, and no finite
growing prefix is treated as a divergence proof.
