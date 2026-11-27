---
name: theory/spine_potential/paid_excursion/L12938_original_source_lattice_quotient/_proof
title: "L12938: Proof"
desc: "Original-source image and widening identities."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# L12938: Proof

***

For shortcut T(x)=x/2 at even x and (3x+1)/2 at odd x, fix one
positive integer m. Put X_n=T^(4n)(m), O_n equal to the number of odd steps
before time 4n, p_n=3^(O_(n+1)-O_n), and

    16X_(n+1)=p_n X_n+b_n,  Y_n=X_n/3^O_n,  g_n=b_n/3^O_(n+1).

The full linear carry matrix at height h and width K has raw entries

    Araw_(i,j)=b_(i+j)3^(O_(i+K+1)+O_j-O_(i+j+1)), i<h, j<=K.

Dividing each row by its full nonzero integer gcd gives A(h,K); a zero row
remains zero. These equations are equivalent to sum_j c_j3^O_j g_(i+j)=0.
The original linear value is phi(c)=sum_j c_jX_j, with endpoint X_(h+K).

The coefficient stopping time sigma(m) is the first u>=1 with 3^o_u<2^u.
A positive coefficient survivor means sigma(m)=infinity. Every local word,
state and endpoint below belongs to this same original.

Fix h at a normal index and r>=0, K=h+r. A_0=A(h,h) and A_r=A(h,h+r),
both cleared. Let rho_i be the integer with A_r[i,0..h]=rho_i A_0[i]. (The
raw rows differ by 3^(O_(i+h+r+1)-O_(i+h+1)), so rho_i is a positive integer
dividing that power times r_i(0)/r_i(r).) Lambda_r=ker_Z A_r, of rank r+1.
c_0 is the primitive square generator, v the signed minors of A_0,
D_0=gcd(v), M_h=||c_0||_inf. N_0=|phi(c_0)|. Lambda_r^0=Lambda_r cap ker phi.
pi_r X is the orthogonal projection of X|_(0..K) onto span_R Lambda_r.
p is the projection onto the last r coordinates. d_k(.) is the gcd of the
k by k minors. mu_2(h,r) is the least l2 norm of c in Lambda_r with phi(c)!=0.

## Lattice identities

**LQ1 (embedding).** Lambda_r cap (Z^(h+1) x 0) = Z c_0, and N_r | N_0.
Proof: rows of A_r on the first h+1 columns are nonzero multiples of A_0's
rows, so the vectors of Lambda_r supported there form ker_Z A_0 = Z c_0.
Since c_0 is in Lambda_r, N_0 is in phi(Lambda_r)=N_r Z.

**LQ2 (source lattice).** phi(Lambda_r)=N_r Z with
N_r=d_(h+1)([X;A_r])/d_h(A_r)=gcd_J |phi(v^J)|/d_h(A_r). Here J runs over the
(h+1)-column subsets and v^J is the signed-minor (square cofactor) vector of
A_r on J. Proof: by Smith form A_r=U[S 0]V. With c=V^(-1)c' and
x'=XV^(-1), Lambda_r=V^(-1){c'_(1..h)=0} and phi(Lambda_r)=gcd_(k>h)(x'_k)Z.
The (h+1)-minors of [x';[S 0]] vanish unless the column set contains 1..h,
and the remaining ones are +-x'_k prod s_i. Left multiplication by diag(1,U)
and right multiplication by V^(-1) preserve d_(h+1). So
d_(h+1)([X;A_r]) = d_h(A_r) N_r. Expanding each (h+1)-minor along its first
row gives phi(v^J).

**LQ3 (projection index).** I_r:=[Z^r : p(Lambda_r)] equals
d_h(A_r[cols 0..h])/d_h(A_r) = (prod_i rho_i) D_0/d_h(A_r).
Proof: the Plücker coordinate of the saturated Lambda_r on an (r+1)-set T is
+-det A_r[T^c]/d_h(A_r), since the complementary maximal minors have gcd
d_h(A_r) and a saturated lattice has coprime Plücker coordinates. Extend c_0
(primitive in Lambda_r by LQ1) to a basis {c_0,e_1..e_r}. On
T={k} union {h+1..h+r} the coordinate is +-c_(0,k) I_r. Comparing with
+-(prod rho_i) v_k/d_h(A_r) and using c_(0,k)=v_k/D_0 gives the identity.

**LQ4 (source-zero sublattice is a Y-Hankel kernel).** Lambda_r^0 =
{c: sum_j c_j 3^(O_j) Y_(i+j)=0, 0<=i<=h}, of rank r at a normal index.
Proof: if Ac=0 and S_0=0 then 16 S_(i+1)=p_i S_i forces S_i=0 for all
i<=h, and S_i=3^(O_i) sum_j c_j 3^(O_j) Y_(i+j). Conversely R_i=16S_(i+1)-p_iS_i.
The rank count uses the nonsingular H_(h+1)(Y) inside.

**LQ5 (covolume identity).** det Lambda_r = det Lambda_r^0 * N_r/||pi_r X||_2.
Proof: Lambda_r = Lambda_r^0 + Z c* with phi(c*)=N_r. Inside V=span Lambda_r,
span Lambda_r^0 is the hyperplane orthogonal to pi_r X, and c* lies at
distance N_r/||pi_r X|| from it.

**LQ6 (two-sided bound).** Put e=N_r/||pi_r X||_2. Then

    e <= mu_2(h,r) <= sqrt(e^2+rho_cov(Lambda_r^0)^2).

Indeed a nonzero source value has absolute value at least N_r, so
Cauchy--Schwarz gives the lower bound. A vector of source N_r exists. Its
component perpendicular to span Lambda_r^0 is fixed and has length e.
Subtract a lattice vector of Lambda_r^0 to reduce the parallel component to
its covering radius. Orthogonality gives the squared upper bound. At r=0,
the parallel space is zero, and ||c_0||_2=e exactly.

These identities describe an arithmetic image and a geometric cost. They do
not imply a subcritical original-source upper rate. Finite displayed short
vectors are upper witnesses, not asserted optima. The determinant and normal
index identities used here retain the full row content.
