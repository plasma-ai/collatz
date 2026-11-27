---
name: theory/models_computation/burst_compression/L9955_cramer_primary_projection_and_edge/_proof
title: "Proof: Primary projection and an unbalanced edge direction"
desc: "The exact argument, its arithmetic costs and its stated scope."
tags: []
sources: []
created: 2026-10-28T20:00:00Z
updated: 2026-10-28T20:00:00Z
---

# Proof: Primary projection and an unbalanced edge direction

***

## Binary normalization

Let n>=2, M=8n, C_j=sum_(a<j) epsilon_a for a binary word, and

\[
 \Phi(h)=h(h-1)/2+C_{M+h}-C_M,\quad
 T_{i,k}(Y)=Y^{\Phi(i-k)},\quad
 A_{i,k}=8^{\Phi(i-k)}9^{e_i-\Phi(i-k)},
 \qquad e_i=\max_{0\le k\le2n}\Phi(i-k).
\]

Rows are i=1,...,n and columns k=0,...,2n. The local bits are those
at absolute indices 6n+1,...,9n-1. The normalized exponent is nonnegative,
and e_max<=2n^2-n. The shifted origin block is
J={1-b0,...,n-b0}, where b0=max{h in {0,1}:Phi(h)=0}.
L9950 proves T_J(0) is upper triangular with diagonal one. In particular
det A_J is odd and nonzero, and H_A=max A_(i,k)=9^e_max.

## Primary factorization

Projection on Jc identifies the integer kernel with S. Multiplication
by a positive integer d annihilates Z^r/S precisely when every entry
of dG is integral. Its exponent is therefore the stated lcm e.
In the finite quotient, the image of m Z^r is its {2,3}-primary part.
Its preimage is S+m Z^r=S[1/6] intersect Z^r. Multiplication by
2^a3^b kills this part, proving 2^a3^b S6 is contained in S.

Choose r independent s in L at its last infinity minimum and lift by
(-G 2^a3^b s,2^a3^b s). These are integral independent kernel rows.
Each dependent coordinate is bounded by r max(1,max|G_ij|) times the
free infinity norm. This proves the factorization inequality without
requiring L=S6 or dividing by its index.

For example S=15Z gives S6=5Z, whereas S+3Z=3Z retains the ternary
condition. Interchanging these two components would invalidate the lift.
For cofinal use, all factors must be bounded on the same unbounded set
of orders of the same word; separate even-order and odd-order estimates
need not have any common orders.

## Ternary exchange price

The second difference of Phi belongs to {0,1,2}, so Phi is convex.
For every column set K, the decreasing assignment maximizes the sum
of exponents; call its weight mm(K). Every term of det A_K has ternary
valuation at least 2(sum e_i-mm(K)). Thus c_J as defined is nonnegative.
For a Cramer entry from replacing column j by k,

\[
 -v_3(G_{j,k})\le2(\operatorname{mm}(J-j+k)-\operatorname{mm}(J))+c_J.
\]

Rematch the row assigned to k back to j. Since every exponent is
nonnegative and at most its row maximum, the difference of maxima is
at most e_max. Taking the maximum denominator exponent, including zero,
gives b<=2e_max+c_J. This retains all leading cancellation.

## Integral projected lifting

Write delta=det T_J and N=adj(T_J)T_Jc. If P in Z[Y]^r satisfies
delta dividing NP over Q[Y], its dependent lift -NP/delta is both a
rational polynomial and an integral formal power series, since delta(0)=1.
It is therefore an integral polynomial. This proves the integral module
equality. If deg P<=D, then 9^D P(8/9) belongs to S6: its dependent
rational coordinates have only powers of three in their denominators.
The primary price in the factorization still must be paid.

A valid explicit dependent-degree cap is

\[
 D+e_{\max}+\operatorname{mm}(J)-\deg\delta.
\]

Indeed every Cramer numerator degree is at most mm(J)+e_max by the
same rematching argument. An alternative is to impose the exact
remainder equations NP mod delta=0 on free coefficients, which needs
no truncation of the dependent coordinates.

## Exact edge calculation

For the pure ramp, the Gaussian polynomial kernel rows have a triangular
free-coordinate block with diagonal +/-1. Equivalently the q-binomial
identity gives integral lifts of every free polynomial vector. For the
edge word only entry (i,k)=(1,2n) changes from the pure ramp, by
Y^(K-1)(1-Y), K=n(2n-1). Lagrange interpolation at
Y^(-1),...,Y^(-n) gives

\[
 (T_{0,J}^{-1}e_1)_k=
 \frac{(-1)^kY^k{n-1\brack k}_Y}{\prod_{j=1}^{n-1}(1-Y^j)},
 \qquad 0\le k<n.
\]

One can verify this identity by substitution in the Vandermonde system
obtained by factoring Y^(i(i-1)/2) and Y^(k(k+1)/2) from its rows
and columns. The edge correction in dependent coordinate k is, up to
the overall lift sign,

\[
 \frac{(-1)^kY^{K-1+k}{n-1\brack k}_Y P_{2n}}{f_n(Y)}.
\]

At k=0 its numerator apart from P_(2n) is a power of Y, coprime to
f_n. Hence lifting is polynomial exactly when f_n divides P_(2n).
Since f_n has constant term one and is primitive, the same description
holds over Z, proving both polynomial module identities.

At 8/9, the numerator of f_n is m_n, prime to six. Coordinate zero
of the correction has numerator a unit at every prime >=5. The
other correction numerators are integral at those primes, so the only
prime-to-six condition is m_n dividing the last free coordinate.
Thus S6=Z^n direct-sum m_n Z exactly. Every independent r-row family
has one nonzero last coordinate, of size at least m_n; the diagonal
basis attains it. This proves the last minimum and the minimal-degree
profile, including the empty-product case n=2.

Furthermore

\[
 \log_2m_n=(n(n-1)/2-1)\log_2 9+O(1).
\]

The error is bounded because the product of 1-(8/9)^j converges to
a positive number. The average log index is only O(n). Thus a
subquadratic discrepancy between the last minimum and the average
log index is false within the actual binary exponent law. The height
of f_n itself is at most 2^(n-2), so this obstruction does not make
the edge family unaffordable.

A single infinite word with ones only at 6*2^j+1 has these edge
windows at n=2^j. This does not refute an existential cofinal supplier,
which may choose other orders of that same word. No ordinary positive
source realizing this word is asserted.
