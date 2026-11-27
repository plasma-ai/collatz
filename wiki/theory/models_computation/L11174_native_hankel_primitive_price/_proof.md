---
name: theory/models_computation/L11174_native_hankel_primitive_price/_proof
title: "Source-affine Hankel price: proof"
desc: "Rank-one source extraction, exact compulsory content, reduced inverse scalar and largest local Smith pole."
tags: []
sources: []
created: 2026-10-29T06:00:00Z
updated: 2026-10-29T06:00:00Z
---

# Source-affine Hankel price: proof

The literal path, odd counts and normalized states are as in [[theory/models_computation/L11171_native_source_modules/_index|L11171]]. All formal coefficient extractions below hold that one parity prefix fixed.

## Source-affine determinant and compulsory content

Keep one actual finite parity prefix, and define its formal rational
corrections

```text
s_j=sum_(k<j) b*e_k*2^k/a^o_(k+1),
T_n(X)=det(X+s_(i+j+1))_(0<=i,j<n).
```

This holds the prefix fixed while extracting coefficients; evaluations
at formal X do not assert native paths at different originals. The source
matrix X times the all-ones matrix has rank one. Multilinearity of the
determinant therefore gives T_n(X)=a_n X+b_n, with a_n,b_n in Z_(2).
Let D be the least common denominator of these two coefficients. It is
odd. Put A=D*a_n and B=D*b_n. At the actual original,

```text
A*x0+B=D*2^(n^2)*Delta_n,
Delta_n=det(y_(i+j+1)).                              (Q5)
```

Since every entry of the native Hankel matrix belongs to Z_(2), the
ordinary integer on the left is divisible by 2^(n^2). It is nonzero
exactly when Delta_n is nonzero. Thus there are cofinal nonzero values
under the hypothetical divergent-source premise proved in
[[theory/models_computation/L11172_native_unit_hankel_orders/_index|L11172]]. The apparent quadratic conductor is not primitive.

Let H=(y_(i+j+1)), and let C_ij be its cofactor in row i, column j.
Write v_i=2^(n-1-i) and Q=v^T*adj(H)*v. The matrix H is symmetric,
so Q=sum_ij C_ij*2^(2n-2-i-j). Expanding the rank-one change from the
actual original x0 to the formal X gives the exact coefficients

```text
A=D*2^((n-1)^2)*Q,
B=D*2^((n-1)^2)*(2^(2n-1)*Delta_n-x0*Q).            (Q6)
```

For completeness, the coefficient of X in T_n is
sum_ij C_ij*2^(n^2-i-j-1): scaling row i by 2^i and column j by 2^(j+1)
accounts for the original rescaling, and each omitted row/column removes
its corresponding factors. The smallest remaining exponent is
n^2-(2n-1)=(n-1)^2, yielding(Q6). Every C_ij is in Z_(2).

Both ordinary integers A and B are consequently divisible by
2^((n-1)^2). If g=gcd(A,B) and the pair is nonzero, its primitive
contact precision satisfies

```text
K_base=n^2-v2(g) <= 2n-1.                           (Q7)
```

Extra odd content may refund ordinary size, and extra two-content may
reduce K_base further. The raw quadratic precision cannot be retained while
dividing that content. This is a universal algebraic obstruction, not an
asymptotic guess or a finite counterexample. After the forced content is
removed, the live object is exactly the bordered cofactor pair
(Q,2^(2n-1)*Delta_n-x0*Q), with full odd clearing and primitive content.

This does not bound the actual valuation by2n-1. A nonzero native
determinant may supply an extra tau=v2(Delta_n)>=0. Write
C=A/2^((n-1)^2), E=B/2^((n-1)^2), and h=gcd(C,E). Then the exact
primitive valuation and fully paid original gain are

```text
K_exact=2n-1+tau-v2(h),
gain=2n-1+tau-log2(x0*|C|+|E|)+log2 odd(h).          (Q8)
```

The odd clearing D is already in C,E. Extra determinant divisibility is
not refuted or discarded; it must be proved and paid jointly with the same
signed norm and odd content. The obstruction kills only the quadratic
gain attributed to rescaling alone. The actual integer inequality makes
gain nonpositive for every existing nonzero native value, as required.

If Q vanishes while Delta_n does not, the primitive form is constant and
its known precision is lost correspondingly. Cofinal normality alone
does not assert a nonzero head or any signed-norm bound. No such zero
head was seen in the finite native tests, which do not prove its exclusion.

## Exact scalar and local Smith price

Before testing a bound on separate determinants and contents, one can
reduce the entire cofactor price to one rational scalar. At a normal order
write

```text
R=v^T*H^(-1)*v=Q/Delta_n=p/q,
gcd(p,q)=1, q>0, M=2n-1.
```

The cofactor pair is a scalar multiple of(p,2^M*q-x0*p). Its entire
integer content is exactly2^c, where c=min(v2(p),M), with c=M when p=0.
Indeed any common divisor divides p and2^M*q, and p,q are coprime.
The original primitive value, actual precision and paid gain are therefore

```text
value=2^(M-c)*q,
K_exact=M-c+v2(q),
gain=M+v2(q)-log2(x0*|p|+|2^M*q-x0*p|)
    <= -log2 odd(q).                                (Q9)
```

Equality in the last bound holds exactly when 0<=x0*p<=2^M*q.
This removes the separate determinant and odd-content estimates by an
identity; it does not bound the reduced denominator q. In particular,
even a dyadic R can give only equality at the integer boundary unless a
divergent-source hypothesis forces an impossible strict estimate.

There is a second exact cancellation of apparent determinant credit.
Let s_1<=...<=s_n be the local Smith exponents of H at 2. Clearing each
row by an odd integer preserves them. Integral row/column reduction gives
H=U*diag(2^s_i)*V over Z_(2), with U,V invertible over Z_(2): successively
select a matrix entry of minimum valuation and eliminate its row/column.
Thus every entry of H^(-1) lies in 2^(-s_n)Z_(2). Consequently

```text
v2(q)<=s_n, and K_exact<=2n-1+s_n.                  (Q10)
```

Only the largest possible pole survives in this scalar inverse, rather
than the sum of all determinant exponents. Its odd denominator and its
signed original value remain fully charged. This sharper repair still
supplies no source-conditioned upper bound that would contradict(Q9).

At the cofinal unit orders supplied by [[theory/models_computation/L11172_native_unit_hankel_orders/_index|L11172]], all local Smith exponents are zero. Thus q is odd and the exact gain is at most -log2(q). Modulo 2 the cofactor Q is the previous leading Hankel determinant, which may vanish. There is no adjacent-unit or odd-head assertion.
