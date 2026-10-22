---
name: theory/g2_divergence/L810_discrepancy_content_selection/_proof
title: Proof of normalized and boundary-corrected first-failure selection
desc: |
  A cross polynomial certifies the actual jump. Exact convolution and
  boundary identities give four integer selectors with explicit height.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T00:00:00Z
---

# Proof of normalized and boundary-corrected first-failure selection

***

This is an author proof by Plasma AI of the [stated constructors](_index.md).
All truncations below retain degrees strictly below their modulus exponent.

## The jump and the triangular operator

Put n=N-2 and write G=(1-X)C. Then C is integral, deg C<=L,
and C(0)=G(0) is a unit modulo p. For the difference series

```text
D(X)=sum_(j>=0)(a_(j+2)-a_(j+1))X^j,
J=(CD)_[0,L-1],
CD-J=delta X^n mod X^(n+1).                         (1)
```

Only existing coefficients through a_N are used. The last equality
follows by telescoping: for j>=L, [CD]_j=[GF]_(j+2).
When L=0 the numerator J is zero. Thus L_p(n)<=L.

If E0 is a normalized order-h recurrence on all n+1 differences,
there is a polynomial J0 of degree at most h-1 such that
E0 D-J0=0 modulo X^(n+1). Subtracting E0 times (1) from
C times this identity shows that C J0-E0 J has nonzero degree-n
coefficient delta modulo p. Its degree is at most L+h-1.
Consequently h>=n+1-L, and n>=2L gives

```text
L_p(N-2)<=L<N-1-L<=L_p(N-1).                         (2)
```

The actual jump therefore has N1=N-2 and associated level
ceil((N1+1)/2)=floor(N/2)=R. Neither recurrence minimality
nor equality of connection degree and recurrence order was used.

Since deg G<=L+1<=R, all columns X^(s+j)G, 0<=j<R,
have degree at most2R. Their M_R images are

```text
[GF]_(N+i-j), 0<=i,j<R.                              (3)
```

Above the diagonal, the index is between N-R+1 and N-1.
Here N-R+1>=L+2, so those entries vanish. The diagonal
is delta. The resulting triangular matrix has determinant
delta^R, a unit modulo p. Hence rank_Fp M_R=R for every construction.

## Removing the entire common content

In part(a), every entry on and below the diagonal in (3) is
delta times a coefficient of U. Since U(0)=1, the reciprocal
U^(-1) modulo X^R has integer coefficients. The literal vector
v=(h/U) mod X^R therefore satisfies the normalized convolution
equations, and (3) gives

```text
M_R(X^sGv)=delta h=M_R(delta).
```

Thus Q is integral and in the kernel, and Q(1)=delta. Its degree
is at most deg G+s+R-1<=2R. Since every coefficient of h is
a sign, H(v)<=I_R(U), proving the stated height bound.

This algebra removes the scalar factor delta^(R-1) that occurs
in the unnormalized adjugate. It requires divisibility of ALL R
discrepancies. Divisibility of the first few gives no such inverse.

## Removing boundary terms instead of scalar content

In part(b), B=P/G is an integer formal series because G(0)=1.
Write fB=C0+X^N T, where C0 is the polynomial truncation below N.
Then

```text
A=GT=(fP-GC0)/X^N.                                  (4)
```

The numerator is divisible by X^N as an integer polynomial.
Since deg f<=2R-e<N and deg P<d, its degree is less than N+d.
Thus A is integral and deg A<d.

The boundary conditions are exactly what permits multiplication
by E to commute with taking the tail at N. Coefficient by
coefficient, for i>=0 the omitted terms have indices N+i-k<N
with 0<=k<=e, hence lie in [N-e,N-1], where [fB] is zero.
Therefore

```text
tail_N(EfB)=E T=E A/G.                               (5)
```

All inverse powers of G have integer coefficients. Thus the
displayed v and Q are integral. Their degrees satisfy
deg(Ef)<=2R and deg(Gv)<=d+R-1<=2R-1.

Also GvB=vP has degree less than N, so it contributes nothing
to the tail at N. The identity F=B+X^N E through degree3R
now gives

```text
tail_N(QF)=E(A/G+Ef-Gv)=0 mod X^R.                   (6)
```

These are precisely the R equations of M_R Q=0 because
N=2R+1. Evaluating Q=Ef-Gv at1 proves Q(1)=E(1)f(1).
No factor E is inverted over the integers in this construction.

For the norm, each coefficient of A in (4) equals a convolution
coefficient of G with the tail of fB. Its inputs b_n=[X^n]B
lie in [N-deg f,N+d-1], so

```text
H(A)<=K W(G)W(f),
H(Ef)<=W(E)H(f),
H(v)<=H(A)I_R(G)^2+H(Ef)I_R(G).
```

Truncation cannot increase these one-norm convolution bounds.
Combining H(Q)<=H(Ef)+W(G)H(v) gives the stated estimate.

## Prescribing the boundary to escape a trapped error

For part(c), integer division is legitimate because the leading
coefficient of J is a unit. The same tail computation used in(5),
now retaining its boundary, gives

```text
tail_N(JfB)=J tail_N(fB)+D_f.
```

Put S=tail_N(B) mod X^R=JZ+T. The prescribed D_f=-2T and
W0=2+Jf consequently give

```text
tail_N(W0 B)=2S+J A/G-2T=J(2Z+A/G) mod X^R.          (7)
```

The parity assumption and f(1)=0 make every coefficient of
tail_N(fB) needed for the degree-below-d polynomial A even.
Thus A/2 is integral. All inverse powers of G are integral,
so v and Q are integer polynomials of the stated degrees.
Again vP has degree below N. Since the perturbation is now
X^N 2J, (7) yields

```text
tail_N(QF)=J(2Z+A/G)+2J(W0-Gv)
          =2J(Z+A/(2G)+W0-Gv)=0 mod X^R.             (8)
```

This proves every original kernel equation. Also
Q(1)=W0(1)=2, without any unit requirement on J(1).
The same coefficient bound as before gives
H(A/2)<=K W(G)W(f)/2. Applying the truncated reciprocal
one-norm bounds to v, and then multiplying by G, proves
the height estimate in(c).

The new input is a solution of the exact AFFINE boundary equation
D_f=-2T with f(1)=0, with its size and degree included in the
bound. Merely knowing that the uncorrected filters have a large
rational span does not supply this input.

## Paying the number of delayed inverse terms

For part(d), V^(k+1) is zero modulo X^R. The finite geometric
identity, entirely over the integers, is

```text
(lambda-V)Z=lambda^(k+1)-V^(k+1)
            =lambda^(k+1) mod X^R.                    (9)
```

The original discrepancy operator in(3) is convolution by EG,
because GB=P has degree below d<N and s=0. Consequently

```text
M_R(Gv)=EGv=E hZ=c lambda^(k+1)h mod X^R.
```

This proves the displayed Q is in the kernel. All divisions use
G(0)=1, so Q is integral; its degree and evaluation follow as in(a).
Every coefficient of h is a sign, so

```text
H(v)<=I_R(G)W(Z),
W(Z)<=sum_(j=0)^k |lambda|^(k-j)W(V)^j.
```

This is the asserted full height bound. The number of factors
lambda that must be cleared is controlled by the delay m, not
by replacing m with1 automatically. For dense early errors the
bound may still be too large; no uniform estimate is asserted.

In each part, a p-unit Q(1) is a literal nonzero character on
the reduction of the integer kernel. The appended ones row
therefore raises the already proved rank R to R+1. The height,
actual jump and escape concern the same level and the same prime.

**Verification record.** The proof is self-contained and author-recorded.
It neither asserts that its extra inputs recur on every source nor
identifies a finite-field recurrence with exact integer equations.
