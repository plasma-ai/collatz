---
name: theory/g1_tower/L3303_mixed_grid_confluent_content/_proof
desc: |
  At a root of unity, homogeneous columns have m phases and the
  particular solution has hm row phases but only m column phases.
tags: []
sources: []
created: 2026-10-27T14:35:00Z
updated: 2026-10-27T14:35:00Z
---

# theory/g1_tower/L3303_mixed_grid_confluent_content/_proof

***

All local series below are formal series in t over a characteristic-zero
field containing the indicated roots of unity. Work coefficientwise in X.
The proof supplies lower multiplicities; cancellation can increase them.

## A local particular solution

Fix a primitive mth root omega, write q=omega exp(t), and put H=hm.
The recurrence is

    w_j=q^(d+ceil(j/h)) w_(j-1)-eta 2^j.

There is a particular solution 2^j b(j,t), where

    b(j,t)=sum_(r>=0) t^r b_r(j)

and b_r is an H-periodic quasi-polynomial of degree at most r. Here
quasi-polynomial means polynomial on each residue class modulo H.
Indeed the operator at t=0 on b is

    L b(j)=b(j)-(omega^(d+ceil(j/h))/2)b(j-1).

It preserves quasi-polynomials of any bounded degree. The product of
its shift multipliers over H consecutive indices is 2^(-H) epsilon,
where epsilon is a root of unity independent of the starting index:
moving the interval one place changes the exponent by m. On the
highest polynomial degree the H-step equation has multiplier
1-2^(-H)epsilon, which is nonzero. Solving the residue classes and
then descending polynomial degrees makes L invertible on each such
finite-dimensional space.

At order t^r the remaining recurrence terms have degree at most r:
the exponent d+ceil(j/h) is degree one on each residue class, and
the lower b_s have degree at most s. Induction proves the assertion.
It holds on all integer indices, although the determinant needs only
nonnegative ones. The general solution is

    w_j=2^j b(j,t)+C(t,X)q^p_j,

with C a formal series affine in X, obtained from w_0=X-eta.

## The two sets of local costs

The phase identity

    p_(a+i+hj)=p_(a+i)+p_(hj)+(a+i)j

holds exactly. Divide row i by the unit q^p_(a+i) and column j by
the unit q^(p_(hj)+aj). The homogeneous matrix becomes
C(t,X) omega^(ij) exp(tij). Expanding the exponential and separating
j modulo m gives m rank-one terms of each cost

    0,1,2,3,... .                                      (1)

Their entries are formal series times t^k at cost k. A common factor
C can raise orders and causes no problem for a lower bound.

Expand each b_r in Fourier phases of period H and in ordinary powers
of its argument. A term t^r zeta^(a+i+hj)(a+i+hj)^l, l<=r,
splits into row degree u and column degree v with u+v=l. There are H
row phases zeta but only m distinct column phases zeta^h. The row
and column unit factors divided out above may be included in these
bases without changing orders. The coefficient matrix between a row
basis vector of degree u and a column basis vector of degree v
therefore has order at least u+v.

For an s by s minor of this coefficient matrix, selecting distinct
row and column indices costs at least

    sum_(j=0)^(s-1) floor(j/(hm))
      +sum_(j=0)^(s-1) floor(j/m).                      (2)

The phase coupling may forbid some selections; ignoring it only
lowers this bound. The successive costs in (2) are m copies of

    l+floor(l/h),  l=0,1,2,... .                       (3)

For clarity, combine the homogeneous and particular factorizations
in one product of a row-basis matrix, a block diagonal coefficient
matrix, and a column-basis matrix. The first coefficient block is
diagonal with costs (1); the second has the minor bound (2).
Cauchy--Binet and expansion over the two blocks show that an n by n
determinant has order at least the sum of the n smallest costs from
(1) and (3), each repeated m times. All basis minors are integral in
t. Modulo any fixed power of t only finitely many basis vectors can
contribute, so this use of formal infinite expansions is legitimate.

Among l+floor(l/h), exactly k-floor(k/(h+1)) costs are strictly less
than k: this list consists of the nonnegative integers except those
congruent to h modulo h+1. Including (1), the number of costs below
k is m(2k-floor(k/(h+1))). The layer-count formula for the sum of the
n smallest nonnegative integer costs now gives precisely e_(m,h)(n).

Thus the order at every primitive mth root is at least e_(m,h)(n).
The local parameter t differs from q-omega by a unit. Conjugating
omega and using monicity and Gauss's lemma gives divisibility by
Phi_m(q)^e_(m,h)(n) in Z[q,X]. The distinct cyclotomic polynomials
are coprime, so their full product divides Z.

## Degree and specialization

Put A_k=2k-floor(k/(h+1)). Interchanging finite sums gives the degree

    sum_(k>=1) sum_(m>=1) phi_Euler(m)[n-A_k m]_+.

For every fixed positive integer A, the summatory totient estimate
sum_(m<=x)phi_Euler(m)=3x^2/pi^2+O(x log(x+1)) and partial summation
give

    n^(-3) sum_m phi_Euler(m)[n-Am]_+ -> 1/(pi^2 A^2).

The summatory estimate follows by inserting
phi_Euler(m)=m sum_(r|m)mu(r)/r and
sum_r mu(r)/r^2=6/pi^2. The elementary bound phi_Euler(m)<=m
dominates the displayed normalized sum by a constant times A^(-2),
uniformly in n. Since A_k>=k, dominated convergence proves the stated
C_h formula.

Every coefficient of w_j has q-degree at most p_j. Convexity of p
and pairwise rearrangement give

    degree_q Z <= E=sum_(i<n)p_(a+(h+1)i).

The leading X coefficient is a monomial times the Vandermonde on
1,q,...,q^(n-1), so Z is nonzero. If the monic cyclotomic product is
f(q) of degree b, write Z=fG with G in Z[q,X] and degree_q G<=E-b.
Then

    2^E Z(c/2,-c^d M)
       =[2^b f(c/2)] [2^(E-b)G(c/2,-c^d M)]

is a product of integer polynomials. Its first factor is exactly the
claimed product of homogeneous cyclotomic values. Every such value
is odd when c is odd.

For fixed c>=3, the cyclotomic product identity gives uniformly in m

    log Phi_m(c,2)=phi_Euler(m)log c+O_c(1).

Indeed the error is bounded by the convergent sum over all positive r
of |log(1-(2/c)^r)|. Also sum_m e_(m,h)(n)=O_h(n^2 log(n+1)),
by summing [n-A_k m]_+ first over m. Multiplying the uniform error
by these exponents is o(n^3). The logarithmic specialization
asymptotic follows from the degree asymptotic.

No upper content estimate or nonvanishing at a compatible integer
bank was used. The proof is unchanged by eta or by replacing c=3
with c=5; the required ordinary-height comparison is separate.
