---
name: research/spine_potential/g1_tower_kill_l527/nonlinear_values/compressed_sources/entropy_family
title: A positive-entropy H1 class excluded by local windows
desc: Deep cells with freely chosen shallow fillers alternate with explicitly sized Gaussian windows; H1, entropy and original-bank exclusion hold uniformly.
tags: []
sources: []
created: 2026-10-27T09:17:05Z
updated: 2026-10-27T09:17:05Z
---

# A positive-entropy H1 class excluded by local windows

This is an author-recorded corollary of
[[theory/g1_tower/L3505_local_gaussian_window/_index|L3505]], not an occurrence assertion for arbitrary H1.

Start with ten copies of $1^{10}0$. At stage $i\ge0$, put
$V=i+10$ and let $n$ be the length already written. Append
$J=\lceil n/(6V+2)\rceil$ cells

$$
1^{4V}0W0,\qquad W\in\{10,01\}^V.
$$

Each has length $6V+2$, $5V$ odd letters, $V+2$ even letters and
$V$ free bits. Let $N,S,G$ be the resulting length and its actual
odd/even counts. Choose the least multiple of five $D$ with
$D^2\ge10N$ and $D\ge10V$, put $m=2D/5$, and append the
run-gap window $(D-m,1),(D-m+1,1),\ldots,(D+m,1)$. Repeat.
The length and symbol counts of every stage are independent of the choices.

## H1

A point of remaining depth $u\le V$ in a deep cell run sees the next
deep anchor of depth at least $4V$ within $u+2V+2$ steps. Its future
score is at least $12V-2(u+2V+2)>3u$. Shallow filler runs have
depth at most two and are beaten by the same comparison. Inside a window,
the next anchor has depth at least $D-m\ge6V$ and is only $u+1$
steps beyond a point of remaining depth $u$. At the window's end the
next stage starts at depth $4(V+1)$, which gives the same strict
inequality for $u\le V$. Thus no point of depth at most $V$ in
this stage is pd.

Depths are $O(\sqrt t)$ at absolute time $t$: stage lengths grow
geometrically, $V$ grows linearly in the stage index and
$D=O(\sqrt N+V)$. The discounted future score tends to minus
infinity, so its maxima are attained and pd times recur cofinally.
Their depths therefore tend to infinity. These are formal H1 tapes;
integer realization is not assumed.

## Real bound and exact window surplus

Let $q=2/3$. At a cell start let $P=2^Gq^S$. Its ending mass is
$P2^{V+2}q^{5V}<P/2$. Its total deposit into $f-1$ is at most
$P2^{V+2}q^{4V}<P/2$. Every window run has depth at least ten;
its deposit and ending mass have the same bounds. The initial ten blocks
do too. Summing these contracting chunks proves $f(q)<2$ in the real
numbers, solely as a norm bound.

At the window center, L3505's bounds simplify to

$$
L=S+mD,\qquad
T=S+G+(2m+1)D-\frac{m(m+1)}2+2m.
$$

For the degree, a summand indexed by $k$ in L3505 has degree
$S+mD-m(m+1)/2+mk-k(k-1)/2$, increasing up to $k=m$;
this proves the stated $L$. Since $S\le N$ and $G=N-S$,

$$
T-\frac85L
\ge-\frac35N+\frac{2}{25}D^2+\frac85D
\ge\frac15N+\frac85D\longrightarrow\infty.
$$

Also $6m(2/3)^D\le1$ for $D\ge100$, $m=2D/5$.
For $y=2q^D$, comparison with a geometric series gives
$(1+y)^m-1\le my/(1-my)\le1/2$. L3505 and $3^5<2^8$
therefore force

$$
x_0\ge\frac23\,2^{N/5+8D/5}-2\longrightarrow\infty
$$

for any fixed nonnegative integer realizer, a contradiction. The original
prefix counts $S,G$ remain in $L,T$; none is reset at a stage boundary.

## Entropy and finite checks

The completed next length is at least $18n$ and eventually at most $22n$:
$N=2n+O(V)$, $D=\sqrt{10N}+O(1)$ eventually, and the appended
window has length $8N+O(\sqrt N)$. The new free bits number
$JV\ge n/7$. Eventually, at stage ends their fraction is at least $1/154$.
During the next filler part the inherited fraction is eventually at
least $1/462$, because its length is at most three times the previous
stage length. During its window the newly supplied bits again give
$1/154$. Distinct choices give distinct prefixes. Thus the collection's
lower prefix entropy is at least $1/500$ bit per symbol.

A variant guarantees positive factor entropy for each word. In sufficiently
large stages reserve the first $2^V$ cells to enumerate all $V$-bit
choice strings. There are enough cells since their count grows at least
as $18^i$ divided by a polynomial in $i$, whereas $2^V=2^{i+10}$.
The reserved fraction tends to zero. Every resulting word contains all
length-$2k$ concatenations from $\{10,01\}^k$, for every $k$.
Its factor complexity is at least $2^k$ at length $2k$; monotonicity
extends the resulting entropy lower bound $1/2$ to all lengths.

The first two exact stage parameters are

| $N$ | $D$ | $m$ | $L$ | $T$ | $T-8L/5$ | completed length |
| --- | --- | --- | --- | --- | --- | --- |
| 234 | 100 | 40 | 4200 | 7594 | 874 | 8415 |
| 16847 | 415 | 166 | 84010 | 141513 | 7097 | 155375 |

The [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/compressed_sources/evidence/_index|portable checks]] rebuild these counts and a finite pd census. The
uniform arguments above, rather than those two samples, prove H1 and
nonrealizability. No claim that this class exhausts the remaining H1 words
is made.
