---
name: theory/g2_divergence/L14068_first_contact_through_a_copied_prefix
desc: |
  Transfer the progression densities of first contact
  to least representatives with a sampled continuation.
tags: []
sources: []
id: L14068
statement: |
  Fix a positive integer a and B>=1. Copy its first k shortcut
  parities and append m independent bits of bias log_3 2
  conditioned on nonnegative log gain throughout, optionally
  pinned at an attainable z in [0,C sqrt m]. Condition the
  least positive representative x on x=a mod 3^B. For k tending
  to infinity with k<=kappa(k+m) for sufficiently small fixed
  kappa, the probability that any positive w<x ever visits T^k x
  tends to E_B(a) of L14035. The first contact date through k
  converges in total variation with the incoming word and any
  fixed number of free trits, counting absence separately.
  On good cuts of a minimizing escape as in L14067, the possible
  excess through k+m costs at most the sum in that result
  restricted to odd sources outside the component of a.
  Assume the finite-place rational Subspace Theorem.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13841, L14035, L14065, L14066, L14067]
created: 2026-12-17T17:52:55Z
updated: 2026-12-19T22:09:17Z
---

# theory/g2_divergence/L14068_first_contact_through_a_copied_prefix

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14068_first_contact_through_a_copied_prefix/_proof|_proof]]: Transfer fixed words and exclude witnesses of growing duration
using input congruences and a relaxed survival estimate.

***

Use the shortcut map $T(2v)=v$, $T(2v+1)=3v+2$. Let $J_i$ count
odd departures before date $i$. Put $\theta=\log_2 3$,
$\alpha=1/\theta$, $G_i=3^{J_i}2^{-i}$ and $F_i=T^i/G_i$.

Fix integers $a,B\ge1$ and a constant $C>0$. Copy the first
$k$ departure bits of $a$. Append $m$ independent bits of bias
$\alpha$ conditioned on $\theta J'_l-l\ge0$ for $1\le l\le m$,
where $J'_l$ counts ones in the first $l$ appended bits.
One may also pin $\theta J'_m-m$ at any attainable
$z\in[0,C\sqrt m]$. Put $n=k+m$. Take the least positive integer
$x$ realizing the word, conditional on $x\equiv a\bmod 3^B$.
Let $A_i$ mean that $T^i x=T^t w$ for some positive $w<x$
and **any** integer $t\ge0$. These events increase with $i$.

Write $e_{i,B}(a)$ for the natural density of this contact in
$v\ge1$ with input $a+2^i3^B v$, and $E_B(a)=\sup_i e_{i,B}(a)$
as in [[theory/models_computation/tao_power_rate/L14035_meetings_at_positive_odd_count_differences/_index|L14035]].
There is $\kappa>0$ independent of $a,B$ such that as $k\to\infty$
with $k\le\kappa n$, uniformly over the indicated laws,
$$
 \Pr(A_i)\longrightarrow e_{i,B}(a)\quad(i\text{ fixed}),
 \qquad \Pr(A_k)\longrightarrow E_B(a).                       \tag{1}
$$

Record the first $i\le k$ with contact and the first witnessing
inverse word, ordered by length and then lexicographically with
the even branch first. Record a separate symbol if contact is
absent through $k$. Jointly with $(x-a)/3^B\bmod 3^j$ for any
fixed $j\ge0$, this record converges in total variation.
For the limiting law draw a uniform ternary integer $M$ (independent
uniform digits). At each date $i$ test the inverse words on
$T^i(a+3^B M')$. A word passes if it gives a positive smaller
source eventually on the class of $M$ for positive multiples
$M'$ of $2^i$. The proof specifies the finite precision of each
test. Take the first date and word passing, or absence if none.
In particular the limiting probability of absence is $1-E_B(a)$.

## After the copied prefix

Now impose the additional hypotheses of
[[theory/g2_divergence/L14067_unrestricted_visitors_on_least_binary_representatives/_index|L14067]].
In particular $a$ minimizes $F=\lim F_i$ over positive escapes
and $k$ ranges over good cuts with bad probabilities tending to
zero. Let $\mathcal O_B$ consist of odd positive escaping $p$
whose path never intersects that of $a$ and for which
$F(p)/F(a)=2^s3^{-B}$ for some integer $s$. Then
$$
 \limsup\Pr(A_n\setminus A_k)
       \le \sum_{p\in\mathcal O_B}(F(a)/F(p))^2.                \tag{2}
$$
If there is only one escaping component the same limiting law
therefore holds through $n$. No estimate here forces a smaller
visitor on the actual continuation of $a$.

## Roadmap

The comparison leaves first contact on the actual continuation
undecided.
