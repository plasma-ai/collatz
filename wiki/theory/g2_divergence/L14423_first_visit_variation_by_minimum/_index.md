---
name: theory/g2_divergence/L14423_first_visit_variation_by_minimum
desc: |
  For targets with subexponential fibers under shortcut iterates,
  the variation of reciprocal first visits is summable in powers
  below one even after splitting by the exact minimum. Two clocks
  admit the same bound after a shift. Even O(V^0.87) targets in
  every interval of length V can give divergent variation.
tags: []
sources: []
id: L14423
statement: |
  Use T(2v)=v, T(2v+1)=3v+2 on positive integers and binary logs.
  Fix B(j)>=1 with log B(j)=o(j). Take one target set Y with
  #{y in Y with T^j y=v}<=B(j) for all integers j>=0,v>=1.
  On the first visit to Y, possibly at zero, record the site y
  and exact minimum w from the start through entry inclusive.
  For each y,w sum 1/x over such positive starts x at shortcut
  date n in F_(y,w)(n) and at total cost n in C_(y,w)(n).
  Costs per odd and even departure are fixed coprime integers
  P>=0 and Q>=1 respectively. Omit misses, use zero for negative
  indices and put Delta f(n)=f(n)-f(n-1). Write theta=log 3,
  b=(P-Q)/theta, a=Q+b, r=(P+Q)/2 and k=floor(an+b log(y/w)).
  With the common schedule image exponent alpha<0.906311 of
  L14098, for max(alpha,1/2)<s<p<=1 and D>=1 the sum over
  w>=D, y in Y and n>=0 of
  |Delta F_(y,w)(n)|^p + |Delta C_(y,w)(n)|^p
  + |r C_(y,w)(k)-F_(y,w)(n)|^p
  is O_(B,s,p,P,Q)(D^(s-p)). The numerical exponent uses the
  finite-place rational Subspace Theorem and the three integer
  vector bounds of L14098.
  Separately put h=theta-2/3 and lambda=2theta/3. There is one
  set Y of positive integers prime to six with O(V^(h/lambda))
  members in every interval of V>=1 consecutive integers,
  h/lambda<0.87, for which U_y(n)=sum_w F_(y,w)(n) satisfies
  sum_(y in Y,n>=0) |Delta U_y(n)|^p=infinity for every 0<p<h,
  including p=0.91. For D=2^m with m tending to infinity
  through multiples of three, the sum over w>=D, y in Y and
  n>=0 of |Delta F_(y,w)(n)| is at least D^(h-1-o(1)),
  so is not O(D^(-0.093689)). [map: shortcut T]
status: proved
tier: 0
depends_on: [L14003, L14006, L14098]
created: 2026-12-23T03:03:32Z
updated: 2026-12-23T03:18:23Z
---

# theory/g2_divergence/L14423_first_visit_variation_by_minimum

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14423_first_visit_variation_by_minimum/_proof|_proof]]: Count tilted minima by rewinding short visits from a
common image date. Update the ordinary minimum when
subtracting the next visit. Parity words above a line
give a sparse set with divergent variation.

***

**Bounding how many targets merge at one date controls the
variation of first visits. A set can have few targets in
every interval and still violate the variation bound.**

## Statement

Use $T(2v)=v$, $T(2v+1)=3v+2$ on positive integers, with
$\log=\log_2$ and $\theta=\log 3$. Fix a function $B(j)\ge1$
with $\log B(j)=o(j)$. Suppose $Y$ is a set of positive
integers satisfying
$$
 \#\{y\in Y\mid T^j y=v\}\le B(j)
 \qquad(j\ge0,\ v\ge1).                                      \tag{1}
$$
For each positive start $x$ that hits $Y$, let $t$ be its
first hit date, allowing $t=0$. Record
$$
             y=T^t x,\qquad w=\min_{0\le i\le t} T^i x.
$$
Fix coprime integers $P\ge0$, $Q\ge1$. An odd departure costs
$P$ and an even departure costs $Q$. For each $(y,w)$ sum $1/x$
over these starts at date $n$ in $F_{y,w}(n)$ and at cost $n$
in $C_{y,w}(n)$. The latter sum includes all durations with
that cost. Omit misses. Use zero on negative indices and write
$\Delta f(n)=f(n)-f(n-1)$. Set
$$
 b=(P-Q)/\theta,\qquad a=Q+b>0,\qquad r=(P+Q)/2,
 \qquad k(n,y,w)=\lfloor an+b\log(y/w)\rfloor .
$$

Let $\alpha$ be the common schedule image exponent of L14098.
For $\max(\alpha,1/2)<s<p\le1$ and $D\ge1$,
$$
 \sum_{\substack{w\ge D,\ y\in Y\\ n\ge0}}
 \left(
    |\Delta F_{y,w}(n)|^p+|\Delta C_{y,w}(n)|^p
    +|r C_{y,w}(k(n,y,w))-F_{y,w}(n)|^p
 \right)
 \ll_{B,s,p,P,Q} D^{s-p}.                                    \tag{2}
$$
One set $Y$ is used throughout the sum. The bound is uniform
over sets satisfying (1) with the same $B$. L14098 gives
$\alpha<0.906311$ using the finite-place rational Subspace
Theorem and its three integer vector bounds. Thus $p=1$ permits
the bound $O(D^{-0.093689})$.

**Counterexample.** Put $h=\theta-2/3$, $\lambda=2\theta/3$.
There is a single set $Y$ of positive integers prime to six with
$$
        \#(Y\cap I)\ll V^{h/\lambda},\qquad h/\lambda<0.87      \tag{3}
$$
for every interval $I$ of $V\ge1$ consecutive integers, such that
even after forgetting the minimum, $U_y(n)=\sum_w F_{y,w}(n)$
satisfies
$$
 \sum_{y\in Y,\ n\ge0}|\Delta U_y(n)|^p=\infty
 \qquad(0<p<h).
$$
This includes $p=0.91$, for which (2) at $D=1$ would give
a finite sum by subadditivity. On keeping the minimum, for $D=2^m$
as $m$ tends to infinity through multiples of three,
$$
 \sum_{\substack{w\ge D,\ y\in Y\\ n\ge0}}|\Delta F_{y,w}(n)|
       \ge D^{h-1-o(1)}.
$$
This exceeds any constant times $D^{-0.093689}$ eventually.
The construction is elementary.

## What it says

The exact minimum determines the remaining path from its first
occurrence to the first target. The estimate sums over those
minima before any cancellation between them. It allows visits
to different targets on one path, with arbitrary delays between
them. For example, a union of a fixed number of sets on each
of which every iterate is injective satisfies (1).

## What it does not give

The counterexample leaves intact bounded variation at power
one without the minimum for sets satisfying (3). The tail in
(2) allows a contribution from a fixed small minimum at arbitrarily
late dates. It excludes neither escape nor additional cycles.

## What was on file and what is new

L14003 controls first differences on selected escape rays.
L14006 compares the two clocks at power one without splitting
by the minimum, under a power bound on the target count.
[[theory/models_computation/tao_power_rate/L14199_recentered_joint_law_of_first_visits/_index|L14199 (3)]]
keeps the minimum in a joint local limit, summing suprema of
errors over the marks. Here (2) sums powers of differences
over all dates and compares the clocks separately for every
minimum. The example (3) separates the two hypotheses already
for variation on the shortcut clock.

## Standing

Proved at tier 0. The result comes from working notes on
counting starts at a tilted minimum and on sparse target sets.
Two separate Astra readers checked the counting argument,
subtraction and example independently of this writeup. No
independence from the authors of the notes is assumed. The
[proof](_proof.md) derives the estimates and construction
from the indicated inputs. It uses the strict arrival tail
and image bound without rederiving their underlying estimates.

**Dependency roles.**
[[theory/g2_divergence/L14003_odd_and_shortcut_counts/_index|L14003, proof §1]]
bounds the absolute tail in duration at any fixed small tilt.
[[theory/g2_divergence/L14006_first_entry_clocks/_index|L14006, proof §§1 to 3]]
extends the arrival argument to every terminal and supplies the
cost series, subtraction at the next visit and correction bound.
[[theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/_index|L14098]]
bounds the image at a common date. Its numerical exponent uses
the [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
through the image argument and the
[[theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/evidence/_index|three integer vector estimates]].
The library records the theorem's statement as checked.
The resulting thresholds are ineffective.

## How to verify

Check the order of the choices of duration and tilt in the
[proof](_proof.md). Follow a visit at 2 to its next visit at 1
when both are targets. Check the series at zero odd cost and the
sign of the clock shift. For (3), count starting residues on a
translated interval and allow first hits earlier than the date
used to construct each target.

## Roadmap

It remains open how far (1) can be relaxed while retaining
the full sum in (2).
