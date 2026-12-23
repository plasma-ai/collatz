---
name: theory/models_computation/pair_trace/L14467_ordered_windows_by_distinct_images
desc: |
  The ordered endpoint inequality holds at every length
  on the first 29 strips, covering all windows through 49
  steps. A separate sufficient condition for uniform decay
  uses the number of distinct images of an initial interval.
tags: []
sources: []
id: L14467
statement: |
  For positive shortcut T let h_n(x) be the largest odd
  count of an n-step arrival from a positive integer at x.
  Let V_n(R)=sum_{1<=x<=R}4^{h_n(x)}.
  For integers n>=1, 0<=h<=n with
  U=3^h/2^n>1 put j=ceil(log_2 U) and R=ceil(jU)-1.
  Then V_n(R)<4^h for j<=29, hence for all eligible h
  through n=49. Also for integers X>=1 and n>=16 the
  number of images T^n(m) from 1<=m<=X is at most
  197X/1000+33000. Let t(m) be the first hit of one,
  infinite if absent, and b(s)=1-s log_4 3. The maximum
  of V_n(R)/4^h over all eligible h tends to zero if
  t(m)=o(m^{b(1)}). Under L14098 with its finite-place
  rational Subspace Theorem and integer checks the same
  limit holds if t(m)=O(m^{b(906311/1000000)}).
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L14098]
created: 2026-12-23T04:47:24Z
updated: 2026-12-23T04:56:43Z
---

# theory/models_computation/pair_trace/L14467_ordered_windows_by_distinct_images

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L14467_ordered_windows_by_distinct_images/_proof|_proof]]: Count overlaps of ternary progressions after 16 steps.
Apply the bound to cumulative counts of endpoints by
deficit from the tested height. A separate argument
gives uniform decay assuming a hitting time bound.

[[theory/models_computation/pair_trace/L14467_ordered_windows_by_distinct_images/evidence/_index|evidence/]]: Check the progressions at step 16, the image estimate,
all 5051 short windows and the transition to late dates.

***

**At every length, the sum of the endpoint weights is less
than $4^h$ whenever $1<3^h/2^n<2^{29}$.**

## Statement

Take $T(2v)=v$, $T(2v+1)=3v+2$ on positive integers. Write
$o_n(m)$ for the number of odd inputs in $n$ steps and put
$$
 h_n(x)=\max_{T^n(m)=x}o_n(m),\qquad
 V_n(R)=\sum_{1\le x\le R}4^{h_n(x)}.
$$
For integers $n\ge1$ and $0\le h\le n$ with $U=3^h/2^n>1$
write $j=\lceil\log_2 U\rceil$ and $R=\lceil jU\rceil-1$.
Then
$$
 V_n(R)<4^h\qquad(1\le j\le29).
$$
This covers every eligible $h$ for $n\le49$. The image
bound used here holds for every integer $X\ge1$ and $n\ge16$,
$$
 \#T^n(\{1,\ldots,X\})\le197X/1000+33000.
$$

Let $t(m)$ be the first time the orbit of $m$ hits one,
infinite if absent. Write $b(s)=1-s\log_4 3$. Then
$$
 \lim_{n\to\infty}\max_{0\le h\le n,\ 3^h>2^n}
           4^{-h}V_n(R)=0
$$
if $t(m)=o(m^{b(1)})$. Under L14098 the limit also holds
if $t(m)=O(m^{b(906311/1000000)})$.

## What it says

The strip number $j$ records the size of the multiplier.
The [proof](_proof.md) counts distinct endpoints of small
sources exactly. For the other endpoints it bounds how many
can arise from each initial interval of sources. Mergers by
step 16 suffice for the finite coefficient. An asymptotic
image bound permits a larger exponent in the sufficient
hitting time condition.

## What it does not give

The full
[[theory/models_computation/pair_trace/L7785_ordered_endpoint_window/_index|L7785 inequality]]
remains open. Neither hitting time bound is proved here.
The limit alone would leave possible finite exceptions.
The sufficient exponents need not be optimal.

## What was on file and what is new

The [[research/spine_potential/fixed_source_phase_discrepancy/bit_pressure|ordered window calculation]]
tests 35 windows through date 12. Its phase term can be
positive, so ignoring that term in an induction does not
give the desired bound.
[[theory/models_computation/pair_trace/L14109_ordinary_intervals_for_inverse_maxima/_index|L14109]]
controls weighted means on intervals longer than these
windows at large dates. Here the first 29 strips hold
without a date cutoff. The sufficient conditions concern
all strips together.

**The search behind "new".** A search on 2026-12-23 covered
the ledger, theory and research pages and library cards for
L7784, L7785, ordered endpoint window, $V_n(R_{n,h})$ and
26 infinite strips. A ledger comparison of distinct images
and common schedules led to L13799 and L14098. No literature
search was made.

## Standing

Proved at tier 0. The split by source size and the first
hitting time condition come from working notes on twelve
strips. A separate GPT-6.2-Astra reader checked those notes
including the shell sum. A second set of notes with a
separate arithmetic audit extends the strip calculation to
26 by counting terminal residue classes. The model of that
auditor is unrecorded here. Independence of these readers
from the original writers is unknown. The card author
derived the argument below using images at step 16, checked
all 29 strips and derived the implication using L14098.
The earlier readings did not cover these arguments.

**Dependency roles.** Only the last hitting time implication
uses [[theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/_index|L14098]]
at tier 0, with its finite-place rational Subspace Theorem
and three integer checks. Its common schedule exponent
applies with all corrections zero. The other results use
only elementary estimates and the finite checks here.

## How to verify

Check the intersections of output progressions, the strict
window endpoint and the summation over cumulative counts
in the [proof](_proof.md). The
[integer and rational checks](evidence/_index.md) evaluate
the progressions and every short window. For the limit,
check the two cutoffs in the sum over sources.

## Roadmap

To increase the strip range, bound the image counts by
odd count jointly with the short source calculation.
The asymptotic estimate by itself permits an exceptional
source whose multiplier continues to grow.
