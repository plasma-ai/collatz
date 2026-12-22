---
name: theory/g2_divergence/div/L13910_low_visits_and_short_rises
desc: |
  Many visits below a height require disjoint short rises
  that more than triple the starting value. On an invariant
  set with injective shortcut, bounded rise times recover
  the full upper growth exponent.
tags: []
sources: []
id: L13910
statement: |
  Use T(2u)=u, T(2u+1)=3u+2 on positive integers, a=log_3 2.
  A block of h>=1 departures violates the ceiling if more
  than ceil(ah) are odd. It is minimal if no proper subblock
  violates its own ceiling. Put k=ceil(log_2 X) for X>=2,
  Z=X 3^(k/q) for coprime 0<p<q with q>=3 and 0<p-qa<1/q.
  On any segment x_0,...,x_N of distinct shortcut states
  let M count sites at most X. Let P be the maximum number
  of disjoint departure intervals [i,i+h) in [0,N) giving
  minimal violations with h<=q and x_i<=Z. Then
  M<=2^(4k/q+5q+1)+6q^2 P. The bound also holds on a set Y
  with T(Y) contained in Y and T injective on Y, where M(X)
  counts sites of Y through X and P=B_q(Z) counts those
  through Z beginning a minimal violation of length at most q.
  With s(F)=limsup ln(1+F(X))/ln X, s(M)=sup_(q>=1) s(B_q).
  This identity also holds counting all starts in Y through X
  that more than triple in at most q steps.
  [map: shortcut]
status: proved
tier: 0
depends_on: []
created: 2026-12-16T08:16:57Z
updated: 2026-12-19T22:09:17Z
---

# theory/g2_divergence/div/L13910_low_visits_and_short_rises

[[theory/g2_divergence/div/_index|..]]

[[theory/g2_divergence/div/L13910_low_visits_and_short_rises/_proof|_proof]]: Mark the short rises. Count unmarked words by cutting
at the first deficit from a rational slope and sum the
description lengths using the heights at both ends.

***

**The number of low sites is controlled by short rises,
even on a segment with no upper bound on its peak.**

Use the positive shortcut $T(2u)=u$, $T(2u+1)=3u+2$ and
$\alpha=\log_3 2$. A block of $h\ge1$ departures violates the
ceiling if its odd count exceeds $\lceil\alpha h\rceil$.
Call a violation minimal if no proper contiguous subblock
violates its own ceiling. Each violation more than triples
the starting value.

For $X\ge2$ set $k=\lceil\log_2 X\rceil$. Take coprime integers
$0<p<q$ with $q\ge3$ and $0<p-q\alpha<1/q$. Put $Z=X3^{k/q}$.
In each setting below,
$$
                M\le 2^{4k/q+5q+1}+6q^2 P.                    \tag{1}
$$

* On a segment of distinct states $x_0,\ldots,x_N$ with
  $x_{i+1}=T(x_i)$, let $M$ count the sites at most $X$.
  Let $P$ be the maximum number of disjoint intervals of departures
  $[i,i+h)\subseteq[0,N)$ giving minimal violations with $h\le q$
  and $x_i\le Z$. An endpoint can be the next start.
* On a set $Y$ of positive integers with $T(Y)\subseteq Y$ and
  $T$ injective on $Y$, take $M=M(X)=\#(Y\cap[1,X])$.
  Let $B_q(U)$ count sites of $Y$ at most $U$ beginning a minimal
  violation of length at most $q$. Take $P=B_q(Z)$.

For the set version put
$s(F)=\limsup_{X\to\infty}\ln(1+F(X))/\ln X$. Then
$$
                  s(M)=\sup_{q\ge1}s(B_q).                    \tag{2}
$$
The same equality holds if $B_q$ counts starts $v$ with
$T^h v>3v$ for some $1\le h\le q$.

In particular, on an escaping orbit where for each fixed $h$
all sufficiently late length-$h$ blocks obey the ceiling,
$M(X)=X^{o(1)}$ and $\sum_i x_i^{-a}$ converges for every $a>0$.
The estimate gives no upper bound for rises starting above $Z$.

## Roadmap

The exponent identity reduces growth on the injective set to
counts of short rises. Those counts still need upper bounds.
