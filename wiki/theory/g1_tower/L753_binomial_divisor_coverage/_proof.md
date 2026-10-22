---
name: theory/g1_tower/L753_binomial_divisor_coverage/_proof
desc: Polynomially many irreducible types give subexponential contact coverage.
tags: []
sources: []
created: 2026-10-20T22:22:04Z
updated: 2026-10-20T22:22:04Z
---

# theory/g1_tower/L753_binomial_divisor_coverage/_proof

***

This is the author-recorded proof of
[[theory/g1_tower/L753_binomial_divisor_coverage/_index|L753]] by Plasma AI.

## 1. Irreducible types of bounded degree

Let B be an irreducible rational factor of an allowed
binomial, normalized by B(0)=1, and let beta be the
reciprocal of one of its roots. Then beta is an algebraic
integer satisfying

```text
beta^p=2^s,     0<=s<=p.
```

Its monic minimal polynomial f divides X^p-2^s in Z[X].
Every conjugate has modulus 2^(s/p), and B is the
reciprocal polynomial z^e f(1/z), where e=deg f=deg B.
In particular B has integer coefficients. No arbitrary
rational normalization parameter remains.

Write s/p=u/v in lowest terms, using u=0,v=1 when s=0.
The absolute algebraic norm of beta is

```text
|Norm(beta)|=2^(ue/v),
```

a positive integer. A rational power 2^(a/b), with
coprime nonnegative a and positive b, is an integer only
if b=1: taking b-th powers and comparing prime exponents
proves this. Hence v divides e.

The element xi=beta^v/2^u is a root of unity. Let m
be its order. Since xi belongs to Q(beta),

```text
phi(m)<=e,
```

where phi is Euler's totient. The elementary inequality

```text
phi(m)^2>=m/2                                      (1)
```

follows from the prime factorization: each odd prime
power p^a contributes p^(a-2)(p-1)^2>=1 to
phi(m)^2/m. A power of 2 contributes at least 1/2.
For m=1 the inequality is immediate. Thus m<=2e^2.

Writing Phi_m for the m-th cyclotomic polynomial, beta
is a root of the monic integer polynomial

```text
F_(u,v,m)(X)=2^(u phi(m)) Phi_m(X^v/2^u).           (2)
```

Its degree is v phi(m)<=e^2. It need not be irreducible;
only its number of irreducible factors will be used.

Let A(d) be the number of irreducible normalized types B
of degree at most d, with no restriction on the original
binomial degree. Every one divides the reciprocal of a
polynomial (2) with

```text
1<=v<=d, 0<=u<=v, 1<=m<=2d^2, phi(m)<=d.
```

There are at most 2d^2 choices for (u,v), at most
2d^2 choices for m, and at most d^2 irreducible
factors for any one polynomial (2), since its degree is
at most d^2. Repetitions only overcount. Therefore

```text
A(d)<=4d^6.                                       (3)
```

This is a bound on all possible irreducible types, not
only on factors of a preselected finite product.

## 2. Multisets of factors

Unique factorization identifies each B in B_L with a
multiset of these normalized irreducible types, whose
degrees sum to at most L. Put J=ceil(L^(1/7)) and
T=floor(L/(J+1)). For types of degree at most J,
equation (3) gives at most 4J^6 types. Each may occur
at most L times. There are at most T factors of degree
greater than J, chosen from at most 4L^6 types.
Counting those as ordered lists of lengths 0,...,T
only increases the bound. Hence

```text
|B_L|<=(L+1)^(4J^6) (T+1)(4L^6)^T.                (4)
```

Both J^6 and T are O(L^(6/7)). Taking logarithms
in (4) proves the stated subexponential estimate.

Every normalized rational divisor of a finite product
belongs to this multiset class. Conversely, each finite
multiset divides a sufficiently large product of allowed
binomials. Thus arbitrary unreduced degrees and repeated
common-factor removals have already been included.

## 3. Words covered by one denominator

Fix a valuation v and B in B_L with deg B<=L-v.
Scaling the pair does not change contact, so write
Q=z^v B. Since H_M(0)=1 and M>L, contact forces
P to have the same valuation v. Dividing by z^v
leaves degree at most L-v and contact M-v.

Choose the first L-v transition bits. They determine
the coefficients c_0,...,c_(L-v). The tail equations

```text
c_n=-sum_(j>=1) B_j c_(n-j),
n=L-v+1,...,M-v-1,
```

then determine every remaining constrained coefficient
uniquely because B(0)=1. Each determined value either has
the required ratio 1 or 2 or it does not. The final v
transition bits of the original length-M prefix are free.
Thus at most 2^(L-v)2^v=2^L words are covered by
this fixed denominator and valuation.

There are at most L+1 valuations. Taking a union over
B_L proves the bound (L+1)|B_L|2^L. For
L=floor(5M/8), its base-2 logarithm is

```text
L+O(L^(6/7)log(L+1))=5M/8+o(M)<M-1               (5)
```

eventually. Some of the 2^(M-1) words are therefore
uncovered at every sufficiently large M. No coefficient
height has entered the argument.

## 4. Cofinal scope

At k=2^n,d=n+6, put M_n=ceil(16k/d). For n>=11,
M_n<=k-1, so the transition windows beginning at the
shifted indices are pairwise disjoint and fit their depth
plateaus. The numbers M_n tend to infinity.

For every sufficiently late n choose an uncovered word
provided by (5), for example the lexicographically least
one. Put it in that window and fill unused positions
arbitrarily. This defines one infinite binary choice word
for which the entire denominator class fails at every
sufficiently late window. It therefore cannot supply a
cofinal construction for every choice word, even on a
chosen band of evaluation points.

The obstruction is combinatorial coverage, not a sign or
relative-evaluation counterexample for unrestricted rows.
It gives no obstruction to denominators with more general
algebraic poles, including rows in a signed coefficient
cone. Those remain a separate construction problem.
