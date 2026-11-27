---
name: theory/g1_tower/L3476_valuation_clock_price_obstruction/_proof
desc: A common Vandermonde divisor gives the exact leading covolume, while an explicit Gaussian polynomial lies far below the proposed bad-class threshold.
tags: []
sources: []
created: 2026-10-28T01:30:00Z
updated: 2026-10-28T01:30:00Z
---

# theory/g1_tower/L3476_valuation_clock_price_obstruction/_proof

***

This is a negative control at author standing, not an actual binary tape. It
preserves BOTH valuation clocks of the actual zero tape and all its paid
coordinate weights, so it tests precisely the operation of forgetting the
numerator units. It does not refute (S) for the actual symbol, nor the weaker
goal of finding a short good-class vector by some other argument.

Replace the actual h_k by

    h*_k=2^(18k^2+k)/3^(29 binom(k,2)+32k+2)
        =(1/9) q^binom(k,2) z_*^k,
    q=2^36/3^29, z_*=2^19/3^32.

Thus v2(h*)=v2(h) and v3(h*)=v3(h) for every k on the zero tape. Keep m=4n,
c_j=36s_j+19j+21 floor(j/2),
s_j=4nj+floor((j-1)^2/4)-j(j+1)/2, b(k)=29 binom(k,2)+32k+2, and
W_j=2^c_j3^b(m-1-j). Let Lambda* be the saturated contact kernel and
M*=covol_2(diag(W)Lambda*)^(1/(n+1)). The prescribed class and its two-adic
guard are unchanged, as are all coordinate projection ideals at two and three, by the
[[theory/g1_tower/L3476_valuation_clock_price_obstruction/_projection|strict-convexity projection formula]].
The contact kernel means sum_j W_j h*_(m+r-j)u_j=0, 0<=r<n.

## Exact leading covolume

The real, two-local and three-local terms in the paid-minor formula have the
same cubic leading coefficient as in the actual volume estimate:

    [72+(1189/6)log2(3)] n^3+O(n^2).

Here this is an equality before including primes >=5. At two the normalized
odd-column minor is a unit. At three the strictly convex denominator clock
gives a unique minimizing determinant permutation and a unique minimizing
column set. At infinity the consecutive largest n columns have a Gaussian
Vandermonde determinant: relative to the maximal diagonal product its
additional factor is prod_(d=1)^(n-1)(1-q^d)^(n-d), whose logarithm is O(n).
The usual determinant upper bound differs only by O(n log n). These facts
give both sides of the claimed leading equality.

The common factor at primes >=5 can also be computed exactly. After row and
column factors that are units at those primes, each n-minor is
det[(q^r)^(j_s)] for a strictly increasing column set (j_s). As a polynomial
in variables x_0,...,x_(n-1), det[x_r^(j_s)] is alternating. It is divisible
over Z[x_0,...,x_(n-1)] by prod_(r<s)(x_s-x_r): first divide by each monic
linear factor, using equality on the corresponding diagonal, and then use
that the distinct irreducible factors are relatively prime. Its quotient
therefore remains integral after setting x_r=q^r at every prime >=5.
The consecutive column set 0,...,n-1 has quotient one. Hence the common
factor is exactly, up to two and three units,

    V_n=prod_(d=1)^(n-1)(3^(29d)-2^(36d))^(n-d).

Every displayed factor is coprime to six. Moreover

    log2 V_n=(29/6)log2(3)n^3+O(n),

because sum d(n-d)=n(n^2-1)/6 and sum (n-d)log(1-q^d)=O(n).
The primitive-minor formula divides by this common factor. Consequently

    log2 M*=[72+(580/3)log2(3)]n^2+O(n).          (8)

This calculation is precisely where an estimate that discards all other
prime factors need not reflect the actual shape of a lattice.

## Explicit bad vector

Let [n choose j]_q be the polynomial defined by

    prod_(r=0)^(n-1)(1+q^r X)
       =sum_(j=0)^n q^binom(j,2)[n choose j]_q X^j.

Its integer coefficients, constant coefficient one and leading coefficient
one follow by the product recurrence. Put l=n-1 and

    Q*(Y)=Y^l sum_(j=0)^n (-z_* q^(3n))^j [n choose j]_q Y^j.

For k=m,...,m+n-1, the contact coefficient divided by h*_(k-l) becomes
the product prod_(r=0)^(n-1)(1-q^(m-l+r-(k-l))), which has a zero factor.
This proves the contact identities directly. The degree is 2n-1, so its
last coordinate is zero and belongs to the bad class.

The exact coefficient valuations, before clearing, are

    v2(Q*_(l+j))=(108n+19)j,
    v3(Q*_(l+j))=-(116n+32)j+29j^2.

The two assertions use the unique constant, respectively leading, term of
the Gaussian binomial. The largest deficits against the actual W_(l+j) are

    A_n=4(n-1)(36n+1),
    B_n=145n^2+67n+2.

For the second, maximize b(3n-j)+(116n+32)j-29j^2 at j=n. For the first,
write c_i=144ni-9i^2-(13/2)i-(3/2)(i mod 2); the maximum is attained at
i=2n-2 and 2n-1. It follows that Q=2^A_n3^B_n Q* has Q_j/W_j integral.
Thus it is an actual integer vector of Lambda*, not merely a compatible
valuation pattern.

The product quotient
prod_(i=1)^j (1-q^(n-j+i))/(1-q^i) satisfies the same recurrence and
initial values as [n choose j]_q, so it equals that polynomial.
Since 0<q<1, the Gaussian binomials are uniformly bounded by
prod_(r>=1)(1-q^r)^(-1), a finite number. The factor z_*q^(3n) tends to zero,
so sum_j |Q*_j| is bounded independently of n (and is at least one).
Accordingly its exact paid lattice norm satisfies

    log2 N(Q)=[144+145log2(3)]n^2+O(n).           (9)

Subtracting (9) from (8) gives

    log2 M*-log2 N(Q)
      =[(145/3)log2(3)-72]n^2+O(n).

The quadratic coefficient is positive: 3^2>2^3 gives a lower bound 1/2.
Thus for EVERY sufficiently large n,

    Q is in the bad class, and N(Q)<M* 2^(-26n).

So the cofinal lower hypothesis (S), with its actual quantifiers, is false
in this same-clock model. It cannot follow solely from those clocks,
convexity, the parity minor and their projection ideals. The actual numerator
units, some other exact arithmetic input, or a sufficient condition different
from (S) must enter a successful repair.

The explicit vector was checked at n=8,10 by exact integer kernel membership,
divisibility by every W_j, and the squared-Gram inequality

    N(Q)^(2(n+1)) 2^(52n(n+1)) < det(B B^t),

where B is an exact weighted integer basis. LLL is used only to obtain a
manageable basis for that determinant; the countervector is the displayed
Gaussian polynomial. No floating logarithm is used to certify the inequality.

## Scope of the obstruction

The actual zero tape has numerator units
3^(14k+2)-2^(21k+3). Removing them is not a transformation of one
positive integer orbit. This countermodel refutes exactly a deduction of
(S) from the retained clocks, parity minor and projection ideals alone.
It does not refute (S) for the actual source, prove capture there, or
refute any direct upper bound for a good-class representative. Constant-bank
cycles and Delta(s)=9(s-7)/4096 are unaffected.
