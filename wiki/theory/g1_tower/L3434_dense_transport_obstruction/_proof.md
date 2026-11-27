---
name: theory/g1_tower/L3434_dense_transport_obstruction/_proof
desc: |
  Two exact resonance calculations give a uniform bound for the entire
  finite-prefix transport family on sufficiently dense bit supports.
tags: []
sources: []
created: 2026-10-26T16:50:00Z
updated: 2026-10-26T16:50:00Z
---

# theory/g1_tower/L3434_dense_transport_obstruction/_proof

***

Put h=2/3, q=h^4, z=2^10/3^9, alpha=log_2(3),
T_j^0=2j^2+8j, U_j^0=2j^2+7j, and
c_j=2^T_j^0/3^U_j^0. All series values in approximation errors
are dyadic values.

## The affine pair and exact transport

Use the Gaussian polynomials from
[[theory/g1_tower/L3433_sparse_bit_bank_irrationality/_proof|L3433]]:

    Q(x)=sum_(j=0..n)(-1)^j q^((m-1)j)G_(n,j)(q)x^j,
    P(x)=[Q(x)f_q(x)]_(degree<m),   m>=n+1, n>=1.

Let

    J=2(m^2+n^2-m+n)+5(m-1),
    E=2m^2+4mn+8m+6n,   t=m-n.

The quantities a*=3^J P(z), b*=3^J Q(z) are odd integers,
v3(a*)=0 and v3(b*)=U_(t-1)^0. Their common divisor g is prime
to 6. Write a=a*/g, b=b*/g; these are the primitive affine pair.

For consecutive support elements p<p', put k=B_p and retain the
bits through p. The exact truncated bank and its correction are

    f_trunc=h^k f_0+r,
    r=sum_(j<p)(h^B_j-h^k)c_j,
    v3(r)=-U_(p-1)^0-k.

The error after the next changed bit starts with
-h^k c_(p')/3. Every later term has valuation at least
T_(p'+1)^0+k.

Let lambda be the least nonnegative integer such that

    A=3^lambda(h^k a+b r),   B=3^lambda b

are integers. We first prove that this pair is already primitive and
that lambda is exact, including p=t.

## Exact ternary normalization

When p differs from t, the two summands of h^k a+b r have distinct
ternary valuations. Thus

    lambda=k                         if p<t,
    lambda=k+U_(p-1)^0-U_(t-1)^0     if p>t.

For p=t put C=sum_(j<p)c_j. The last column in the expansion of
P(z)-Q(z)C cancels completely. The remaining terms have the form

    Q_j(z) c_r,  0<=j<n,  p<=r<=m-1-j,

where Q_j(z)=(-1)^j q^((m-1)j)G_(n,j)(q)z^j. For fixed j the
largest denominator occurs at r=m-1-j. Its exponent of 3 is

    2(m-1)^2+7(m-1)+(4n+2)j-2j^2.

This is strictly increasing for j=0,...,n. The difference between
its values at n and n-1 is 4. Its largest remaining term, including
the highest monomial of the Gaussian polynomial, is unique. Hence

    v3(a-b C)=4.

On the other hand C_b=sum_(j<p)h^B_j c_j has ternary valuation
-U_(p-1)^0-(k-1), since the last retained support element is p.
Writing

    h^k a+b r=h^k(a-b C)+b C_b

gives summand valuations 4-k and 1-k. They are distinct, so

    lambda=k-1                       if p=t.

In every case v3(h^k a+b r)<=0. The least clearing leaves A
prime to 3, including when lambda=0. Also B is odd. If a prime
other than 2 or 3 divided both A and B, it would divide b and then
a, since r has only a power of 3 in its denominator and h^k has
only 2 and 3 as prime factors. This contradicts gcd(a,b)=1.
Therefore (A,B) is primitive, and

    v3(B)>=U_(p-1)^0+k-1.                         (1)

In particular the smaller clearing exponent at p=t cannot be
replaced by an arbitrarily large primitive-content saving.

## Exact dyadic resonance

If E differs from T_(p')^0, the two errors have different valuations:

    v2(B f_b-A)=k+min(E,T_(p')^0).

Suppose E=T_(p')^0. Put M=m+n and r_0=M-p'. The equality is
equivalent to

    r_0(M+p'+4)=n(n+1).

It implies r_0>0. Since M+p'+4 and r_0 have the same parity,
and n(n+1) is even, r_0 is even.

The first Gaussian remainder term is

    c_M product_(j=1..n)(1-q^(-j)).

The next remainder term has 4m+10 more dyadic factors. Moreover
Q(z)=1 modulo 2^(4m+6). After dividing the sum of the two first
error terms by 2^E and an odd rational unit, its residue modulo 8
is therefore that of

    (-1)^n 3^(r_0+1) product_(j=1..n)(1-q^j)-Q(z).

Indeed U_(p')^0-U_M^0+2n(n+1)=r_0. Each factor in the product
is 1 modulo 16, and r_0+1 is odd, so this expression is

    2 modulo 8 if n is even,
    4 modulo 8 if n is odd.

Later Gaussian terms and later bit-change terms have strictly higher
valuation than these two possible bonuses. The factors 3^lambda and
g do not affect the dyadic valuation, while h^k adds exactly k.
Consequently

    v2(B f_b-A)=E+k+1+(n mod 2)                   (2)

in every resonant case. In particular the error is nonzero, and all
cases together give

    v2(B f_b-A)<=T_(p')^0+k+2.                   (3)

## Uniform obstruction for small support-gap ratios

Since B is a nonzero integer, (1) implies

    log_2(max(|A|,|B|))>=alpha(U_(p-1)^0+k-1).

Subtracting this from (3) proves the stated margin bound.
If eventually p'/p<=c<sqrt(alpha), its right side is at most

    2(c^2-alpha)p^2+O(p),

where the negative term -(alpha-1)k may be dropped. The estimate
is uniform in the freely chosen m,n and tends to minus infinity.
For bounded p there are only finitely many relevant prefix cuts,
and (3) bounds the error at each cut independently of m,n. Thus
no choice of cuts and windows in this family gives unbounded margin.

This is compatible with the positive finite example on alternating
bits. It is also compatible with the sparse-support irrationality
theorem, whose hypothesis has infinitely many much larger ratios.
No converse irrationality statement, obstruction for the enlarged
short lattice, or support-gap assertion about the specified binary
tape follows.
