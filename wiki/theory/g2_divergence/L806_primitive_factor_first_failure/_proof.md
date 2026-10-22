---
name: theory/g2_divergence/L806_primitive_factor_first_failure/_proof
title: Proof of primitive-factor height and first-failure exclusion
desc: |
  Multiplicative Mahler measure bounds a primitive factor of a short
  integer polynomial. The integer peel and the even discrepancy tail
  turn a first failure into an explicit rational-value lower bound.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T00:00:00Z
---

# Proof of primitive-factor height and first-failure exclusion

***

Use the notation of the
[[theory/g2_divergence/L806_primitive_factor_first_failure/_index|claim]].
All polynomial norms below are coefficient norms.

## Extracting a factor without solving for it

Primitivity and Gauss's lemma make q=Gf with nonzero f in Z[X].
For a nonzero complex polynomial B of degree d with leading
coefficient b and roots z_1,...,z_d, put

```text
M(B)=|b| product_j max(1,|z_j|).
```

This is multiplicative. Every nonzero integer polynomial f has
M(f)>=|lc(f)|>=1. Expansion by roots and the triangle inequality give

```text
||G||_1 <= |lc(G)| product_j(1+|z_j|)
          <= 2^(deg G) M(G) <= 2^(deg G) M(q).             (1)
```

For completeness, the circle mean of log|exp(it)-z| is
log max(1,|z|). For |z|<1 this follows by integrating the real
part of the convergent series for log(1-z exp(-it)); for |z|>1
factor out z and apply that case. At |z|=1 take a radial limit;
the sole logarithmic singularity is integrable. Multiplying the
root factors therefore gives

```text
log M(q) = (1/(2 pi)) integral_0^(2 pi) log|q(exp(it))| dt.
```

The geometric-mean/root-mean-square inequality and orthogonality of
the powers exp(ijt) yield

```text
M(q) <= [(1/(2 pi)) integral |q(exp(it))|^2 dt]^(1/2)
     = ||q||_2 <= sqrt(2r+1) H.                           (2)
```

Equations (1)--(2), with deg G<=r+1, prove the stated factor bound.
No coefficient elimination, determinant size, or integer basis of
the space of multiples is used.

## The relation run and its first failure

If no later failure existed, G(0)!=0 and the exact equations would
give a fixed recurrence for a from index r+2 onward. The next sign
would be determined by the preceding deg G signs. There are finitely
many such states. Repetition of a state makes the ensuing trajectory
periodic, contradicting a source that is not eventually periodic.
Thus that hypothesis guarantees a finite N.

For every k with g_k=[X^k]G nonzero, choose position i_k=r+2-k
and weight g_k. These positions are distinct and at least one;
their greatest is r+2 since G(0)!=0. Reorder them increasingly
when regarding them as a relation. Its coefficients are

```text
c_j=sum_k g_k a_(r+2-k+j)=[GF]_(r+2+j).
```

They vanish for 0<=j<R=N-r-2, and c_R=delta. For every j>=0,
all source coefficients are odd and sum g_k=G(1)=0, so c_j is
even. Hence a nonzero delta not divisible by 256 has 1<=t<=7.

## Rationality forces an integer of incompatible size

Assume F_2=u/v, where u,v are integers and v!=0. Set alpha=128/243,
rho=243/128, kappa=243/115, and

```text
T_j=sum_(m>=0) a_(j+m) alpha^m,       w_j=v T_j.
```

One has w_0=u and

```text
128 w_(j+1)=243(w_j-v a_j).                              (3)
```

Induction makes w_j an element of Z[1/2]. It is also in Z_2,
by convergence of the sign series, so w_j is an integer. From (3),

```text
|w_j|+kappa|v| <= rho^j (|u|+kappa|v|).                  (4)
```

Indeed rho*kappa=kappa+rho, giving the induction step exactly.
The integer

```text
S=sum_k g_k w_(r+2-k)=v sum_(j>=0) c_j alpha^j
```

has first potentially nonzero term at j=R. That term has valuation
v_2(v)+7R+t. Every later term has valuation at least
v_2(v)+7(R+1)+1, since every c_j is even. Because t<=7,
the first term is uniquely of least valuation. Thus S is nonzero
and

```text
2^(7R+t) <= |S| < W rho^(r+2) (|u|+kappa|v|).            (5)
```

The strict upper bound follows from (4), v!=0, and the finite
weight sum W. This proves the first claimed inequality without
identifying real and 2-adic values of a series.

Since N>=3r+1, one has R>=2r-1. Also t>=1 and rho<2. Equations
(1)--(2) and (5) therefore imply

```text
2^(14r-6)
 < 2^(2r+3) sqrt(2r+1) H (|u|+kappa|v|),
|u|+kappa|v| > 2^(12r-9)/(sqrt(2r+1)H).                 (6)
```

For H<=2^r the last lower bound is at least
2^(11r-9)/sqrt(2r+1), which tends to infinity. One fixed rational
F_2 has fixed integers u,v, so it cannot satisfy (6) at unbounded
r of the same source. This is precisely the claimed conditional
irrationality statement. It proves neither the input occurrence
nor noncancellation when 256 divides the first discrepancy. ∎

**Verification record.** The argument is author-recorded. The exact
finite checks exercise the factor and relation interfaces, the t=7
endpoint, a genuine cancellation at t=8, and a retained long-prefix
source. They do not establish an infinite source hypothesis.
