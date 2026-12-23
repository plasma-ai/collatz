---
name: theory/g2_divergence/L14426_dyadic_arc_energy_at_later_deadlines
desc: |
  Under a permanent miss, Fourier energy on each fixed arc
  has exponent at least 2401/3000 in the upper limit for
  dyadic deadlines at least 100k with bounded positive
  increments. At selected scales the lower bound has exponent
  2401/5401 without any condition on increments.
tags: []
sources: []
id: L14426
statement: |
  Use T(2x)=x, T(2x+1)=3x+2 on positive integers. Write tau(n)
  for the first date at one, including zero, infinite on a miss.
  Fix a nonempty open arc I in R/Z with normalized circle measure
  dt. For positive integers k,h put N=2^k and E(k,h) equal to
  the integral over I of the squared modulus of the sum of
  exp(2 pi i n t) over N<=n<2N with tau(n)>h. Let C(k,h,d)
  count pairs n,n+d in this block with exactly one tau>h.
  Assume a fixed positive start never reaches one. For any
  integer deadlines h_k>=100k with 1<=h_(k+1)-h_k<=D eventually
  for fixed positive integer D, limsup E(k,h_k)/N^(2401/3000)>0.
  For every sufficiently large Q with a reduced p/Q satisfying
  abs(log_2(3/2)-p/Q)<1/Q^2, take Q^2<=N<2Q^2. Uniformly over
  all integers h>=100k, E(k,h) is at least a positive constant
  times N^(2401/5401). Both conclusions also hold for C in
  place of E for each fixed positive integer d. Constants and
  thresholds in the second bound may depend on the missed
  start and the arc or spacing. [map: positive shortcut T]
status: proved
tier: 0
depends_on: [L14367]
created: 2026-12-23T03:06:34Z
updated: 2026-12-23T03:18:23Z
---

# theory/g2_divergence/L14426_dyadic_arc_energy_at_later_deadlines

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14426_dyadic_arc_energy_at_later_deadlines/_proof|_proof]]: Weight odd predecessors and stop at a size or depth cutoff.
Compare the two deadlines in both directions for the upper
limit. At an approximant scale, lift predecessors from a
smaller interval to separate their phases.

[[theory/g2_divergence/L14426_dyadic_arc_energy_at_later_deadlines/evidence/_index|evidence/]]: Exact lift and weight calculations for 4374 units modulo
the eighth power of three. The minimum expansion after
rounding gives the exponent for the inverse tree.

***

**If one positive start never reaches one, every fixed frequency
arc carries large energy from the starts still missing one by
the deadline. The same two bounds hold for disagreements at
any fixed spacing.**

## Statement

Use $T(2x)=x$ and $T(2x+1)=3x+2$ on positive integers. Write
$\tau(n)=\inf\{j\ge0:T^j n=1\}$, with $\inf\varnothing=\infty$.
For a fixed nonempty open arc $I\subset\mathbb R/\mathbb Z$
and $N=2^k$ put
$$
 E_{I,h}(N)=\int_I
 \left|\sum_{\substack{N\le n<2N\\ \tau(n)>h}}
   \exp(2\pi i n t)\right|^2\,dt ,
$$
with full circle measure one. For fixed integer $d\ge1$ put
$$
 C_{k,h}(d)=\#\{N\le n<2N-d:
    [\tau(n)>h]\ne[\tau(n+d)>h]\}.
$$

Suppose a fixed positive integer $x$ never reaches one.

**Consecutive scales.** For integer deadlines $h_k\ge100k$
with $1\le h_{k+1}-h_k\le D$ eventually for a fixed positive
integer $D$,
$$
 \limsup_{k\to\infty}\frac{E_{I,h_k}(2^k)}{2^{2401k/3000}}>0 .
$$

**Selected scales.** For each sufficiently large denominator
$Q$ of a reduced fraction $p/Q$ with
$|\log_2(3/2)-p/Q|<Q^{-2}$, take the unique $k$ with
$Q^2\le 2^k<2Q^2$. Then uniformly for all integer $h\ge100k$,
$$
 E_{I,h}(2^k)\gg_{I,x}2^{2401k/5401}.
$$
No comparison with any other deadline is required. The
convergents of $\log_2(3/2)$ give unbounded such denominators.

Both bounds hold with $C_{k,h}(d)$ in place of $E_{I,h}(2^k)$,
with dependence on $d$ in place of $I$.

## What it says

Under a permanent miss at $h_k=100k$, both the energy and
the count have infinite upper limit after division by
$2^{4k/5}$. At the selected scales even their respective
infima over $h\ge100k$, divided by $2^{4k/9}$, tend to
infinity. These follow from
$2401/3000>4/5$ and $2401/5401>4/9$.

In particular an eventual $O(2^{4k/5})$ upper bound for just
one fixed spacing at $h_k=100k$ would imply convergence.
An upper bound of this order on one fixed arc would also
suffice. The [comparison in Section 5](_proof.md) passes
between these two tests, possibly changing the spacing.

## What it does not give

The upper limit with the larger exponent gives no lower
bound at a prescribed scale.
The second bound uses selected scales only. The proof gives
no converse under convergence for a prescribed finite
deadline and no estimate for shrinking arcs.

## What was on file and what is new

[[theory/g2_divergence/L14367_arc_energy_of_finite_misses/_index|L14367]]
gives a logarithmic lower bound, or $N^{10/143}$ with L328,
on **every** sufficiently large integer block $[N,2N)$ for
all $h\ge\lceil3\log_2 N\rceil$. Here the larger powers use
later deadlines and dyadic blocks. The proof counts unit
predecessors with a finite weight calculation, then compares
consecutive scales in both directions or lifts a smaller
sample at one selected scale. Neither estimate needs L328.

[[theory/models_computation/tao_power_rate/L13875_ordered_pair_comparison/_index|L13875]]
compares unequal output pairs at fixed spacings up to an
absolute error. [[theory/g2_divergence/L14055_rare_heads_and_neighbor_energies/_index|L14055]]
controls marks on surviving pairs and differences of truncated
hitting times. [[theory/models_computation/tao_power_rate/L14366_directed_changes_on_one_progression/_index|L14366]]
uses a common size ceiling or permanent labels. The counts
here use a common time deadline. A stronger lower bound for
disagreements at every fixed spacing at that same deadline
would transfer to every arc by Section 5. A bound for permanent
labels alone would still require control of late arrivals.

**The search behind "new".** A corpus search on 2026-12-23
covered the ledger, theory, research and library cards for
“arc energy”, “deadline miss”, “fixed spacing”, “dyadic
disagreement”, “2401/3000”, “2401/5401” and “7474427107”.
The comparison is internal. No outside literature search
was made.

## Standing

Proved, tier 0. The statement and argument come from working
notes on finite deadlines across dyadic intervals. Two
Astra readers examined the notes and reran the weight
calculation separately from this writeup. No independence
from the original writers is assumed. The card author derived
the inverse tree estimate, the two comparisons of deadlines,
the selected-scale estimate and the fixed-spacing bounds,
and checked the certificate with a separate implementation.
No independent verification record is filed.

**Dependency roles.**
[[theory/g2_divergence/L14367_arc_energy_of_finite_misses/_index|L14367]]
at tier 0 supplies the periodic partition and the reduction
to a single step function on units in Sections 1 to 3 of its
proof. These intermediate results are used as stated. The
rotation argument of its Section 5 is given here with the
spacing from $p/Q$.

## How to verify

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L14426_dyadic_arc_energy_at_later_deadlines/evidence/main.py
~~~

The [[theory/g2_divergence/L14426_dyadic_arc_energy_at_later_deadlines/evidence/_index|finite check]]
covers the weight update, exponent loss and discount. In
the [proof](_proof.md) check that different leaf depths give
distinct sites, that the extra time to the common site covers
the deadline increment, and that the phase spacing after
lifting is measured at the smaller scale.

## Roadmap

It would suffice to show $C_{k,100k}(1)=O(2^{4k/5})$.
The inverse calculation supplies both labels under a miss.
It gives no upper bound of the required order on their changes.
