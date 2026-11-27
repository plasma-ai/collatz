---
name: theory/models_computation/L13280_quadratic_source_full_spark/_proof
title: "Proof of the nonzero minors and binary pivot"
desc: "Exact 2-adic valuations of the source coefficients and a strict swap argument give a unique reversing assignment in every square minor."
tags: []
sources: []
created: 2026-10-31T20:25:57Z
updated: 2026-10-31T20:25:57Z
---

# Proof of the nonzero minors and binary pivot

***

Use the [statement's conventions](_index.md). Multiplying out h_k gives

```text
h_k = 2^(38k+E_k)
      *(-51*3^(3k+15)+7*2^(5k+28))/(5*3^(30k+E_k+15)).
```

The numerator in parentheses is divisible by 5 and odd. Divisibility by
5 follows by reducing the two terms modulo 5; their residues coincide
since 3^(3k+15) and 2^(5k+28) differ by a fixed unit modulo 5. The
numerator is odd because its first term is odd and its second is even.
Consequently v2(h_k)=38k+E_k, and with v2(q)=10 the displayed
valuation of A_(t,j) follows.

## Unique reversing assignment

A determinant term is a signed product over an assignment of rows to
columns, and its valuation is the sum of the entry valuations. The
38(J+t+j) part is the same for every assignment. Take an increasing
assigned pair, rows t<t' on columns j<j', with u=t'-t>0 and
v=j'-j>0. Swapping it changes the bilinear part by -10uv. The E part
changes by

```text
E_(J+t+j')+E_(J+t'+j)-E_(J+t+j)-E_(J+t'+j'),
```

of absolute value at most min(u,v), because each increment of E is zero
or one. So the swap strictly lowers the valuation. The only assignment
with no increasing pair is the reversing one, so it is the unique
minimum. Unique minimum valuation prevents determinant cancellation, so
every square minor with distinct rows and columns is nonzero with the
reversing valuation.

## Binary pivot

For B the reversing assignment sends t to n-1-t. Its terms sum to

```text
10*sum_(t<n) t(n-1-t) + 38n(J+n-1) + n*E_(J+n-1)
  = 10A_n + 38n(J+n-1) + n*E_(J+n-1),
```

which is the displayed v2(det B). For other columns j_1<...<j_n we have
j_i>=i-1, with strict inequality for some i. Entry valuations are
nondecreasing in the column, and the 38-part rises strictly, so every
other n-minor on these rows has strictly larger valuation. By Cramer's
rule each coordinate of B^(-1)A_j is, up to sign, an n-minor on rows
0,...,n-1 divided by det B, or zero, so it lies in Z_2.
