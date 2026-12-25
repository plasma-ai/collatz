---
name: theory/models_computation/tao_power_rate/L14532_sublinear_exit_samples
desc: |
  Generate exit labels from the first K starts in a box of
  height B. Shift both counts by those of the least generator.
  The reciprocal first-entry masses recover the densities of
  escaping components in absolute sum exactly when K is
  sublinear in B. The sample counts can grow at any rate.
tags: []
sources: []
id: L14532
statement: |
  Use T(2u)=u, T(2u+1)=3u+2 on positive integers. Let
  n,K,B be positive integers tending to infinity with K<=B.
  Run each of 1,...,K to first exit above B or first
  repetition. On exit retain the last site inside. Omit
  repetitions. Let A be the set of distinct retained sites.
  For y in A take the least generating start b_y and its
  duration t_y and odd departure count q_y up to y, excluding
  the departure from y. At index b_y let F sum sqrt(4 pi n)/(cx),
  c=ln(4/3)/2, over all positive odd x first entering A at y
  after 2n+t_y steps with n+q_y odd departures. Allow entry
  at time zero. Other indices have value zero.
  Components use eventual meeting with arbitrary time offsets.
  At the least member of each escaping component let D equal
  its natural density among all positive integers, zero at
  every other index. These densities exist. Along every such
  sequence, sum_(m>=1) |F(m)-D(m)| tends to zero if and only
  if K/B tends to zero. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13778, L13814, L13889, L14423]
created: 2026-12-24T04:09:36Z
updated: 2026-12-24T04:13:21Z
---

# theory/models_computation/tao_power_rate/L14532_sublinear_exit_samples

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14532_sublinear_exit_samples/_proof|_proof]]: Cut at a tilted minimum. A second cut detects earlier
labels on a strict prefix. Sum the prefix over a strip of
count pairs and use the last steps of each generator to
restrict the trits of the suffix. At linear size many
labels admit strict arrivals from above the box.

***

**After shifting both counts by those of the least generator
at each exit, the sample recovers the escaping component
densities in absolute sum if and only if $K=o(B)$.**

## Statement

Use $T(2u)=u$, $T(2u+1)=3u+2$ on positive integers. Let $J_h(x)$
count the odd sites $T^i x$ for $0\le i<h$. Take positive
integers $n,K,B$ with $K\le B$.

Run each of $1,\ldots,K$ until it first exceeds $B$ or first
repeats a site. On exit record the last site $y$ inside the box.
On repetition record nothing. Let $A$ be the set of distinct
recorded sites. For $y\in A$ take the least start $b_y$ recording
$y$, the date $t_y$ at $y$ and $q_y=J_{t_y}(b_y)$.

Write $H(x)$ for the first $h\ge0$ with $T^h x\in A$, infinite
on a miss. The $b_y$ are distinct. Put $c=\ln(4/3)/2$ and
$$
 F(b_y)=\frac{\sqrt{4\pi n}}{c}
   \sum_{\substack{x\ge1\ {\rm odd},\ H(x)=2n+t_y\\
                   T^{H(x)}x=y,\ J_{H(x)}(x)=n+q_y}}\frac1x .
$$
Put $F(m)=0$ elsewhere. Each sum is finite since
$x\le2^{2n+t_y}y$. The sampled starts range over all positive
odd integers, with no required visit to $[1,K]$.

Two integers belong to the same component if their paths meet,
allowing different dates. Each component $E$ has a natural
density $d_E$ among all positive integers. For each component
whose paths tend to infinity put $D(\min E)=d_E$, and put
$D(m)=0$ at every remaining positive integer.

Along any sequence with $n,K,B\to\infty$ and $K\le B$,
$$
           \sum_{m\ge1}|F(m)-D(m)|\to0
                  \quad\Longleftrightarrow\quad K/B\to0 .      \tag{1}
$$

## What it says

For example $K=\lfloor B/\ln B\rfloor$ works even if $n$ grows
much more slowly than $\ln B$. The sum of $F$ then tends to the
density of all escaping starts. When $K/B$ stays bounded below
by a positive constant, a positive amount of mass stays on
indices comparable to $B$, regardless of whether any orbit escapes.

## What it does not give

There is no rate here for convergence to $D$, or estimate forcing
$D$ to vanish. Components entering cycles contribute nothing to
$D$, including any additional cycles.

## What was on file and what is new

[[theory/g2_divergence/L14029_polynomial_peaks_after_a_low_visit/_index|L14029]]
uses the last site inside and a common pair of counts after
requiring a low visit.
[[theory/g2_divergence/L14314_first_hits_of_exit_and_cycle_labels/_index|L14314]]
and [[theory/g2_divergence/L14394_first_hits_from_larger_generating_sets/_index|L14394]]
use first hits of exit landings and cycle minima at one shortcut
date after the scan. L14394 allows generators up to the square
root of the box height and gives power errors.
[[theory/models_computation/tao_power_rate/L14099_strict_arrivals_skipping_a_height_band/_index|L14099 (3)]]
gives a positive limiting hit fraction for all possible exit
landings on strict arrivals in its duration range. Here the
test uses selected sites just before exit.
[[theory/models_computation/tao_power_rate/L14199_recentered_joint_law_of_first_visits/_index|L14199 (2)]]
recenters the duration in a joint local limit under a summable
quota condition across octaves. Here the labels come from actual
exits. Their final words restrict the ternary digits even when
the quota condition gives no uniform estimate. This gives the
sharp generator threshold at two shifted counts without a
restriction on the relative growth of $n$ and $B$.

**The search behind "new".** The search on 2026-12-24 covered
the ledger, theory, research and library pages for “exit labels”,
“generating sets”, “recentered joint”, “sublinear quota” and
“first hits from”. The comparison concerns the corpus only.
There was no literature search.

## Standing

Author-recorded at tier 0. The statement and argument come
from working notes on first arrivals at exit labels. A separate
GPT-family reader checked the threshold and the loss from earlier
labels. Independence from the writers of the notes and the card
author is unverified. The card author derived the bounds for
strict arrivals in an octave, the removal of earlier hits and
the linear obstruction in the [proof](_proof.md). The four
inputs below are taken at tier 0 without repeating their proofs.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (a) and (b)]]
identifies the density of an invariant set with the mass of
its tilted minima.
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814 (1) and proof §§3 to 5]]
gives the normalization and the estimate with prescribed
binary and ternary digits.
[[theory/g0_cycles/L13889_distinct_odd_product/_index|L13889]]
bounds the correction product through first entry.
[[theory/g2_divergence/L14423_first_visit_variation_by_minimum/_index|L14423, proof (6)]]
supplies the strict arrival error tail including periodic targets.

## How to verify

Check the factor for odd starts in the central estimate and
the sum over a strip of count pairs. For an earlier hit, check
that the second cut determines both prefix counts even if its
duration is zero. In the converse check that all intermediate
sites after the chosen odd parent stay above the box until entry.

## Roadmap

The threshold in (1) is settled at the stated standing. An upper
bound making the total mass vanish along one sublinear sample
sequence would exclude escape.
