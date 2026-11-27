---
name: theory/g1_tower/L3163_three_phase_cofactor_content/_proof
desc: |
  An exact ordinary-norm formula and a reduced-neighbor upper divisor for the three-phase normalized affine determinant.
tags: []
sources: []
created: 2026-10-26T08:39:05Z
updated: 2026-10-26T08:39:05Z
---

# theory/g1_tower/L3163_three_phase_cofactor_content/_proof

***

Let d_j=1+ceil(j/3), g_j=1, and let S,T,E,rho be the reset
coordinates of [[theory/g1_tower/L3162_convex_tail_normalization/_index|L3162]].
Throughout the cofactor formulas in this proof, u_l=E_(3l)/3^S_(3l)
is the sampled sequence. Thus
S_(3l)=(3l^2+7l)/2 and T_(3l)=(3l^2+15l)/2.
Write H_n(X)=det(X+u_(i+j))=a_n X+b_n and let P_n be its
primitive integer normalization. L3162 supplies its exact dyadic
valuation and the minimal denominator by strict convexity of both clocks.

### Neighboring pencils: the exact resultant and its limit

For any rational sequence u_j, set delta_j=u_(j+1)-u_j and

    J_m=det(delta_(i+j))_(0<=i,j<m).

Write det(M+u_(i+j))_(i,j<n)=a_n M+b_n. Then

    a_(n+1)b_n-a_n b_(n+1)=J_n^2.                  (13)

One proof uses the symmetric bordered matrix with top-left entry zero,
the rest of its first row and column ones, and the (n+1)-by-(n+1)
u-Hankel matrix below and to the right. Its determinant is -a_(n+1).
In the two-row/two-column determinant identity, deleting the first or
last index gives b_(n+1) or -a_n; deleting both gives b_n. The cross
minors equal J_n after adjacent row differences. Substitution gives
(13), including its sign. This proof is ordinary determinant algebra.

If a_n=lambda_n A_n and b_n=lambda_n B_n are the primitive pencils,

    A_(n+1)B_n-A_n B_(n+1)=J_n^2/(lambda_n lambda_(n+1)).

Thus the projected content is not independent at adjacent orders. In
the h=3 minimal-denominator normalization below, for every prime p>3,

    v_p(G_n)+v_p(G_(n+1)) <= 2 v_p(J_n).

This does not itself bound either content by a useful rate. In
particular, it supplies no lower bound on the odd content, and no
upper bound after the common factors of neighboring J's are removed.
The attempted use of adjacent resultants stops at exactly that joint
arithmetic-divisor estimate. Formula (13) was independently checked on
the computed pencils, not used to reconstruct them.

### The real cofactor size on h=3 is now controlled at every order

In this subsection u_l denotes the sampled value E_(3l)/3^S_(3l).
Take d_j=1+ceil(j/3), g_j=1, and define

    q=3/2, r=q^(-3)=8/27, z=8/9, x=z^3=512/729, c=1/3.

Directly splitting the three consecutive reset increments gives

    delta_l=u_(l+1)-u_l
           =c x^l r^(l(l-1)/2) sum_(s=0..2)(z q^(-l))^s.     (14)

Every delta_l is positive. Moreover sum_l delta_l<=3, since the
bracket is at most 1+z+z^2 and
c(1+z+z^2)/(1-x)=3. This is a bound at the real place only; it never
identifies the real sum with the compatible dyadic bank rho.

Let m>=1. Expanding each row of J_m into its three terms, and taking
the Gaussian factors out of rows and columns, gives

    |J_m|=c^m x^(m(m-1)) r^(m(m-1)(m-2)/2) F_m,
    sign(J_m)=(-1)^(m(m-1)/2),

    F_m=sum_(s_0,...,s_(m-1) in {0,1,2})
          (z q^(-(m-1)))^(sum_i s_i)
          product_(i<j)(1-q^(-(3(j-i)+s_j-s_i))).             (15)

The row nodes are q^(-(3i+s_i)). Their exponent intervals
[3i,3i+2] are disjoint and ordered. Every Vandermonde term therefore
has the same sign; no cancellation estimate or finite-section
invertibility assumption is being made. All factors in (15) are
strictly positive. Keeping only s_i=0 and bounding the other factors
by one yields

    (11/19)^m <= F_m
       <= (1+z q^(-(m-1))+z^2 q^(-2(m-1)))^m.                (16)

For the lower bound, product_(k>=1)(1-r^k)>=1-sum_(k>=1)r^k
=11/19; the all-zero term product_(k=1..m-1)(1-r^k)^(m-k)
is at least the mth power of this infinite product.

It remains to bound BOTH coefficients by J_m, since a slope bound
alone would not control the primitive 1-norm. Set n=m+1. After row
differences, let M_(m,l) be the m-by-m delta minor retaining columns
{0,...,m} except l. Then

    a_n=sum_(l=0..m)(-1)^l M_(m,l),
    b_n=sum_(l=0..m)(-1)^l u_l M_(m,l),
    M_(m,m)=J_m.                                           (17)

All these minors share J_m's sign. For l=m-k, their ratio to J_m
is x^k r^(binom(m,2)-binom(m-k,2)) times a positive weighted mean
of the kth elementary symmetric polynomial in the row nodes.
Those nodes are componentwise at most 1,r,...,r^(m-1). The sum over
all k-element subsets of these latter nodes is at most

    r^(k(k-1)/2) / product_(j=1..k)(1-r^j).

This identity follows by writing the increasing chosen indices as
0,1,...,k-1 plus a nondecreasing sequence and summing its geometric
series. Consequently, for k>=1,

    0<M_(m,m-k)/J_m <= (19/11)(x r^(m-1))^k.

Put X_m=x r^(m-1) and e_m=(19/11)X_m/(1-X_m). For m>=2,
e_m<=e_2=77824/171457<1. Equations (17), together with 0<=u_l<=3,
give the explicit two-sided coefficient bound

    1-e_m <= (|a_n|+|b_n|)/|J_m| <= 4(1+e_m).              (18)

The lower bound uses the unique dominant minor of a_n. The upper
bound covers b_n as well. No fitted determinant asymptotic enters
(14)-(18).

### An exact ordinary-size reduction to one odd integer surplus

L3162 gives the minimal odd denominator and dyadic content

    D_n=n(n-1)(4n+5)/2,
    e_n=(3/2)(n-1)(n-2)(n+3).

Let G_n be the odd part of the gcd of the integer coefficients of
3^D_n H_n; the full gcd is 2^e_n G_n. It is coprime to 3. Put

    Z_n=(n^3+7n^2-4n-4)/2,
    theta_n=(|a_n|+|b_n|)/|J_(n-1)|.

All the powers of 2 in (15) cancel 2^e_n exactly. Thus the primitive
norm has the EXACT formula, for n>=3,

    ||P_n||_1=(3^Z_n/G_n) F_(n-1) theta_n.                  (19)

In particular log2||P_n||_1=Z_n log2(3)-log2 G_n+O(n),
where (16) and (18) give explicit bounds for the error. This closes
the ordinary-size component of this fixed normalized-family test.
The content G_n is still the ACTUAL integer coefficient gcd, never a
generic polynomial gcd substituted for it.

There is also an all-order common divisor. With m=n-1,

    Q_m=product_(k=1..m-1)(3^k-2^k)^(m-k) divides G_n.       (20)

To prove (20), regard q as an indeterminate, put x=(2q^(-2))^3,
z=2q^(-2), c=(2q)^(-1), and work in Z[1/2,q,q^(-1)]. After the
row and column monomials have been removed from a delta minor,
row i is a polynomial of degree 3i+2 in the column variable q^(-j).
The determinant is alternating in these variables, hence divisible
by their Vandermonde. Every m-element subset of {0,...,m} has at
least as many congruent pairs modulo d as the balanced subset
{0,...,m-1}. Counting the cyclotomic factors of its Vandermonde
therefore shows that every deletion minor M_(m,l) is divisible by
product_(k=1..m-1)(q^k-1)^(m-k), up to units and powers of 2.
The coefficients u_l in (17) also belong to this localization, so
both a_n and b_n retain the divisor. Specializing q=3/2, its numerator
is Q_m. Every factor of Q_m is coprime to 6; clearing denominators
and then removing the dyadic content cannot remove this divisor.

Define the positive integer R_n=G_n/Q_(n-1). This is the remaining
specialized surplus for THIS family. Since

    log2 Q_(n-1)=log2(3) n(n-1)(n-2)/6+O(n),

equations (19)-(20) give the two-sided asymptotic identity

    log2||P_n||_1
      =log2(3)(n^3/3+4n^2-7n/3-2)-log2 R_n+O(n).          (21)

The O(n) is explicit: product_(k>=1)(1-(2/3)^k)>1/16
(use its first four factors and the geometric-series bound on the
tail), (16), and (18) give upper and lower geometric bounds.
The exact dyadic valuation remains V_n=(9/2)(n-1)(n+2).

Hence useful cofinal margins in this family require

    limsup_n log2 R_n/n^3 >= log2(3)/3.

The positive integer norm also gives limsup log2 R_n/n^3<=log2(3)/3.
Thus a useful subsequence must attain equality in the cubic rate; a
strict cubic excess cannot occur. A strict upper bound below the
threshold refutes this family as a supplier. At equality, put
alpha=log2(3). Formula (21) gives

    V_n-log2||P_n||_1
      =log2 R_n-(alpha/3)n^3-(4alpha-9/2)n^2+O(n).

A limsup of (log2 R_n-(alpha/3)n^3)/n^2 strictly greater than
4alpha-9/2 suffices along a subsequence, while a strict upper bound
below it excludes this family. Equality again needs lower terms.
No such arithmetic rate is proved here. In particular the known divisor (20)
alone gives no conclusion against the TRUE primitive margins.

Exact first-test values are:

| n | V_n | primitive height bits | bits of G_n | bits of Q_(n-1) | R_n |
| --- | --- | --- | --- | --- | --- |
| 4 | 81 | 124 | 3 | 3 | 1 |
| 8 | 315 | 646 | 85 | 72 | 10295 |
| 12 | 693 | 1790 | 333 | 317 | 51475 |
| 16 | 1215 | 3742 | 863 | 840 | 7463875 |
| 20 | 1881 | 6711 | 1771 | 1744 | 124826875 |

These are diagnostics only. The finite surplus sizes do not bound
future R_n, and neither (21) nor its data is a refutation of L1467.

The adjacent-resultant idea admits a sharper exact first reduction.
Let N_m be the odd part of the numerator of J_m in lowest terms, set
Q_0=1, and put

    C_m=gcd(N_m/Q_m, N_(m+1)/Q_(m+1)),
    Bdry_m=product_(k=1..m)(3^k-2^k).

The Vandermonde argument also proves Q_m|N_m. With m=n-1, (13)
at the two adjacent indices gives

    G_n G_(n-1) | N_m^2,
    G_n G_(n+1) | N_(m+1)^2,

where G_1=1. Removing the proved Q factors shows that R_n divides

    (Q_m/Q_(m-1))
       gcd((N_m/Q_m)^2, (3^m-2^m)(N_(m+1)/Q_(m+1))^2).

For integers a,b,t, gcd(a^2,t b^2) divides t gcd(a,b)^2,
as follows prime by prime. Therefore

    R_n | Bdry_m C_m^2.                                   (21a)

This is an exact upper-divisor theorem, not a size extrapolation.
Since log2 Bdry_m=O(m^2), a subcubic bound log2 C_m=o(m^3)
would refute this normalized family as a cofinal supplier by (21).
More generally limsup log2 C_m/m^3<log2(3)/6 suffices. It would
not refute L527, or the different family in L1467.

The first test of this joint-divisor route was run in full: C_m=1
for 1<=m<=6 and C_m=2059=3^7-2^7 for 7<=m<=19. In particular,
the tempting assertion that the reduced neighbors are always coprime
is FALSE already at m=7. The scoped repair is the rate bound above,
not coprimality. Neither the continued constancy of C_m nor a
subcubic bound is inferred from these finite data. Formula (21a)
was checked by exact divisibility at every tested order.
