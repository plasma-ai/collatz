---
name: theory/models_computation/tao_power_rate/L14326_component_sizes_at_the_prefix_peak
desc: |
  The peak through the first tilted minimum separates two ranges
  of component sizes in the shortcut graph cut at height Y. One
  exceptional set of starts works at every cutoff containing the
  start. The peak after the minimum is unrestricted.
tags: []
sources: []
id: L14326
statement: |
  Use T(2v)=v, T(2v+1)=3v+2 on positive integers. For each
  integer Y>=1 keep exactly the arrows with both ends in [1,Y].
  For x<=Y let B_Y(x) be the weak component of x there.
  Let h(x) be the first minimizer of 2^(j/128) T^j x over
  integers j>=0 and let Z(x)=max_(0<=j<=h(x)) T^j x.
  For each fixed 0<epsilon<1/2 there is delta>0 such that
  all but O_epsilon(X^(1-delta)) positive x<=X satisfy
  simultaneously for every integer Y>=x that the size of
  B_Y(x) is at most Y^epsilon if Y<Z(x) and at least
  Y^(1-epsilon) if Y>=Z(x). [map: shortcut T]
status: proved
tier: 0
depends_on: [L13814, L14115]
created: 2026-12-23T00:44:14Z
updated: 2026-12-23T01:03:31Z
---

# theory/models_computation/tao_power_rate/L14326_component_sizes_at_the_prefix_peak

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14326_component_sizes_at_the_prefix_peak/_proof|_proof]]: Count arrivals at a small tilted minimum once the path fits.
Before the peak a large component forces a deep predecessor
with an unusually high odd count. Count these predecessors
over all early exits at once.

***

**For almost every start, the first cutoff at which its component
reaches the size threshold $Y^{1/2}$ is the peak through its first
tilted minimum. The same cutoff works for a whole interval of
exponents.**

## Statement

Use the shortcut $T(2v)=v$, $T(2v+1)=3v+2$ on positive integers.
For an integer $Y\ge1$ keep exactly those arrows $v\to Tv$ with
both ends in $[1,Y]$. Let $B_Y(x)$ be the component of $x\le Y$
after forgetting directions. Define
$$
 h(x)=\min\operatorname*{argmin}_{j\ge0}2^{j/128}T^j x,\qquad
 Z(x)=\max_{0\le j\le h(x)}T^j x .
$$

For every fixed $0<\varepsilon<1/2$ there is $\delta>0$ such that,
except for $O_\varepsilon(X^{1-\delta})$ positive integers $x\le X$,
the following bounds hold **simultaneously at every integer
$Y\ge x$**.
$$
 \begin{aligned}
 |B_Y(x)|&\le Y^\varepsilon &&(x\le Y<Z(x)),\\
 |B_Y(x)|&\ge Y^{1-\varepsilon} &&(Y\ge Z(x)).
 \end{aligned}
$$

## What it says

For every retained $x>1$ and every $\varepsilon<t\le1-\varepsilon$,
the inequality $|B_Y(x)|\ge Y^t$ first holds at $Y=Z(x)$ and
continues to hold at all larger cutoffs. When $Z(x)=x$ the first
range is empty. The score at date zero bounds $h(x)$ by
$\lfloor128\log_2 x\rfloor$, so the peak can be calculated from
a finite prefix. The [proof](_proof.md) counts all early exits
from oversized components together, without summing over cutoffs.

## What it does not give

The exceptional set can contain an individual start missing one.
Several large components could persist. The bounds give no control
on the peak after $h(x)$ or the time to reach one.

## What was on file and what is new

L13824 and L13825 study reciprocal weights and entropy at a cut.
L14187 counts components by reciprocal mass, and L14192 compares
filtered reciprocal masses across cuts. L14115 studies discoveries
by a walk on the finite graph. Here the size counts every vertex
once. One peak computed at the start gives both size bounds with
the same exceptions even for cutoffs chosen after seeing the path.

**The search behind "new".** A search on 2026-12-23 of the ledger,
theory, research and library pages covered weak components, cut
components, component sizes, the first tilted minimum,
$2^{j/128}$, $B_Y(x)$ and $Y<Z(x)$. The comparison is local to
this corpus. No literature search was made.

## Standing

Proved, tier 0, recorded by Plasma AI. The statement and the early
exit argument come from working notes on component sizes. Two
Astra readers independent of the writers and the card author
examined the argument, one deriving the bounds and one testing
uniformity and the endpoints. The card author derived the two
counts from the inputs below. The cited estimates were read at
tier 0 and their proofs were not rederived. The readings of the
notes confer no verification tier.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14115_discovery_in_two_blocks_and_polynomial_peaks/_index|L14115, proof Section 1]]
bounds the number of large heads and the number of paths staying
high at any late date through the first tilted minimum.
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814 (1)]]
counts strict odd arrivals uniformly at a moving odd target
prime to three. Only the unrestricted odd class is used.

## How to verify

For the lower bound check the ratio of the starting range to the
target before discarding late exits. For the upper bound check that
one depth-$k$ predecessor fixes its terminal vertex, which accounts
for fewer than $2^m$ possible starts across all early exits. The
proof requires no computation.

## Roadmap

To control a particular start one would need to remove or locate
the exceptions. The size bounds alone do not force two components
to meet.
