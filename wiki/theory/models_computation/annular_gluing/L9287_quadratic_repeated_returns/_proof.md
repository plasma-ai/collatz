---
name: theory/models_computation/annular_gluing/L9287_quadratic_repeated_returns/_proof
title: "Quadratic repeated-return payment"
desc: "Positive odd source separation proves quadratic transport and interior payment, with an exact finite-core tail."
tags: []
sources: []
created: 2026-10-28T05:27:32Z
updated: 2026-10-28T05:27:32Z
---

# Quadratic repeated-return payment

***

Write j(n)=floor(log2 n). A positive valuation word w=(a_0,...,a_(T-1))
has prefix sums A_i and carry
C=sum_(i<T) 3^(T-1-i)2^A_i. Set alpha=3^T, b=2^A, delta=b-alpha,
rho=b/alpha, and r=C/delta. Assume 1<rho<=2. There is no condition on
the intermediate prefix ratios. Let an actual positive odd p follow w^k,
k>=2, to q, with delta*p!=C. Put D=kT.

## Separation from the positive period center

Composition gives

\[
\alpha^k(\delta p-C)=b^k(\delta q-C).
\]

The quantities delta, C, p and q are odd, so delta*q-C is even. As
alpha is odd, 2b^k divides delta*p-C. Positivity of every remaining
valuation gives A_i<=A-(T-i), hence

\[
0<C\le b\big((3/2)^T-1\big)<b(3/2)^T<b^2.
\]

A nonzero delta*p-C cannot be negative: its absolute value would be
less than C<2b^k, contrary to divisibility. Therefore

\[
\delta p-C\ge2b^k,\qquad \delta q-C\ge2\alpha^k. \tag{1}
\]

This uses a single actual positive odd integer source. A positive rational
period center does not satisfy this nonzero integer separation.
Subtracting the endpoint identity now gives

\[
p-q\ge2\frac{b^k-\alpha^k}{b-\alpha}
 \ge2k\alpha^{k-1}\ge2kT. \tag{2}
\]

By (1), C<b*alpha/2^T, b<=2alpha and k>=2,

\[
\frac rp<2^{-T-1},\qquad \frac rq<2^{-T},
\qquad \frac rq+\frac{2r}p<1.
\]

Since p-r=rho^k(q-r), direct subtraction yields

\[
p^2-\rho^kq^2
 =(p-q)\frac{pq-r(p+q)}{q-r}
 \ge \frac p2(p-q).
\]

The last inequality is equivalent to pq>=r(p+2q), precisely the last
ratio bound. For any lambda>0 with S=lambda*p>=3, the quadratic
interaction P=lambda*p^2 consequently pays

\[
P-\lambda\rho^kq^2\ge(S/2)(p-q)\ge SD. \tag{3}
\]

## Every interior prefix is funded

Let z_s=2^B_s/3^s be the ratio of the local prefix. Local mass z_s*n_s
increases, because its increment is z_s/3. Its terminal value obeys

\[
z_Dq=p+r(\rho^k-1)\le(1+2^{-T})p. \tag{4}
\]

Indeed r*rho^k/p<=C/(2alpha^k)<2^-T. For a prefix i of one period,
z_i<=b(2/3)^i/2^T. Multiplying by at most rho^(k-1), and using
p>=2b^k/delta, gives for every prefix, including the endpoint,

\[
z_s\le\frac{b^k}{\alpha^{k-1}2^T}
 \le\frac p{2^{T+1}}.
\]

Conversely z_i>=(2/3)^i and rho>1, so (4) gives
n_s<2^(T+1)p and j(n_s)-j(p)<=T+1. Also p>=33:
p>2b^2/delta>=8alpha, which gives p>=73 for T>=2. For T=1 the only
allowed word is (2), and the nonfixed source for at least two copies is
1 modulo 32 and at least 33.

By (2), D<=p/2 and T<=p/4. Thus every interior prefix satisfies

\[
\begin{aligned}
s+8(j(n_s)-j(p))+\lambda z_s(n_s+1)
&\le D+8(T+1)+(7/4)S\\
&\le(5/2)p+8+(7/4)S\le Sp=P.
\end{aligned} \tag{5}
\]

For the last comparison, subtracting the left side from Sp is increasing
in S for p>=33; at S=3 it is p/2-53/4>0.

## Composition on one original

At a block boundary put V=ceil(P)+8j(p). By (2)-(3), its transported
value at q is at most V-D. By (5), V pays all intermediate prefixes.
Starting at original m, P=m^2. Induction over any nonempty finite sequence of
qualifying blocks shows that the unspent original value
m^2+8j(m)-t dominates each boundary V. Replacing it by a smaller V
only discards slack. Consequently

\[
H_t=m^2-t-8(j(n_t)-j(m))\ge x_t(n_t+1)
\]

throughout the concatenation. Different periods and repetition counts
are allowed; lambda always equals the carried x at that actual boundary.
The integral realization and signed-debit implication are supplied by
[[theory/models_computation/annular_gluing/L9283_coupled_net_reserve/_index|L9283]].

## Complete tail in the finite core

For each odd 3<=q<=63, enumerate its exact tail through 1 and form

\[
E_q(\lambda)=\max_s\{a_s+\lambda b_s\},\quad
a_s=s+8j(n_s),\quad b_s=2^{B_s}(n_s+1)/3^s.
\]

The retained entry point checks all 402 rows, q^2>b_s, and

\[
\max_{q,s}\max\left(0,
 \frac{q(a_s-8j(q))}{q^2-b_s}\right)=27/5.
\]

The maximum occurs at q=3,s=1,a_s=17,b_s=4. Thus, for every real
lambda with lambda*q>=27/5, E_q(lambda)<=lambda*q^2+8j(q).
This is a finite coefficient check proving the whole stated scale range.
At a qualifying block endpoint the original mass is at least m>=33,
so the same square bank pays this entire tail. The singleton source q=1
is excluded from this particular comparison, since E_1(lambda)=2lambda;
terminal 1 is included in every nontrivial core tail. By (1), a qualifying
nonfixed block has q>=2alpha^k/delta>1.

## Limits and controls

The native cycle controls have delta*p-C=0 with their own affine data;
they cannot use (1). The argument neither supplies arbitrary path coverage
nor extends quadratic monotonicity to a fresh return. The latter fails at
63 to 61 as recorded in
[[theory/models_computation/annular_gluing/L9294_fresh_quadratic_transport/_index|the exact fresh-return refutation]].
