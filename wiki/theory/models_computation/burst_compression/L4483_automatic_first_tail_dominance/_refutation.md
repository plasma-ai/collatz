---
name: theory/models_computation/burst_compression/L4483_automatic_first_tail_dominance/_refutation
title: "Small polynomial coefficients do not force first-tail dominance: argument"
desc: "A Gaussian family in the degree-square budget has two tied leading terms even though their sum gives a nonzero remainder."
tags: []
sources: []
created: 2026-10-28T04:40:00Z
updated: 2026-10-28T04:40:00Z
---

# Small polynomial coefficients do not force first-tail dominance: argument

***

Use the constant-zero word. For $1\le k\le N+1$ put

$$G^{(N)}_k(Y)=(-1)^{N+k-1}Y^{N+1-k}{N\brack k-1}_Y,$$

and put other coordinates zero. Define the Gaussian binomial polynomials
by ${N\brack j}_Y={N-1\brack j}_Y+Y^{N-j}{N-1\brack j-1}_Y$,
with boundary values one and out-of-range values zero. Induction gives

$$\sum_{j=0}^N(-1)^jY^{\binom j2}{N\brack j}_Y Z^j
=\prod_{a=0}^{N-1}(1-ZY^a).$$

Substitute $Z=Y^{1-i}$ and multiply by
$(-1)^NY^{N+\binom{i-1}{2}}$. Factoring the negative powers in
the product gives zero moments $1,\ldots,N$ and

$$m_i(G^{(N)})=Y^{\binom{i-N-1}{2}}
\prod_{j=1}^N(1-Y^{i-j})\qquad(i\ge N+1).$$

Set $R=G^{(n+1)}+2Y^{M+2}G^{(n)}$. Its degree is at most

$$\max\left(\left\lfloor\frac{(n+2)^2}{4}\right\rfloor,
18n+2+\left\lfloor\frac{(n+1)^2}{4}\right\rfloor\right)\le n^2
\quad(n\ge25).$$

Gaussian coefficients are nonnegative and their sum is the ordinary
binomial coefficient, at most $2^N$. The two summands have opposite
signs coordinatewise. Hence every coefficient of $R$ has absolute
value at most $2^{n+1}$. Its last nonzero coordinate is $R_{n+2}=1$,
so clearing the odd denominator gives $c=0$.

At $q=8/9$, let $U=\prod_{j=1}^n(1-q^j)$, an odd unit. The identity
$2q^{M+2}=3t$, where $t=q^M(128/243)$, gives
$m_{n+1}=3tU$ before the common odd scaling. Its valuation is $T$.
The next moment is a unit, so the first two tail terms tie at
valuation $(n+2)T$. This refutes the strict inequality for every $n\ge25$.

It does not produce a vanishing remainder. Combining the two terms
and factoring $Ut^{n+2}$ leaves

$$4-q^{n+1}+3t\frac{1-q^{n+1}}{1-q},$$

which has valuation two. Thus the combined valuation is
$(n+2)T+2<(n+3)T$, below all later terms. This family still avoids the
source line. It refutes automatic single-term dominance, not an odd-tail
supplier, nor every possible grouping of tail terms.

The checker verifies the complete polynomial identities and exact
valuations at $n=25,32,40$. The displayed argument supplies the infinite
family; those finite cases alone would not. This formal construction
uses no integer orbit and does not exclude either control system.
