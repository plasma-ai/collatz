---
name: theory/g2_divergence/L799_minor_content_height_separation/_proof
desc: |
  Mathematical reduction of the literal sign input to actual jump
  qualification, common-minor content and a full integral kernel span.
  The finite arithmetic obligations are checked by the adjacent evidence.
tags: []
sources: []
created: 2026-10-20T20:15:55Z
updated: 2026-10-20T20:15:55Z
---

# theory/g2_divergence/L799_minor_content_height_separation/_proof

***

The input is the literal word in
[evidence/assets/signs.txt](evidence/assets/signs.txt), with `+` and `-`
interpreted as 1 and -1. Its indices are 0 through 3r, where r=12288.
The computational assertions in this proof are obligations of the
full [evidence/main.py](evidence/main.py) run. A reduced run does not
check the integer height assertions.

## Actual jump and the two window ranks

Put s_j=g_(j+2)=a_(j+2)-a_(j+1), starting at j=0, and work over F_5.
The evidence certifies that the three Hankel matrices

```text
H_(r-1)=(s_(i+j))_(0<=i,j<r-1),
H_r=(s_(i+j))_(0<=i,j<r),
K_r=(a_(1+i+j))_(0<=i,j<r)
```

are nonsingular. It uses the polynomial certificates below, independently
of the principal-subresultant routine used for the large integer
cofactors.

For a word s_0,...,s_(N-1), the order-L recurrence system has rows

```text
sum_(k=1)^L q_k s_(j-k)=-s_j,  L<=j<N.
```

Nonsingularity of H_(r-1) and H_r gives the following coefficient
and augmented ranks, by reversing columns and taking the displayed
Hankel submatrices:

| N | L | coefficient rank | augmented rank |
| --- | --- | --- | --- |
| 2r-2 | r-1 | r-1 | r-1 |
| 2r-2 | r-2 | r-2 | r-1 |
| 2r-1 | r | r-1 | r-1 |
| 2r-1 | r-1 | r-1 | r |

For the second row, the first r-1 rows of the augmented matrix,
after column reversal and a harmless sign change, are H_(r-1).
For the last row the augmented matrix is H_r, with the same
operations. The other coefficient rank assertions follow from
H_(r-1) as a square submatrix. A recurrence of smaller order
would extend by zero coefficients to the tested smaller order.
Thus these ranks prove

```text
L_g(24574)=12287, L_g(24575)=12288,
N_1=24574, ceil((N_1+1)/2)=12288.
```

This is the actual complexity convention starting at g_2.

For M[i,k]=a_(2r+1+i-k), choose pivot columns
I={r+1,...,2r}. The resulting matrix B has entries
B[i,j]=a_(r+i-j). Its transpose is K_r with its rows
reversed. Hence rank M=r over F_5. For the augmented matrix
[M;ones], choose columns r,...,2r and subtract each next
column from the preceding column. Its first r columns now
have zero last entry and entries g_(r+1+i-j) above it.
Reversing these columns gives H_r. The last column has last
entry one, so this augmented minor is nonsingular. Therefore
rank [M;ones]=r+1 over the same prime.

## Complete signed agreement condition

At each lag k and sign sigma, a bitset marks all starts i with
a_(i+k)=sigma a_i. Repeated intersections with its shifts mark
all starts of signed agreements of each length R. For a fixed
k and R the expression 1750R-231(i+k) is largest at the
earliest start, so retaining that start loses no candidate
maximum. Both signs, all 1<=k<3r, and all nonempty lengths
are scanned. A separate count counts the starts of maximal
runs; small controls compare both quantities with direct
interval enumeration.

The literal input has 339752633 maximal signed runs, longest
length 28, and

```text
max(1750R-231(i+k))=11494,
(i,k,R,sigma)=(3,23,10,-1).
```

The exact integer inequality 243^250>2^1981 proves
beta=log_2(243/128)>231/250. Consequently

```text
E_r < 11494/250 < 12288/10,
```

where the final comparison is 11494<307200.
This covers all signed interval agreements in [1,3r].

## Exact normalized cofactors

Let n=r-1 and let T be the n by n+1 Hankel matrix
T[i,j]=a_(1+i+j). Define

```text
w_j=(-1)^(r-1-j) det(T with column j deleted)/2^(r-2).
```

Every n by n sign determinant is divisible by 2^(n-1):
subtract its first row from every other row. Thus w is an
integer row. Cofactor expansion gives Tw^t=0. Since r is
divisible by four, the row reversal relating B^t and K_r
has positive determinant. Expansion along the last row of
K_r gives

```text
wB=2Delta e_0^t,  Delta=det B/2^(r-1).                 (1)
```

The evidence reconstructs precisely these cofactors, not a
null vector with an unspecified scale. For an odd prime p,
write S(X)=sum_(j=0)^(2n-1) a_(1+j)X^j and
C=det(a_(1+i+j))_(0<=i,j<n). When C is nonzero modulo p,
there is a unique Q with Q(0)=1, degree at most n, and

```text
[Q S]_j=0 for n<=j<2n.
```

The coefficients of Q in reverse order, multiplied by
C/2^(n-1), are w modulo p. This follows by solving the
first n cofactor relations with last coordinate
C/2^(n-1). The code verifies the order identities after
the Euclidean computation of Q.

For clarity, C is evaluated by the principal subresultant
of X^(2n-1) and
sum_(j=0)^(2n-2) a_(1+j)X^(2n-2-j), of index n-1.
Its value multiplied by (-1)^(n(n-1)/2) is C.
Indeed the rows coming from the monomial eliminate single
columns in its Sylvester minor; the remaining block is
the Hankel matrix with one row order reversed. Polynomial
pseudo-division evaluates that minor by fraction-free
elimination. The implementation retains the leading
coefficient factors at degree drops; it does not replace
this scalar with a monic Euclidean remainder. Small dense
determinants, including singular inputs and degree drops,
check this normalization independently.

Hadamard's inequality gives

```text
|w_j| <= sqrt(n^n)/2^(n-1).
```

The full checker uses distinct verified primes near 2^61
until their product exceeds twice the integer part of
this bound. Centered Chinese remainders then determine
every w_j uniquely. No stored cofactor array or success
summary is an input to this reconstruction.

Let F(X)=sum_(j=0)^(3r) a_j X^j and
C(X)=F(X) sum_(i=0)^(r-1) w_i X^(r-1-i).
The evidence checks the exact integer identities

```text
C_j=0 for r<=j<=2r-2,
C_(2r-1)=2Delta != 0,
w m_k=C_(3r-k) for 0<=k<=r.
```

The last equality is the coefficient formula itself.
The parity and content divisions below are checked for
every free column.

## Common content and the integral spanning construction

Normalize M by retaining its first row and replacing each
other row by half its difference from the first, obtaining
the integral matrix A. Write B_A=A_I. Its determinant is
Delta. Let

```text
v_0=(sum_i w_i/2,w_1,...,w_(r-1)),
h=gcd(v_0's coordinates), v=v_0/h, delta=Delta/h,
d=|delta|, phi_k=(w m_k)/(2h).
```

The checker verifies the even sum, h>0, h|Delta,
the integrality of every phi_k, and a free column j_0
with gcd(phi_(j_0),d)=1. Equation (1) becomes
v B_A=delta e_0^t. These are exactly the hypotheses of
[[theory/g2_divergence/L784_cyclic_congruence_kernel_span/_index|L784]].

In particular, if g_A is the gcd of all maximal minors of A,
then g_A divides h. If g and D are respectively the gcd and
largest absolute maximal minor of M, row normalization gives

```text
D/g=D_A/g_A >= |Delta|/h=d.                            (2)
```

No gcd over a sample is substituted for g. The unit
phi_(j_0) certifies the upper divisibility g_A|h using
the pivot and one replacement minor.

For each other free column k put
t_k=phi_k/phi_(j_0) modulo d. The lattice

```text
K_k={(x,y) in Z^2: x+t_k y=0 modulo d}
```

has basis (d,0),(-t_k,1). The checker reduces this
two-dimensional basis, then checks both congruences and
the absolute determinant d. Thus the proposed pairs
are independent and generate K_k, irrespective of
the reduction algorithm's quality.

Each pair gives the vector whose free coordinates are
hx,hy at j_0,k and whose pivot coordinates are

```text
-h B_A^(-1)(x A_(j_0)+y A_k).
```

L784 proves these are integral kernel vectors. The
two pairs for each k span the corresponding free
coordinate plane; all r such planes span Q^(r+1).
The resulting 2r vectors therefore span all ker_Q M.
This supplies every integral kernel identity through
an exact lifting proof and checked congruences, without
materializing 2r long vectors of large integers.

Let T_0 be the largest pair coordinate in absolute value,
and S_0 the largest pair 1-norm. The three decisive
integer comparisons are

```text
d > 2^(5r),
(h T_0)^2 <= 2^(9r),
S_0^2 r^r <= d^2 2^(11r-2).                            (3)
```

The first and (2) refute the all-level common-minor
estimate. The last two and L784, using the sign
Hadamard bound, give height at most 2^((9/2)r)
for every vector in the full spanning family.

These are finite conclusions at this single actual
jump. They assert neither an optimal height nor an
asymptotic obstruction. In particular they do not
refute an unspecified eventual common-content
estimate or an unbounded-level selector.

## Independent finite-field rank certificate

Here is the algebra behind the nonsingularity checker,
which does not use a subresultant value. For
H=(s_(i+j))_(0<=i,j<n), put
S=sum_(j=0)^(2n-2)s_j X^j and N=2n-1.
The Euclidean algorithm proposes two pairs (Q_i,P_i).
The checker verifies

```text
Q_i S-P_i=0 modulo X^N for i=0,1,
Q_0 P_1-Q_1 P_0=c X^N, c!=0,
deg P_0=n-1, deg Q_0<=n-1,
deg P_1<=n-2, deg Q_1=n.
```

They form a basis of the polynomial module
{(Q,P):QS-P=0 modulo X^N}. To see this without
assuming an order-basis theorem, solve for the two
coefficients by the two by two adjugate formula.
Both numerators are divisible by X^N because all
three pairs satisfy the order condition, and c
is invertible.

Use the shifted degree max(deg Q-1,deg P). The two
basis columns have shifted degree n-1 and leading
positions respectively P and Q. Their leading
terms cannot cancel in any polynomial linear
combination. Every nonzero module element
therefore has shifted degree at least n-1.

A null vector x of H would give
Q=sum_(j=0)^(n-1)x_j X^(n-1-j), with
[QS]_(n-1),...,[QS]_(2n-2) all zero. Taking P
to be QS modulo X^N gives a nonzero module
element with deg Q<=n-1,deg P<=n-2, of shifted
degree at most n-2. This contradiction proves
H nonsingular. The finite controls also require
this certificate to reject singular matrices.
