---
name: theory/g2_divergence/L14394_first_hits_from_larger_generating_sets
desc: |
  Generate exit and cycle labels from starts through the
  square root of the box height. At one shortcut date the
  first hits recover the mass allocated by tilted minima
  up to a power error. At each generating start prime to
  three with a label, almost all strict arrivals avoid
  earlier labels.
  Decay of the largest exit mass remains open.
tags: []
sources: []
id: L14394
statement: |
  On positive integers put T(2v)=v, T(2v+1)=3v+2. Take integer
  X>=2, B=floor(X^0.01), c=ln(4/3)/2 and any set U containing
  1,...,B and contained in 1,...,floor(sqrt X). From each u in
  U stop on first exit above X or first repetition. Let H be
  the maximum stopping date. Let b(u) be the exit landing or
  the least site on the repeated cycle, omitting 1. Let A be
  the set of distinct retained labels. For y in A sum 1/x in
  F_n(y) over all positive starts first entering A at y on
  date n, including possible entry at zero. Let r(y) be the
  natural density entering first at y without a time limit.
  Let pi be the limiting law for uniform positive starts x
  through a growing cutoff of the site at the earliest global
  minimum of 2^(i/128) T^i x. Put P(y)=sum_(z in U,b(z)=y) pi(z).
  Uniformly as X grows, for integer N>H and D=1+N-H,
  sup_(n>=N) norm_1(F_n/c-P) + norm_1(r-P)
  + sum_(n>N) norm_1(F_n-F_(n-1)) << X^(-0.00046)+D^(-8).
  Norms sum absolute masses over A. Write kappa(u) for the
  limit as h grows of the sum of u/x on T^h x=u with
  T^i x>2^((h-i)/128)u for every 0<=i<h. These limits and
  densities exist, with kappa(u) comparable to 1 for every
  positive u prime to three. Put e=0.0105 for U={1,...,B}
  and e=0.000001 otherwise. With L=1-C(X^(-e)+D^(-8)) for
  an absolute C, every n>=N and y in A satisfy
  min(F_n(y),c r(y))>=L c P(y). Both estimates for P also
  hold on restricting its sum to z<=B. Separately, for each
  u in U prime to three with b(u)=y, we have
  min(F_n(y),c r(y))>=L kappa(u)/u.
  One may take N=ceil(X^0.95) or, with the finite-place
  rational Subspace Theorem and the order-six four-point
  bound used in L14393, N=ceil(X^0.89926), in both cases
  with H=o(N). For U={1,...,floor(sqrt X)}
  and either date, power decay of the largest exit F_N(y)
  is equivalent to a polynomial bound on all orbit peaks.
  From O(X^(-delta)), delta>0, one may take peak exponent
  max(2,1/delta). Empty maxima are zero. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13778, L14006, L14031, L14150, L14183, L14393]
created: 2026-12-23T02:40:15Z
updated: 2026-12-23T05:28:36Z
---

# theory/g2_divergence/L14394_first_hits_from_larger_generating_sets

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14394_first_hits_from_larger_generating_sets/_proof|_proof]]: Transfer the duration tail for strict arrivals past the
last scan. Bound losses to earlier exits by a short
inverse count and a long count in ternary classes.

***

**One date serves all labels, even when the starts used to
generate them range up to $\sqrt X$. At either date below,
each generating start prime to three with a label retains
almost all its own strict arrival mass.**

## Statement

Use $T(2v)=v$, $T(2v+1)=3v+2$ on positive integers. Fix an
integer $X\ge2$ and put $B=\lfloor X^{0.01}\rfloor$ and
$c=\tfrac12\ln(4/3)$. Choose any set of positive integers
$$
 [1,B]\cap\mathbb Z\ \subseteq U\ \subseteq [1,\sqrt X].
$$
From each $u\in U$ stop at the first exit above $X$ or the
first repetition. Let $H$ be the largest of these stopping
dates. Record $b(u)$ as the landing site on exit or the least
site on the cycle on repetition. Omit the label 1. Let $A$ be
the set of distinct retained labels.

For **all** positive starts $x$, let $\tau(x)$ be the first
date in $A$, allowing zero and using infinity on a miss. For
$y\in A$ put
$$
 F_n(y)=\sum_{\substack{\tau(x)=n\\ T^n x=y}}\frac1x .
$$
Let $r(y)$ be the natural density of starts entering first at
$y$ at any finite date. Let $\pi$ be the limiting law for
uniform positive starts through a growing cutoff of the site
at the earliest minimum of $2^{i/128}T^i x$ over $i\ge0$. Put
$$
 P(y)=\sum_{\substack{z\in U\\ b(z)=y}}\pi(z),\qquad
 P_B(y)=\sum_{\substack{z\le B\\ b(z)=y}}\pi(z).
$$

For integers $N>H$ set $D=1+N-H$. Uniformly in $U,N$ as
$X\to\infty$, with the sum of absolute masses as norm,
$$
 \sup_{n\ge N}\|F_n/c-P\|_1+\|r-P\|_1+
 \sum_{n>N}\|F_n-F_{n-1}\|_1
 \ll X^{-0.00046}+D^{-8}.                                    \tag{1}
$$
Define the strict arrival constant
$$
 \kappa(u)=\lim_{h\to\infty}
 \sum_{\substack{T^h x=u\\ T^i x>2^{(h-i)/128}u\ (0\le i<h)}}
       \frac ux .
$$
The limits and densities exist, and $\kappa(u)\asymp1$ for
$3\nmid u$. Put $e=0.0105$ when $U=[1,B]\cap\mathbb Z$ and
$e=0.000001$ otherwise. For some absolute $C$, write
$L=1-C(X^{-e}+D^{-8})$. Whenever $n\ge N$ and $y\in A$,
$$
 \min\{F_n(y),c r(y)\}\ge Lc P(y).                              \tag{2}
$$
Both (1) and (2) also hold with $P_B$ in place of $P$,
keeping the full set $A$ in the first-entry test.
For **each** $u\in U$ with $3\nmid u$ and $b(u)=y$ we also have
$$
 \min\{F_n(y),c r(y)\}\ge L\kappa(u)/u .                        \tag{3}
$$

One may take $N=\lceil X^{0.95}\rceil$. With the finite-place
rational Subspace Theorem and the order-six four-point estimate
used in L14393 one may take $N=\lceil X^{0.89926}\rceil$.
In both cases $H=o(N)$.

For $U=[1,\sqrt X]\cap\mathbb Z$ and either date, put
$M_X=\max_{y\in A,\ y>X} F_N(y)$, zero on the empty set.
Then $M_X\ll X^{-\delta}$ for some $\delta>0$ if and only if
$\sup_{i\ge0}T^i v\ll v^a$ for some $a>0$ on all positive
integers $v$. Given such a $\delta$, one may take
$a=\max(2,1/\delta)$.

## What it says

The gap from the last stopping date controls the time error.
A bound on the lengths of distinct segments inside the box
therefore gives a common observation date without bounding
the size or duration of the incoming paths. In (3) the
generating site may be even and need not minimize its tilted
height. Inequality (2) retains the contributions even at
labels whose mass is much smaller than the error in (1).

## What it does not give

Different first global minima give the disjoint families
used in (2). No such disjointness is assumed in (3), which
is an individual bound. The power error in (1) concerns the
allocation for the current box. It gives no rate of approach
to the density of escape.

## What was on file and what is new

L14029 records a site after a low visit at fixed duration
and odd count. Its peak exponent from power decay is
$\max(100,1/\delta)$. Here the first hit of the entire set
from any start is counted at one duration. Controlling
earlier exits allows the larger generating set and the
exponent $\max(2,1/\delta)$.
[[theory/g2_divergence/L14314_first_hits_of_exit_and_cycle_labels/_index|L14314]]
gives the same error powers for $U=\{1,\ldots,B\}$ and $N=2X$.
L14183 gives the limit for each fixed set without the uniform
comparison to $P$. L14099 (3) gives a positive limiting
fraction hitting the set of all possible exit landings in its
range of durations for odd units. Selecting the labels by their
generating starts makes the loss to earlier hits tend to zero
here.

## Standing

Proved, tier 0. The estimates come from working notes on first
arrivals and the larger set of labels. Separate Astra readers
checked the timing and the earlier exit counts in those
notes independently of this writeup. No independence from
the authors of the notes is assumed. The [proof](_proof.md)
derives the bounds for both allocations by splitting earlier
hits at a variable duration. It takes the strict arrival and
occupation estimates as inputs. The shorter date inherits
the ineffective threshold of the occupation estimate.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (a)]]
gives the law and support of the tilted minima.
[[theory/g2_divergence/L14006_first_entry_clocks/_index|L14006]]
gives the signed first-visit formula and identifies the
strict constants at those minima.
[[theory/models_computation/tao_power_rate/L14031_the_critical_logarithmic_gauge/_index|L14031, proof §1]]
supplies the uniform duration tail and positivity at every
unit for the integer walk.
[[theory/models_computation/tao_power_rate/L14183_first_entries_by_residue_class/_index|L14183]]
identifies the limiting masses of individual labels.
[[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index|L14150]]
gives the elementary timing bound.
[[theory/g2_divergence/L14393_dense_visits_with_capped_corrections/_index|L14393]]
supplies the confined segment bound for the shorter date.

## How to verify

Check the strict duration tail after summing over odd counts.
Count exits from the last visit at or below $\sqrt X$.
For an earlier exit check the short inverse count and then the
spacing in each ternary class. In the latter count fix the
total remaining duration before dropping the exit condition.

## Roadmap

Power decay of the exit maximum remains open. Even such a
bound allows additional cycles.
