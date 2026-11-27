---
name: theory/g0_cycles/unit_support/L7884_signed_pell_deflation/_proof
desc: |
  Exact argument, boundary hypotheses and literal controls.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/unit_support/L7884_signed_pell_deflation/_proof

***

## Integer neighbor pairs and the parity of the index

For a neighbor pair $(t,t+1)$ let $D$ be the squarefree part of $t(t+1)$.
Then $(2t+1)^2-Dy^2=1$ for a positive integer $y$. There is a least
positive integer norm-one unit $\epsilon=U+V\sqrt D>1$.
Every positive integer norm-one unit is its power: divide by the unique
power leaving a quotient in $[1,\epsilon)$. The quotient still has integer
coefficients and norm one, contradicting minimality unless it is 1.

The index $j$ of the pair is even exactly when $t+1$ is square.
Indeed $x_{2h}=2x_h^2-1$ gives $t+1=x_h^2$. Conversely, if
$t+1=s^2$, then $t=Dw^2$ and $s+w\sqrt D$ is an integer norm-one
unit whose square is the unit of the neighbor pair. This is an elementary
Pell fact, independent of any finite support counting theorem.

## Square splitting and its sign

Suppose $mn+1=s^2=2^{2b}v_0^2$. Since $m$ is 3 or 5,
$s\equiv\epsilon\pmod m$ for a unique $\epsilon\in\{-1,1\}$.
Set $u=(s-\epsilon)/m$. Then

\[
 mu+\epsilon=2^b v_0,\qquad n=u(s+\epsilon).
\]

Both new endpoints are positive odd integers, $u$ is prime to $m$,
and no prime is added. The input strictly decreases except for $n=1$,
where its sign changes. A negative source row cannot have even index:
its upper neighbor entry $mn$ has $m$-valuation one and is not square.
Examples are

\[
 3\cdot65+1=4\cdot49\ \longmapsto\ 3\cdot5-1=2\cdot7,
\]

and the successive inputs $85,5,1,1$, with signs $+,+,+,-$ and
exponents $8,4,2,1$. The multiplier-five row $5\cdot3+1=16$
splits to $5\cdot1-1=4$. An output sign cannot be chosen by convention.
The factorization uses the unit offset; clearing an offset 47 does not
produce the same operation.

## Odd-index deflation

Let $j=2r+1>1$ and $t_0=(U-1)/2$. The target $x$ is odd, so $U$
is odd. Expanding $\epsilon=(\sqrt{t_0+1}+\sqrt{t_0})^2$ gives

\[
 t=t_0F^2,\qquad t+1=(t_0+1)G^2,
\]

\[
 F=\sum_{h=0}^r {j\choose2h+1}(t_0+1)^{r-h}t_0^h,
 \qquad
 G=\sum_{h=0}^r {j\choose2h}(t_0+1)^{r-h}t_0^h.
\]

Both $F,G$ are odd and greater than 1. The original $m$-entry has
$m$-valuation one, so $m\mid D$. The norm equation and the odd power
give $U\equiv c\pmod m$. Also $U\equiv2mn+c\pmod4$: in an odd
power of $U+V\sqrt D$, every other contribution is divisible by 4,
since $DV^2=U^2-1$ is divisible by 8. Hence
$n_0=(U-c)/(2m)$ is positive and odd.

For $c=1$, the endpoint identities are $n=n_0F^2$ and $v=v_0G^2$;
for $c=-1$ they are $n=n_0G^2$ and $v=v_0F^2$.
They give a literal row $mn_0+c=2^a v_0$, preserving $a$, positivity,
$m$-freeness and support, with strict decrease of both odd endpoints.
The new neighbor pair is fundamental, so no further reduction applies.

The direct control

\[
 3\cdot391757527+1=2\cdot587636291
 \ \longmapsto\ 3\cdot7+1=2\cdot11
\]

has index five, $D=462$, $U=43$, $F=7481$, $G=7309$.
The negative multiplier-five row $5\cdot289-1=4\cdot361$ has
index three and deflates to $5\cdot1-1=4$.

## Pure-chain budget and balance

Every square split halves the exponent, so at most $v_2(a)$ occur.
A negative row cannot square-split, and an odd deflation ends at a
fundamental pair. Thus each chain has at most $1+v_2(a)$ new rows.
The union starting from $k$ rows has at most
$2k+\sum v_2(a_i)\le k+A$ rows, including the originals.
For a nontrivial positive unit-3 cycle, $A<2k$ follows by multiplying
$3+1/n_i<4$, so the bound is less than $3k$.

Suppose one positive reduced row is chosen per original positive cycle
row, with $u_i\le n_i$, $b_i\le a_i$, and some strict input decrease.
If its endpoint products agreed, multiplication would imply

\[
 2^{\sum b_i}=\prod_i(3+1/u_i)>
 \prod_i(3+1/n_i)=2^A,
\]

contrary to $\sum b_i\le A$. This excludes prime balance already,
not only successor matching. Other occupations require a new argument.

## A lost prime at each odd endpoint for positive unit 3

The fundamental positive unit-3 endpoints $n_0,v_0$ exceed one:
$n_0=1$ has even index, while $v_0=1$ forces $a$ even modulo 3
and hence an even-index square upper entry. Their primes are at least five.
If $p\ge5$ divides $t_0$, the $h=0$ term of $F$ has valuation
$v_p(j)$. For $h\ge1$, use

\[
 {j\choose2h+1}=\frac{j}{2h+1}{j-1\choose2h}
\]

to bound its valuation below by
$v_p(j)+h v_p(t_0)-v_p(2h+1)\ge v_p(j)+1$;
here $5^h>2h+1$. Thus $v_p(F)=v_p(j)$.
Reindexing $G$ gives $v_p(G)=v_p(j)$ for $p\ge5$ dividing $t_0+1$.
If $F$ were supported on $n_0$, it would divide $j$, and similarly
for $G$ supported on $v_0$. Both contradict $F>j$, $G>j$ from
the positive binomial sums. The missing primes occur in the original
large endpoints, not newly in their deflations.

The evidence checks 736 eligible small signed rows, all positive square
splits with odd input at most 10001, the displayed large and mixed chains,
and 120 odd-index lifts of the thirty fundamental positive unit-3 rows
with odd input at most 101, at indices $5,7,11,13$.
