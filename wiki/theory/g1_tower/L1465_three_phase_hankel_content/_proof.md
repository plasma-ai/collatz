---
name: theory/g1_tower/L1465_three_phase_hankel_content/_proof
desc: |
  Sparse backward differences produce the q-power divisor; a formal
  Fourier rank decomposition supplies the cyclotomic divisor.
tags: []
sources: []
created: 2026-10-25T01:12:06Z
updated: 2026-10-25T01:12:06Z
---

# theory/g1_tower/L1465_three_phase_hankel_content/_proof

***

## Polynomial sequence and q-power divisor

The sequence satisfies `w_0=X-1` and

```
w_j=q^(d+ceil(j/3))w_(j-1)-2^j.
```

Extend this recurrence to every integer j over `Z[1/2,q,q^(-1)][X]`.
For j<0 it reads

```
w_j=q^p_j X+sum_(l=j+1)^(-1)2^l q^(p_j-p_l).
```

The discrete convex p_j has minimum `-C_d=-3d(d+1)/2`. On [j,-1]
its maximum is at an endpoint, so `p_j-p_l>=min(0,p_j+d)>=-C_d`.
Hence `ord_q w_j>=-C_d` globally. This backward extension avoids a
boundary exception in the following row operations.

With B the backward shift, define

```
F_k(B)=(1-2q^k B)(1-8q^(3k+1)B^3)(1-8q^(3k+2)B^3),
W_(l,j)=product_(k=0)^(l-1) F_k(B) w_j.
```

Three recurrence steps give `w_j=q^(j+3d)w_(j-3)-u_j`, where

```
u_j=2^j+2^(j-1)q^(d+ceil(j/3))
       +2^(j-2)q^(2d+ceil(j/3)+ceil((j-1)/3)).
```

The three summands have annihilators `1-2B`, `1-8qB^3`, and
`1-8q^2B^3`. Thus `F_0 u=0`. Commuting the shifts past q^j yields

```
W_(l,j)=q^(j+3d) F_(-1)(B) W_(l-1,j-3).
```

The nonzero B-degrees of F_-1 are 0,1,3,4,6,7, with q-orders
0,-1,-2,-3,-3,-4. For l>=1, the minimum of coefficient order minus
(l-1) times degree is `-7l+3`, attained at degree 7. Induction gives

```
ord_q W_(l,j)>=lj-5l^2+(3d+1)l-C_d.
```

Apply row i's operator with `l_i=min(floor(i/7),floor(n/10))`.
Its degree is at most i, so this is a unit lower triangular row change.
In a determinant term, the rearrangement inequality gives
`sum_i l_i(i+pi(i))>=sum_i l_i(n-1)`. This proves Q_n. Its leading
coefficient is

```
integral_0^1 [min(t/7,1/10)-5min(t/7,1/10)^2]dt=23/600.
```

## Cyclotomic multiplicities

Fix a primitive mth root omega. Put `q=omega exp(t)` and H=3m; t is
a local uniformizer. Write `p_j=Q(j)+c_j`, where
`Q(j)=j^2/6+(d+1/2)j` and c_j is 0 on 3Z and 1/3 otherwise.
The homogeneous solution `a_j=q^p_j` satisfies
`a_(j+H)(omega)=epsilon a_j(omega)`, `epsilon=(-1)^(m+1)`.
It has the finite Fourier expression

```
a_j(omega exp(t))=exp(tQ(j)) sum_(lambda^H=epsilon) A_lambda(t)lambda^j.
```

There is also a particular solution
`2^j sum_(r>=0)t^r b_r(j)`, where b_r is an H-periodic
quasi-polynomial of degree at most r. Indeed the coefficient of t^r in
`q^(d+ceil(j/3))` is an H-periodic function times a polynomial in j of
degree at most r. The degree-preserving operator

```
b_j -> b_j-(omega^(d+ceil(j/3))/2)b_(j-1)
```

is invertible on quasi-polynomials of any bounded degree. After H shifts
its leading-degree multiplier is `1-epsilon/2^H`, which is nonzero;
solve descending polynomial degrees. Induction proves the asserted
particular solution. The general w_j is this solution plus `C(t,X)a_j`.

Divide rows and columns by the units `exp(tQ(i))`, `exp(tQ(j))`.
Since `Q(i+j)-Q(i)-Q(j)=ij/3`, the homogeneous matrix has a rank-one
expansion with H copies of each cost 0,1,2,... from `exp(tij/3)`.
For the particular matrix, use phases `2*zeta`, zeta^H=1, and basis
`exp(-tQ(i))(2*zeta)^i i^k`. Pairing basis degrees k,l has coefficient
order at least k+l: the original coefficient at order r has degree at
most r in i+j. Consequently a selected r-by-r minor has order at least
the sum of its row and column indices. Its minimum costs are H copies
of 0,2,4,... . Cauchy–Binet, or a finite truncation followed by the
formal limit, now bounds the determinant by the sum of the n smallest
costs from both lists. No noncancellation is needed for this lower bound.
The number of costs less than k is `3m(k+ceil(k/2))`, giving

```
e_m(n)=sum_(k>=1)[n-3m(k+ceil(k/2))]_+.
```

Every conjugate omega has this multiplicity. Monicity and Gauss's lemma
therefore give divisibility by Phi_m^e_m in Z[q,X]. These factors and q
are pairwise coprime polynomials, so their product divides W_n.

## Cubic degree and integer content

For completeness, `phi_Euler(m)=m sum_(r|m)mu(r)/r` and summation give
`sum_(m<=x)phi_Euler(m)=3x^2/pi^2+O(x log x)`; the coefficient follows
from `sum mu(r)/r^2=1/zeta(2)=6/pi^2`. Summation by parts gives, for
A>=1,

```
sum_m phi_Euler(m)[n-Am]_+ = n^3/(pi^2 A^2)+O(n^2 log(n+1)/A).
```

Sum this with `A=3(k+ceil(k/2))`. The total error is o(n^3), and
the tail of the leading convergent series vanishes. This proves C, also
expressible as

```
C=[pi^2/6+sum_(j>=1)(j-1/3)^(-2)]/(81pi^2).
```

For n=7b, L1464 proves that the specialized determinant is not zero, so
its coefficient gcd is a positive integer. Convex rearrangement bounds
the q-degree of every determinant term by
`N=E_n+d n(n-1)`. Thus `2^N W_n(3/2,-3^d M)` is integral. If a
monic polynomial factor f of degree fdeg divides W_n, then
`2^fdeg f(3/2)` divides every coefficient of this integral specialization:
apply the complementary clearing power to the integer polynomial quotient.
Therefore q-power and cyclotomic divisors contribute the full product
`3^Q_n product_m Phi_m(3,2)^e_m(n)`, with all multiplicities retained.
Each cyclotomic value is odd. The product formula gives uniformly
`log Phi_m(3,2)=phi_Euler(m)log3+O(1)`, since
`sum_(r>=1)|log(1-(2/3)^r)|` converges. The error weighted by e_m is
`O(n^2 log n)`. This proves the claimed odd-content lower rate.

## Exact finite factors and additional arithmetic content

For d=1, the full generic coefficient gcds in the statement are
recomputed by n+1 univariate evaluations at X=0,...,n. Since the
X-degree is at most n, interpolation over Q[q] proves that their gcd is
the gcd of all X coefficients, up to rational scale. Bareiss divisions
are checked exactly. Two sample evaluations alone would not suffice.

After specializing q=3/2, X=-3M and using A_n's full normalization,
the odd coefficient content has additional factors over the homogenized
generic gcd of 3 at n=7, 3^4*5 at n=14, and 3^4*5^6 at n=21.
These exact tests forbid identifying generic polynomial content with all
integer content. They imply no cofinal surplus rate. Replacing the offset
sign or substituting another odd multiplier preserves the algebraic
divisibility statement; the real-height comparison remains separate.
