---
name: theory/g1_tower/L11700_binary_triangular_profile/_proof
desc: |
  Unique binary minor valuations determine the full lattice flag and both norm bounds.
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T11:32:04Z
---

# theory/g1_tower/L11700_binary_triangular_profile/_proof

***

Fix the following notation: m=3r, n=2r,
c_i=i(i-1)/2+B_i, B_i=sum_(k<=i)floor(sqrt(k)),
E=m(m+1)/2+mn+18(m+n+1), h_j=j(m+n-j),
w_j=2^((m+18)j)/3^(h_j+17j), and alpha=log2(3).

## The exact binary triangular bound

Write Delta_l=c_(l+1)-c_l=l+floor(sqrt(l+1)). For 1<=j<=n put

    beta_j=max(0,
        (n-j)(m-Delta_(m-j)),
        E-18(m+n-j+1)-mj-(n-j)Delta_(m-j)-c_(m-j+1)).   (B1)

There is an upper triangular integer basis of a sublattice of the head-zero
coefficient congruence lattice, with jth diagonal 2^beta_j. Its reverse-order
weighted Gram--Schmidt lengths are exactly 2^beta_j w_j.

Proof: take the rational exact kernel on coordinates j,...,n with a_j=1,
killing coefficients m+1,...,m+n-j. Strict convexity gives a unique least
binary determinant term. Indeed, for increasing row indices k<k' and
column indices l<l', strict convexity gives

    c_(k-l)+c_(k'-l') < c_(k-l')+c_(k'-l).

Removing every inversion in a permutation strictly decreases its valuation;
the increasing matching is the unique minimum. Row and column scalings
contribute the same total to every permutation. Binary units cannot cancel
this unique minimum. This applies also to every cofactor and augmented
minor used below, whose series indices are nonnegative.
Replacing the lth non-head column by the head
changes its valuation by l(Delta_(m-j)-m), so

    v2(a_(j+l))=l(Delta_(m-j)-m),  0<=l<=n-j.

For every subsequent row k>=m+n-j+1, the augmented determinant gives

    v2(sum_(l=j)^n 2^(ml) a_l f_(k-l)/3^h_l)
       =mj+(n-j)Delta_(m-j)+c_(k-n).                    (B2)

Here f_i=eta_i*2^c_i, with arbitrary rational binary units eta_i.
All minors use these units and their odd denominators; they do not change
the valuations. The maximum tail precision demand is at the first such k because
c is increasing. Formula B1 pays exactly the coordinate integrality and
all remaining coefficient demands. Multiply by 2^beta_j and replace its
rational coordinates by integer representatives modulo 2^E; the odd
denominators are used only as binary units. Keep the head exactly 2^beta_j
and all earlier coordinates zero. This gives actual integer vectors, not
unpaid rational ones. Reverse-order triangular Gram--Schmidt has the stated
lengths. The upper bound below uses this sublattice; the second section
proves equality with the whole lattice.

Put R=2^beta_n w_n. Then

    max_(1<=j<=n) [beta_j+log2 w_j] <= max(0,log2 R).    (B3)

Here is an explicit proof for each branch of B1. The zero branch is the
convex quadratic (m+18)j-alpha*j(m+n-j+17), hence bounded on [0,n] by
its endpoint maximum, which is <=max(0,log2 R). The coordinate-integrality
branch is

    -(alpha-1)j(m+n-j)+(18-17alpha)j
        -(n-j)floor(sqrt(m-j+1)) <= 0.

For the tail branch let x=n-j and t=m-n=r. Its top-minus-j cost is

    (2-alpha)rx+(3/2-alpha)x^2+(73/2-17alpha)x
      +x floor(sqrt(r+x+1))
      +sum_(k=r+1)^(r+x) floor(sqrt(k+1)).              (B4)

Since 0<=x<=2r, 3/2<alpha<5/3, the first two terms together are
at least (5-3alpha)rx>=0. Also 73/2-17alpha>0. Thus B4>=0.
The top tail value is <=log2 R, with equality when beta_n is its tail
branch. This proves B3.

Before the covering argument, the head-one coset is nonempty. Solve the
first n tail coefficients exactly with a_0=1. The same minor comparison
gives v2(a_j)=j floor(sqrt(m+1))>=0. Replace the remaining rational
coordinates modulo 2^E by integers. Every coefficient k>=m+n+1 is
automatically admissible: its least possible evaluated order is already
at least E. Thus this replacement produces an actual binary head-one vector.

Consequently every nonempty binary head-one coset has a representative

    W <= 1+(n/2)max(1,R).                               (B5)

Nearest-plane rounding gives weighted Euclidean distance at most half the
square root of the sum of squared Gram--Schmidt lengths. Cauchy--Schwarz
converts it to the l1 bound in B5. The head coordinate contributes exactly 1.
No ternary condition is inferred from B5.

## Exactness of the binary flag and the lower norm bound

The triangular sublattice above is the whole binary head-zero lattice.
This equality permits a lower bound on the norm of any nonzero vector.

First the coordinate-integrality term in B1 is redundant whenever it is
positive. If Delta_(m-j)<m then s=floor(sqrt(m-j+1))<=j-1 and
B_(m-j+1)<=(m-j+1)(j-1). The tail term minus that integrality term is

    jm-j^2/2+(37/2)j-B_(m-j+1)
       >= m+j^2/2+(33/2)j+1 > 0.

Thus beta_j is max(0,the tail term) in this grammar.

Now let an arbitrary lattice vector have its first nonzero coordinate at
j, and put t=n-j, zeta=m-j. Subtract a_j times the exact head-one kernel
used above. Its remaining t coefficients b_l (l=1,...,t) solve the first
t tail rows with right sides e_s of orders at least E-18(m+s).
By the same unique-minimum minor calculation, the inverse matrix entry
(l,s) has order

    -m(j+l)-c_zeta + (l-s)Delta_zeta,       if s<=l;
    -m(j+l)-c_zeta - (s-l)Delta_(zeta-1),  if s>=l.

The smallest right-side contribution occurs at s=t. Consequently

    v2(b_l)>=E-18(m+t)-m(j+l)-c_zeta
                       -(t-l)Delta_(zeta-1).

Its contribution to the next row k0=m+t+1 has order at least
E-18(m+t)+Delta_zeta, strictly above E-18*k0. The next-row requirement
therefore forces

    v2(a_j)>=E-18*k0-mj-t Delta_zeta-c_(zeta+1),

and hence 2^beta_j divides a_j. The case t=0 is the direct single-column
requirement. Subtracting integer multiples of the constructed triangular
vectors, in increasing j, reduces every lattice vector to zero. This proves
equality of the lattices, including arbitrary binary-unit f coefficients.

Every nonzero lattice vector has weighted Euclidean norm at least the
smallest reverse Gram--Schmidt length, and hence

    log2 W >= min_j(beta_j+log2 w_j)
            >= -(m+n+1)sqrt(m+1).                      (B6)

For the last inequality, before the nonlinear B and square-root correction,
the tail cost is

    [(8-5alpha)r+73/2-17alpha]j+(alpha-3/2)j^2 >= 0.

The removed correction is at most
(n-j)sqrt(m-j+1)+B_(m-j+1)<=(m+n+1)sqrt(m+1).
Both coefficient signs follow from 3^5<2^8 and 3^2>2^3.


The covering bound uses only binary congruences. It supplies no bound for
a ternary affine phase and no coefficient-height estimate for a changed
native source profile. The argument is author-recorded and unreviewed.
