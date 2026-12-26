---
name: research/kills_and_linear_floor/single_ray_counts
title: "Simultaneous counts at a fixed cycle site"
desc: |
  A proposed consequence of the paper's local estimates for lead 5.
  A fixed cycle forces order K/(10^h sqrt(log K)) starts in every
  class at each of a band of odd counts. The upper estimate fixes
  the cycle and leaves the maximum over exits open.
tags: []
sources: []
created: 2026-12-26T02:20:28Z
updated: 2026-12-26T02:20:28Z
---

# Simultaneous counts at a fixed cycle site

[[research/kills_and_linear_floor/_index|..]]

***

[[research/kills_and_linear_floor/open_leads|Lead 5]] reports that a
second positive cycle would force $M_t^*\ge K^{1/4-o(1)}$ on every
sufficiently late row. The local limit for predecessors in the paper
gives a stronger implication. Even after specifying a common odd count
in a central range, each class supplies order $K/(10^h\sqrt{\log K})$
starts at a fixed cycle site. Remove enough complete laps to put the
remaining visit in the range of the local limit. Two choices of how
many laps to remove give matching bounds.

This is a proposed corollary for review. It takes the paper's estimates
below as inputs. The upper bound needed to exclude a second cycle
remains open.

## Fixed exit and common count

Use the shortcut map $T$, and let $O_H(y)$ count odd departures in
the first $H$ steps. Keep the rows of lead 5. Write
$$
 K=3t+1,\quad \theta=\log_2 3,\quad L=\lceil\theta K\rceil,\quad
 u=\log_2 K,\quad b=\lfloor u\rfloor,\quad
 h=\lfloor(\log_{15} b)/2\rfloor,\quad m=10^h.
$$
For $a\bmod m$ let $N_a(x,k)$ count the starts $1\le y\le K$ in that
class with $T^L(y)=x$ and $O_L(y)=k$. When $a=4\bmod 8$ also require
that $y+1\le K$ has the same exit and count. We take $t$ large enough
that $h\ge3$. Put $M_x(k)=\min_a N_a(x,k)$.

Fix a positive cycle of least period $P$ with $Q$ odd departures.
Let $x$ be any one of its sites. Put
$$
 k_c=\frac QP L+\frac{P-2Q}{P(2-\theta)}u,\qquad
 S=\frac{K}{m\sqrt u}.
$$
For each fixed $A>0$, uniformly in every class and every integer
$|k-k_c|\le A\sqrt u$, the proposed estimate is
$$
 N_a(x,k)\asymp S.
$$
All these $k$ lie in $0\le k\le K-2b$ eventually. Throughout the latter
range $M_x(k)\ll S$, and $M_x(k)=o(S)$ along any sequence on which
$|k-k_c|/\sqrt u\to\infty$. The conclusions for the minimum hold
also if it runs over the paired classes alone. Constants may depend
on the cycle and on $A$.

Every cycle site is prime to three. An odd step gives a unit modulo
three, halving preserves it, and a positive cycle has an odd step.
Multiplying the step ratios around the cycle gives $2^P>3^Q$. Thus
$d=P-\theta Q>0$, so $K-k_c=(d/P)K+O(u)$, giving admissibility.
The pair condition costs at most the start $K$ since $8v+4$ and
$8v+5$ both reach $3v+2$ in three steps with one odd departure.

## Two estimates from the paper

Write $\mathcal P_{H,j}(x)$ for all positive starts reaching $x$ at
time $H$ with $j$ odd departures, allowing earlier visits. Write
$w=H-\theta j$. By the theorem
[Local limit at a fixed target, part (2)](../../../paper/parts/p04_backward_tree/predecessor_local_limit.tex#L23-L63),
if $w=u+O(1)$, $j\asymp u$, and $|H-2j|=O(\sqrt u)$, then
$$
 \#\{y\in\mathcal P_{H,j}(x): y\equiv a\bmod m\}
 \asymp \frac{2^w}{m\sqrt u}. \tag{1}
$$
In fact $m=2^h5^h\le 2^{w/2}$ eventually and the initial discrepancy
$|2O_h(a)-h|$ is at most $h=O(\log u)$, using any positive
representative of $a$. Thus the odd part uses only the prime five,
the Gaussian factor is bounded below uniformly in the class, and
$j-O_h(a)\asymp u$. The target constant is positive for fixed $x$.

Forward composition gives $y\le x2^w$. When $H$ is the first visit
to $x$, the [terminal mark bound](../../../paper/parts/p04_backward_tree/first_arrivals_uniform.tex#L36-L48)
also gives an absolute $D_{\ast}>0$ with
$$
 D_{\ast} x2^w\le y\le x2^w. \tag{2}
$$

## Two choices of the number of laps

For a cutoff $W=u+O(1)$ remove $\ell$ laps, where
$$
 \ell=\left\lceil\frac{L-\theta k-W}{d}\right\rceil,\qquad
 H=L-P\ell,\qquad j=k-Q\ell.
$$
Then $W-d<w=L-\theta k-d\ell\le W$. Eliminating $\ell$ gives
$$
 d j=Pk-QL+Qw,\qquad
 d(2j-H)=(2-\theta)P(k-k_c)+(2Q-P)(w-u). \tag{3}
$$
In the central range $\ell$ is eventually nonnegative. By (3),
$j=u/(2-\theta)+O(\sqrt u)$ and $H=2j+O(\sqrt u)$, so (1) applies.

**Lower bound.** Take $W=\log_2(K/(2x))$. Every start counted by
(1) is at most $K/2$. Appending $\ell$ complete laps gives the
required exit and odd count, including the adjacent-start condition.
Since $2^w\asymp K$, this gives $\gg S$ starts per class. Alternatively,
[First-visit supply, T4](../../../paper/parts/p04_backward_tree/first_arrivals_uniform.tex#L71-L103)
with $\zeta=1/4$ supplies this many even with first visit at $H$.

**Upper bound.** Take $W=\log_2(K/(D_{\ast}x))$. Each start counted by
$N_a(x,k)$ first reaches $x$ at $H'=L-P\ell'$ with $j'=k-Q\ell'$
odd departures for some integer $\ell'\ge0$. By (2),
$w'=H'-\theta j'\le W$, which forces $\ell'\ge\ell$. Append
$\ell'-\ell$ complete laps to that first visit. All the starts now
belong to the single set $\mathcal P_{H,j}(x)$, so (1) gives
$\ll S$ per class.

## The minimum away from the center

For arbitrary allowed $k$ first count only starts $y\ge\sqrt K$.
Their first visits have $u/2-\log_2 x\le w'\le W$ with $W$ as in
the upper bound. For each pair $(H',j')$ the
[joint estimate for the reciprocal rows](../../../paper/parts/p04_backward_tree/first_arrivals_uniform.tex#L1298-L1324)
bounds the [sum of reciprocals of starts on that first-visit row](../../../paper/parts/p04_backward_tree/first_arrivals_uniform.tex#L1134-L1140)
by $O(1/\sqrt{w'})$. Hence the number on the pair is
$O(x2^{w'}/\sqrt u)$. The possible $w'$ are spaced by $d$, giving a
total of order at most
$$
 \frac{K}{D_{\ast}(1-2^{-d})\sqrt u}.
$$
Add at most $\sqrt K$ smaller starts and average over the $m$
classes, or the $m/8$ paired classes, to bound the minimum.

Suppose $|k-k_c|/\sqrt u\to\infty$. For fixed $B>0$, the rows with
$w'<u-B$ contribute $O_x(2^{-B}K/\sqrt u)$ among the larger starts.
On the remaining $O_{x,B}(1)$ rows, (3) gives
$|2j'-H'|/\sqrt{w'}\to\infty$. The uniform Gaussian asymptotic in
the same joint estimate at fixed $x$ now gives reciprocal mass
$o(1/\sqrt u)$ per row. Take $K\to\infty$, then $B\to\infty$, and
average as before.

Related arguments in the paper use
[geometric sums along lines of constant cost](../../../paper/parts/p04_backward_tree/arrival_profiles.tex#L150-L242)
and [the odd count at a periodic site](../../../paper/parts/p01_one_random_start/fair_walk_coupling.tex#L830-L917).
Here the invariant along a lap is $Pj-QH$, and the central estimate
holds simultaneously in the growing set of decimal classes.

## Consequence for the single ray

A second cycle supplies a fixed eligible $x\ge3$ on every sufficiently
late row. Even the nearest integer to $k_c$ then gives
$M_t^*\gg S=K^{1-o(1)}$. Thus
$$
 \liminf_{t\to\infty} \frac{10^h\sqrt{\log_2 K}}{K} M_t^*=0
$$
would suffice for [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]].
In particular any fixed power saving on an unbounded set of rows
would suffice.

The central lower bound applies to the control exits $1,2$ as well,
with $k_c=L/2$. See also [Runs of a given charge](../../../paper/parts/p02_two_starts/short_intervals.tex#L1708-L1747)
for the known cycle. An exclusion must use the exit restriction.
Neither the fixed-target local limit nor the sum over laps here
supplies the required upper estimate over moving exits. In particular
the geometric sum loses a factor $1/(1-2^{-d})$ depending on the cycle.
