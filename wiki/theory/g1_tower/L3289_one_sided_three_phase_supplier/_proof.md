---
name: theory/g1_tower/L3289_one_sided_three_phase_supplier/_proof
desc: |
  A one-sided moment expansion gives exact nonvanishing; triangular
  row filters supply enough q-power content for a cubic surplus.
tags: []
sources: []
created: 2026-10-26T20:28:39Z
updated: 2026-10-26T20:39:52Z
---

# theory/g1_tower/L3289_one_sided_three_phase_supplier/_proof

***

The proof keeps the bank variable X throughout. Write v2(0)=infinity.
The polynomial is the d=1 specialization of
[[theory/g1_tower/L3335_three_phase_mixed_grid_supplier/_index|the canonical mixed-grid supplier]]:
the identity w_j(q,-3X)=q^j v_j(X) and matrix transposition give
D_n(X)=q^(-2n(n-1)) Z_n(q,-3X). All primitive claims below
therefore concern that same polynomial. The triangular matrix in
the nonvanishing argument is an alternative to its assignment proof.
The identities for phi used below, valid at every integer argument, are

    phi(j+3)=phi(j)+j+3,
    phi(3u+j)=phi(3u)+uj+phi(j),
    phi(j)-phi(j-1)=ceil(j/3).

In particular phi is discretely convex, is nonnegative on all integers,
and phi(j)>=1 for j>=1. The series defining the seed converges in Q_2
and also defines a separate real value; those two values are never equated.

## Exact dyadic nonvanishing

At the compatible two-adic seed, subtracting the finite prefix gives

    v_j(rho)=sum_(k>=1) z^(j+k) q^(phi(j)-phi(j+k)).

Thus, with column index j and row index i,

    v_(3i+j)(rho)=sum_(k>=1) mu_k^i C_(j,k),
    mu_k=z^3 q^(-k),
    C_(j,k)=z^(j+k) q^(phi(j)-phi(j+k)).                 (1)

The mu_k have strictly increasing valuations 6+k. Cauchy--Binet
expresses D_n(rho) as a convergent sum over k_1<...<k_n of
the Vandermonde determinant in the mu_k times det(C_(j,k_i)).
One can first use a finite sum in (1) and pass to the limit: the
valuations of the omitted entries, and then of omitted determinant
terms, tend to infinity.

For k_i=i, 1<=i<=n, the second determinant has prefactor valuation

    2n^2-sum_(j=0)^(n-1)phi(j),

and its remaining determinant is det(q^(-phi(j+i))). Reverse its
columns. Since 3 divides n, factor q^(-phi(n)) from each row and
q^(-(n/3)j), q^((n/3)l) from row j and column l. The latter factors
cancel in the determinant. The remaining matrix is

    (q^(-phi(j-l)))_(0<=j,l<n).

It is integral over Z_2, has diagonal entries one, and entries strictly
below the diagonal divisible by two. Its reduction modulo two is
upper triangular with diagonal one. Therefore this determinant is a
unit and the remaining determinant before normalization has valuation
n phi(n).

The Vandermonde determinant has valuation

    sum_(i=1)^n (n-i)(6+i)
      =3n(n-1)+(n^3-n)/6.

The term for {1,...,n} consequently has valuation

    R_n=(n^3-n)/6+5n^2-3n+n phi(n)-sum_(j=0)^(n-1)phi(j). (2)

Every other selected set has k_i>=i and at least one strict inequality.
Discrete convexity and rearrangement give

    min_pi sum_(j=0)^(n-1)phi(j+k_(pi(j)))
      =sum_(i=1)^n phi(n-i+k_i)>=n phi(n).

The other prefactors in (1) and the Vandermonde valuation are
nondecreasing with every k_i. The factor z^(sum k_i) alone increases
the valuation by at least two for a different set. Hence every other
term has strictly greater valuation than (2). No cancellation of the
least term is possible. This proves D_n(rho)!=0 and (2).
Using phi(j)=j^2/6+j/2+O(1) gives

    R_n=(5/18)n^3+O(n^2).                               (3)

The leading coefficient of D_n is also nonzero: after row and column
scaling its homogeneous matrix is (q^(ij)), a Vandermonde matrix at
the distinct points 1,q,...,q^(n-1). Thus its degree is n.

## A stronger q-power content divisor for the changed rows

Here q is an indeterminate. Put p_j=phi(j)+j and

    w_j(q,X)=q^p_j X-sum_(l=0)^j 2^l q^(p_j-p_l),
    W_n(q,X)=det(w_(3i+j)(q,X))_(0<=i,j<n).

For j>=0 these are integer polynomials. The recurrence
w_j=q^(1+ceil(j/3))w_(j-1)-2^j extends w to all integer j over
Z[1/2,q,q^(-1)][X]. On that extension

    ord_q w_j>=-3.                                     (4)

Indeed p_j has minimum -3. For j<0 the backward formula is
q^p_j X+sum_(l=j+1)^(-1)2^l q^(p_j-p_l).
By convexity, the maximum of p_l on [j,-1] is at an endpoint,
and p_(-1)=-1, so every displayed exponent is at least -3.

Fix a column c and regard u_i=w_(3i+c) as a sequence in the row
index i. Three recurrence steps give

    u_i=q^(3i+c+3)u_(i-1)-b_i,

where b_i is a linear combination, with coefficients depending on c,
of 8^i, (8q)^i and (8q^2)^i. Let B be backward shift in i and set

    F_k(B)=product_(r=0)^2 (1-8q^(3k+r) B),
    U_(l,i)=product_(k=0)^(l-1) F_k(B) u_i.

Since F_0 b=0 and B q^(3i)=q^(-3)q^(3i)B, one has exactly

    U_(l,i)=q^(3i+c+3) F_(-1)(B) U_(l-1,i-1).           (5)

The coefficients of B^k in F_-1, for k=0,1,2,3, have q-orders
0,-3,-5,-6. Assume the bound below for l-1 and insert it into (5).
The smallest coefficient-order correction occurs at k=3 and equals
-6-12(l-1). Starting from (4), induction proves

    ord_q U_(l,i)>=l(3i+c+3)-6l^2-3.                   (6)

This bound is coefficientwise in X and applies at every integer i,c.

Apply row i's operator with

    l_i=min(floor(i/3),floor((2i+n+2)/12)).

Its degree in B is 3l_i<=i, and its constant coefficient is one.
These simultaneous row operations form a unit lower triangular
matrix over Z[q], so preserve W_n. The l_i are nondecreasing.
For every determinant permutation, rearrangement gives

    sum_i l_i pi(i)>=sum_i l_i(n-1-i).

Therefore q^Q_n divides W_n in Z[q,X], where

    Q_n=max(0,sum_(i=0)^(n-1)
                    [l_i(2i+n+2)-6l_i^2-3]).            (7)

The limiting choice is l_i/n=min(x/3,(2x+1)/12) at x=i/n.
It switches at x=1/2, and a direct integral gives

    Q_n/n^3 -> integral_0^(1/2) x/3 dx
                +integral_(1/2)^1 (2x+1)^2/24 dx
              =1/24+19/144=25/144.                     (8)

Floors and the lower-degree terms in (7) contribute O(n^2).
This divisor is specific to the changed row indices; the filters
have degree three in that index, rather than degree seven in a
consecutive-row construction.

## Primitive normalization and ordinary height

Return to q=3/2 and put

    E_n=sum_(i=0)^(n-1)phi(4i),
    A_n(X)=2^E_n 3^(2n(n-1))D_n(X).

For z=2/q one has w_j(q,-3X)=q^j v_j(X), whence

    A_n(X)=2^(E_n+2n(n-1)) W_n(3/2,-3X).                (9)

Convex rearrangement bounds the q-degree of W_n by
E_n+2n(n-1), so A_n has integer coefficients. Equation (7) and
homogenization of its integer polynomial quotient show that 3^Q_n
divides every coefficient of A_n. No upper bound on extra content
is needed.

At the real place there is a fixed K>0 such that
||v_j||_1<=K q^phi(j), because the positive real series
sum z^l q^(-phi(l)) converges. Convex rearrangement again gives

    ||A_n||_1<=n! K^n 3^(E_n+2n(n-1)).                  (10)

Let C_n be the full positive coefficient gcd of A_n and P_n=A_n/C_n.
The dyadic part of C_n cancels exactly between valuation and logarithmic
norm. Its odd part is at least 3^Q_n. Equations (2), (9) and (10) yield

    V_n-log2||P_n||_1
      >=R_n+E_n-(E_n+2n(n-1))log2(3)
                    +Q_n log2(3)-log2(n! K^n).          (11)

Since E_n/n^3 -> 8/9, (3) and (8) prove the claimed lower rate

    eta=5/18+8/9-(8/9-25/144)log2(3)
       =7/6-(103/144)log2(3)>1/45.                     (12)

The last inequality follows from 3^5<2^8, so log2(3)<8/5.

## One rational bank and the tape consequence

If rho=r/s in lowest terms with s>0, then s is odd since rho is in Z_2.
For every n divisible by three, s^n P_n(r/s) is a nonzero integer by
(2), has valuation V_n, and has absolute value at most
max(|r|,s)^n ||P_n||_1. Its valuation cannot exceed the binary
logarithm of that upper bound. This contradicts (12), whose surplus
divided by n tends to infinity. Thus rho is irrational.

For the unit-gap reset tape d_j=1+ceil(j/3), write
S_(j+1)=sum_(i=0)^j d_i=j+1+phi(j) and
T_j=sum_(i=0)^(j-1)(1+d_(i+1))=2j+phi(j).
The reset equation

    2^(1+d_(j+1)) M_(j+1)=3^d_j M_j+1

forces an infinite integer bank M_0 to equal
-sum_(j>=0)2^T_j/3^S_(j+1)=rho in Q_2. This is impossible.
The conclusion concerns this tape alone. It supplies no periodic
identity, content divisor or nonvanishing theorem for arbitrary H1.

For q=a/2, z=4/a and odd a>=3 the same dyadic and q-power proofs
hold; (12) has log2(a) in place of log2(3), and is negative at a=5.
Changing the offset sign replaces X by -X and rho by -rho, retaining
all polynomial roots and multiplicities. The cyclic controls do not
realize the unbounded-depth designed tape, and are not contradicted.
