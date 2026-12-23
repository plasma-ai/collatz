---
name: theory/g2_divergence/L14314_first_hits_of_exit_and_cycle_labels
desc: |
  At every shortcut date from 2X onwards, reciprocal first-hit
  masses approximate the tilted-minimum allocation to exits and
  cycle minima from small starts. Each label retains almost all
  its allocation even below the total error. The first-hit sum
  requires no prior visit to [1,B].
tags: []
sources: []
id: L14314
statement: |
  Use T(2v)=v, T(2v+1)=3v+2 on positive integers.
  For integer X>=2 put B=floor(X^(1/100)), N=2X and
  c=ln(4/3)/2. From each z<=B run to the first exit
  above X or the first repeated site, whichever occurs first.
  Let b_X(z) be the landing site on exit or the least site on
  the cycle on repetition, omitting the label 1. Take the set
  A_X of distinct retained labels. Let pi be the limiting law
  for uniform positive starts x through a growing cutoff of
  T^i x at the first global minimum of 2^(i/128) T^i x.
  For y in A_X put P_X(y)=sum_(z<=B,b_X(z)=y) pi(z).
  From all positive x, including a possible hit at time zero,
  let F_n(y) sum 1/x on first hits of A_X at y at date n,
  and r_X(y) be the natural density of first hits at y
  without a date restriction. These densities exist. In
  the sum of absolute masses on A_X, as X tends to infinity,
  sup_(n>=N) norm_1(F_n/c-P_X) + norm_1(r_X-P_X)
  + sum_(n>N) norm_1(F_n-F_(n-1)) = O(X^(-0.00046)).
  For an absolute C, all large X, every n>=N and y in A_X,
  min(F_n(y)/c,r_X(y)) >= (1-C X^(-0.0105)) P_X(y).
  [map: positive shortcut T]
status: proved
tier: 0
depends_on: [L13778, L14006, L14183]
created: 2026-12-23T00:40:01Z
updated: 2026-12-23T01:03:31Z
---

# theory/g2_divergence/L14314_first_hits_of_exit_and_cycle_labels

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14314_first_hits_of_exit_and_cycle_labels/_proof|_proof]]: Subtract each visit at its next visit. Bound the remaining
large minima by parity counts. To control an earlier label
on the way to a small minimum, use both the climb to the label
and the time needed to descend from it.

***

**Small starts select a finite set of targets. First hits from
all positive starts recover the tilted-minimum mass assigned to
these targets, with a relative lower bound at every target.**

## Statement

Use $T(2v)=v$, $T(2v+1)=3v+2$ on the positive integers. For an
integer $X\ge2$ put
$$
 B=\lfloor X^{1/100}\rfloor,\qquad N=2X,\qquad c=\tfrac12\ln(4/3).
$$
From each $1\le z\le B$ stop on the first exit above $X$ or
the first repetition. On exit let $b_X(z)$ be the landing site
above $X$. On repetition take the least site of the cycle.
Omit the label $1$. Write $A_X$ for the set of distinct labels
left.

For a positive start $x$ take the site $T^i x$ at the earliest
minimum of $2^{i/128}T^i x$ over $i\ge0$. Write $\pi$ for its
limiting distribution on uniform starts through a growing
cutoff. At $y\in A_X$ set
$$
                  P_X(y)=\sum_{\substack{z\le B\\b_X(z)=y}}\pi(z).
$$
Let $\tau(x)$ be the first $i\ge0$ with $T^i x\in A_X$, infinite
on a miss. Define
$$
 F_n(y)=\sum_{\substack{x\ge1,\ \tau(x)=n\\T^n x=y}}\frac1x,\qquad
 r_X(y)=\lim_{U\to\infty}\frac1U
     \#\{1\le x\le U:\tau(x)<\infty,\ T^{\tau(x)}x=y\}.
$$
The sum is finite since $x\le2^ny$ on this event. The limit
exists for each fixed $X$. Use $\|f\|_1=\sum_{y\in A_X}|f(y)|$,
zero on an empty set. As $X\to\infty$,
$$
 \sup_{n\ge N}\|F_n/c-P_X\|_1+\|r_X-P_X\|_1
     +\sum_{n>N}\|F_n-F_{n-1}\|_1
       \ll X^{-0.00046}.                                      \tag{1}
$$
There is an absolute $C$ such that for all sufficiently large
$X$, all $n\ge N$ and all $y\in A_X$,
$$
       \min\{F_n(y)/c,r_X(y)\}
          \ge (1-CX^{-0.0105})P_X(y).                         \tag{2}
$$

## What it says

The same date works for the entire set. The first-hit sum
requires no prior visit to $[1,B]$. Even if the allocation to
one label is smaller than the error in (1), the proportion
lost at that label tends to zero by (2).

## What it does not give

An exit may come from an orbit that later reaches one. The
rate concerns the allocation in the current box and gives
no rate to the density of escape. The variation in (1) sums
successive differences. No summability of the distances to
the limiting row is asserted.

## Comparison

L14029 counts paths after a low visit and prescribes both
the duration and the odd count. It records the site before
exit. L13901 takes differences of masses of all arrivals.
L14192 transports masses after discarding early exits.
L14183 gives the limit for each fixed target set. Here the
target set varies with $X$ and the estimates concern the
first entrance to that whole set at a single shortcut date.

## Standing

Proved, tier 0, recorded by Plasma AI. The statement and argument
come from working notes on first entry at exit and cycle labels.
Two Astra readers independent of the writer and the card's
author separately reconstructed and challenged the signed
subtraction and the loss at an earlier exit. The card's author
derived (1) and (2) from the following tier 0 inputs, using
their stated estimates and indicated proof sections without
rederiving the underlying results.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (a)]]
gives the law $\pi$, its support and the uniform lower mass
there.
[[theory/g2_divergence/L14006_first_entry_clocks/_index|L14006]]
supplies the strict arrival estimates and the subtraction
at the next visit in (5) to (7) of its proof.
[[theory/models_computation/tao_power_rate/L14183_first_entries_by_residue_class/_index|L14183]]
identifies the limit at each label for a fixed finite set.

## How to verify

In the [proof](_proof.md) follow a visit to its next visit,
which can have a different label. Check the two integer
inequalities in the parity count by repeated squaring. In
the relative estimate count the first interfering label
only, and use the lower bound on the time from it back to
the minimum. No search over orbits is needed.

## Roadmap

The estimates hold from date $2X$ onwards. They leave open
whether a fixed small minimum contributes to a new exit
at every large cutoff.
