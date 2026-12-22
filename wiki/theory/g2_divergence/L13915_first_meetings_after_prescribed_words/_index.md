---
name: theory/g2_divergence/L13915_first_meetings_after_prescribed_words
desc: |
  Equal signed images determine a first meeting law after
  a long rise. Two continuations give arbitrarily delayed
  meetings and a restriction on visits near a least miss.
tags: []
sources: []
id: L13915
statement: |
  Use T(2u)=u, T(2u+1)=3u+2 on positive integers. A unit is
  prime to three. B(d) is the first date on d met by a smaller
  positive unit at any time, or infinity. On a prefix 1^a w
  with w starting in 0, length t, E zeros, a>=4E, equal affine
  images of -1 on prefixes of w give the visitor dichotomy
  below. In [2^M,2^(M+1)) sample d uniformly in 4 mod 27 and
  any class mod 2^p prescribing the prefix, a+t<=p<=M/50.
  With later dates set to infinity, B through a+t has the
  ternary law of the proof to total variation error
  O((2^E(3/4)^(a-E))^2+(3/4)^a+2^(-M/700)), uniformly.
  For w=010000 1^n 01 or 010111 1^n 00, n>=0, as a grows
  the limiting first-contact mass at a+n+8 is respectively
  above .84793 or strictly between .00006254 and .003116.
  The mass strictly between a+2 and a+n+8 tends to zero.
  Separately, for any odd unit v>1 starting with the first
  pattern 1^a 010000 1^n 01, a>=2, T^(a+n+8)v equals
  T^(a+n+6)((v-3)/4). Thus a least unit d missing 1 cannot
  visit such a v below 4d+3.
  [map: shortcut]
status: proved
tier: 0
depends_on:
- L13914
created: 2026-12-16T12:33:09Z
updated: 2026-12-19T22:09:17Z
---

# theory/g2_divergence/L13915_first_meetings_after_prescribed_words

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13915_first_meetings_after_prescribed_words/_proof|_proof]]: Cut a visitor after matching the number of odd steps.
Equal signed images give the possible new dates.
One affine relation permits arbitrary intervening runs.

[[theory/g2_divergence/L13915_first_meetings_after_prescribed_words/evidence/_index|evidence/]]: Check two disjoint witness classes, their reverse stops
and the rational bounds on both delayed masses.

***

**A prescribed number of odd steps can delay first contact with
a smaller unit while the entire segment stays above its start.**

## Statement

Use the positive shortcut $T(2u)=u$, $T(2u+1)=3u+2$.
A unit is a positive integer prime to three. Let $B(d)$ be the
least $k\ge0$ such that $T^k d=T^l y$ for some unit $y<d$ and
$l\ge0$, or $\infty$ if none exists. There is no visitor deadline.

Suppose $d$ begins with $1^a w$, where $w$ starts in zero and
has length $t$, $j$ ones and $E$ zeros, with $a\ge4E$.
Write $\epsilon=2^E(3/4)^{a-E}$. For a word $v$ let $T_v$
apply the indicated affine branches in order, even on rational
arguments of the wrong parity. For the length $s$ prefix $w_s$
of $w$, set
$$
 Q_s=\{|w_s|_1-|v|_1: |v|=s,\ T_v(-1)=T_{w_s}(-1)\}.
$$

* If $Q_t$ contains a negative integer, $B(d)\le a+t$.
  Otherwise every path from a smaller unit to $T^{a+t}d$
  either visits $2^q(3/2)^i(d+1)-1$ for some $q\in Q_t$ and
  $0\le i\le a+q$, or uses strictly more than
  $a+j+\log_2(1/\epsilon)/\log_2(3/2)$ odd steps.
* Sample $d$ uniformly in $[2^M,2^{M+1})$ in $4\bmod27$
  and any class modulo $2^p$ prescribing the prefix, with
  $a+t\le p\le M/50$. Replace all dates after $a+t$ by
  $\infty$. The distribution of $B$ so truncated is within
  $O(\epsilon^2+(3/4)^a+2^{-M/700})$ in total variation
  of the experiment in the proof using one common ternary
  input and the increasing sets $Q_s$.

For any $n\ge0$ in that budget set
$$
 W_n=010000\,1^n\,01,\qquad V_n=010111\,1^n\,00.
$$
As $a$ tends to infinity with $w=W_n$, the fraction first met
at $a+n+8$ tends to a constant above $.84793$. For $w=V_n$
it tends to a constant strictly between $.00006254$ and
$.003116$. In either sample the fraction with
$a+2<B<a+n+8$ tends to zero. The limits are uniform in $n$,
which may grow. Every state from date one through $a+n+8$
is above $d$. The two fractions refer to different binary classes.

**Pointwise consequence.** For any $a\ge2$, if an odd unit
$v>1$ begins with $1^a W_n$, then
$$
 T^{a+n+8}v=T^{a+n+6}((v-3)/4).
$$
The smaller start is a unit. Hence a least unit $d$ missing one
cannot visit any such $v<4d+3$. This consequence has no sampling
or length condition. No occurrence on a particular trajectory
is forced.

## Roadmap

The [[theory/g2_divergence/L13914_first_meetings_on_successive_rises/_proof|proof of L13914]]
gives the initial cut, the estimate for long visits and the
two original family bounds. Its condition on successive rises
permits arbitrarily many zeros. Here the zeros may be consecutive,
with their number bounded in terms of the initial run.

For $n=0$ the [[theory/spine_potential/L1559_guarded_proper_height_cylinders/_proof|same-cofactor family in L1559]]
already gives the partner $(v-3)/4$ for $a\ge3$.
The [[theory/models_computation/L12013_interleaved_source_mergers/_proof|first merger in L12013]]
uses $(3v-1)/4$ with suffix $00011100$ for the same original
word. The insertion permits arbitrary $n$, and the comparison
is against all smaller units at every visitor time.

## How to verify

Check both signs of the integer offset in the proof. For the
distribution check that a single sum over offsets applies to all
prefixes, and verify the two implications for the least date.
For the delayed pair check the penultimate shifts before taking
the union of the two final branches. Run the
[[theory/g2_divergence/L13915_first_meetings_after_prescribed_words/evidence/_index|finite calculation]]
for the residue witnesses and the costs of the four lists.

Author-recorded at tier 0.
