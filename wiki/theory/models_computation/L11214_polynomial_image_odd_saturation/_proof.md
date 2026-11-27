---
name: theory/models_computation/L11214_polynomial_image_odd_saturation/_proof
title: "Proof: Explicit polynomial image after odd saturation"
desc: "Two supported polynomial relations realize the entire expected binary source lattice at an explicit degree, with individual pair refunds."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# Proof: Explicit polynomial image after odd saturation

***

Let E_k be the inclusive Thue one-count. The two digits at 2a and
2a+1 sum to one, so

```text
E_(2a)=a+epsilon_a, E_(2a+1)=a+1, E_k>=k/2.
```

At k0=4m with epsilon_m=0 there is equality E_k0=k0/2.
Among any three consecutive Thue digits there is a zero: every interval
of three contains a complete even-odd pair with complementary digits.
Taking the first such m at or after ceil((J0+n-1)/4) gives
J=4m-n+1 in [J0,J0+11].

## Containment with the full prices

Each P_j(q0) is 2-integral, and v2(X_j)>=38(d-j). Decomposing X in
L11212's Cramer basis gives for the free summand m a source valuation
at least

```text
nu+38(d-m)+38(m-n)+E_(J+m)-E_(J+n)
 >=nu+38(d-n).
```

The ultrametric inequality preserves this lower bound even when minimal
summands cancel. The exact original identity is

```text
27U*xi+35U+cV=-c*Lambda(X), c=2^11/3^7.
```

L11178's denominator bound clears both full coordinates by Delta.
Multiplication by Delta*c adds D2+11 to the source valuation, proving
I_D is contained in the asserted lattice.

## Two polynomial vectors

For m=n or d, take the n by (n+1) polynomial matrix with columns
0,...,n-1,m and entries Q^(tj)w_(J+t+j), w_k=h_k/z0^k.
Its signed maximal minors form a polynomial kernel tuple. Divide all
coordinates by Q^A_n, clear their odd denominators, and divide their
entire common integer coefficient content. Denote the result P^(m),
placing zeros in the unused columns.

The free minor has columns 0,...,n-1. Its unique least-exponent term
is the reversing product; its exponent is A_n and all its arguments
are k0. Its binary valuation is n*k0/2. Every coefficient product in
the free minor has the same argument sum n*k0. In a minor omitting
pivot column i<n instead, that sum is n*k0+(m-i). Since E_k>=k/2
and v2(w_k)=E_k, every coefficient in every minor has valuation at
least n*k0/2. Thus the common binary coefficient content is exactly
that of the free constant term. The normalized P^(m)_m(0) is odd.
The odd denominators and odd part of content cannot change it.

The least exponent in every other minor is at least A_n. The greatest
exponent before division is 2A_n+(n-1)m, given by the unique increasing
assignment in the minor omitting column zero. The weights are nonzero,
so this coefficient cannot cancel. Therefore

```text
deg P^(m)=A_n+(n-1)m<=Dstar.
```

This also covers n=1, where the minors are nonzero constants and A_n=0.

There is a crude uniform coefficient bound for these two cofactor tuples.
Write M=J+n+d. The complete quotient form is

```text
w_k=2^E_k*(N_k/5)/3^(3k+E_k+15),
N_k=7*2^(5k+28)-51*3^(3k+15)>0.
```

For k<=M its numerator is less than 2^(6M+30), and its denominator
divides 3^(4M+16). Clearing every row by that odd power gives integer
monomial entries of magnitude less than 2^(14M+62). Each coefficient
of a maximal minor is therefore at most n!*2^[n(14M+62)] in absolute
value. Removing the common monomial and coefficient content cannot
increase it. Thus at J,d=O(n) these two tuples have coefficient bits
O(n^2+n*log(n+1)). Their degree is still cubic, and this bound supplies
no affordable arbitrary preimage or uniform primitive source-pair height.

## The exact binary determinant

At q0 the free polynomial value is odd. Hence
v2(X_m)=38(d-m), and the actual kernel vector is X_m e^(m).
For i<n the low-coordinate formula of L11212 has positive valuation,
and L_m>=L_i. The free summand uniquely minimizes valuation in U.
For its complete integer image pair (a_m,b_m), this gives

```text
v2(a_m)=D2+38(d-m)-10L_m=:alpha_m,
v2(a_m*xi+b_m)=Kstar+E_(J+m)-E_(J+n).
```

In particular alpha_d=0 and alpha_n>0. The n-vector's source value
has exact valuation Kstar. In

```text
a_n*b_d-a_d*b_n
 =a_n*(a_d*xi+b_d)-a_d*(a_n*xi+b_n),
```

the second term has valuation Kstar, while the first has strictly
larger valuation. Thus the determinant has binary valuation exactly
Kstar. The asserted source lattice has index 2^Kstar in Z^2. The
two image vectors lie in it and span a sublattice of that index times
an odd integer, proving equality after odd saturation.

## Constructive individual refund

Let B have the two complete image vectors as rows. For any nonzero integer
v in the source lattice, both adjugate numerators of v B^(-1) are
divisible by 2^Kstar: reduce their determinant expressions using
a*xi+b=0 mod 2^Kstar. Since this is exactly the binary part of
det B, those coordinates have only odd denominators. Clearing them
by an odd o gives an integer combination of P^(n),P^(d) whose
complete image is o*v.

Its unscaled source pair is o*v/Delta. Clearing that pair's entire
denominator and removing its entire gcd yields exactly the primitive
pair of v, up to sign. No coefficient norm or partial content estimate
is substituted for this identity. Increasing D merely inserts an odd
power of 6561, so all D>=Dstar have the same saturated image.

The result proves a domain for a full-price consumer. It does not
force its first minimum to grow. For a rational source a fixed rational
zero line persists in all these congruence lattices, so a separate
source-sensitive arithmetic estimate remains indispensable.
