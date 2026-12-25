---
name: bobcik_2026_uniform_exact_depth_limits/histories
title: "The signed estimate for block counts"
desc: |
  One new block can be compared with fresh trials in
  the sum of errors over all histories.
tags: []
sources: []
created: 2026-12-25T01:52:17Z
updated: 2026-12-25T03:00:55Z
---

# The signed estimate for block counts

[[bobcik_2026_uniform_exact_depth_limits/_index|Source digest]]

***

**Read status: claims checked.**
[Section 3](https://github.com/bbobcik/math/blob/7aa647d80a7b70e6ba23ce9533d330799cb1690b/collatz/uniform-limits/paper/histories.tex#L7-L73)
considers the full tree of inverse words. Start at a signed
integer $y$. The next move takes $z$ to $2z$ or, when
integral, $(2z-1)/3$. Give mass $(3/4)^m$ to every word
of length $m$. Relative to independent bits of bias $1/4$,
this is the density of one residue class of $y$ modulo
$3^i$, where $i$ is the number of ones. The successive
digits are determined when the corresponding ones appear.

Fix $B=2^{60}$ and $t=(l+1)B$. Mark the increment of this
density at digit $j+1$ if the corresponding one arrives
during the last block. Multiply by any test of the cumulative
counts at $B,2B,\ldots,t$ bounded in modulus by one.
Lemma 3.1 bounds the absolute expectation under the trials by
$$
                C\exp(-c\ln^2(4+j+t)).
$$
The test can choose a separate sign at every history. After
summing over digits this controls the sum of absolute errors
when the last block is replaced by trials. The comparison
permits nonunit roots.

The [proof in Appendix A](https://github.com/bbobcik/math/blob/7aa647d80a7b70e6ba23ce9533d330799cb1690b/collatz/uniform-limits/paper/signed.tex)
uses the cancellation from [singletaps](https://github.com/singletaps/collatz-inverse-tree-growth/blob/abebb367e66a9bc160b644778bf053689e194212/cprime/GroupRecovery.lean#L46-L62).
The required quantitative witness occurs in the proof
of [visible_of_recovery](https://github.com/singletaps/collatz-inverse-tree-growth/blob/abebb367e66a9bc160b644778bf053689e194212/cprime/RawVisible.lean#L15-L37).
Bobčík retains the rate in
[quantitative_bins](https://github.com/bbobcik/math/blob/625f9cfc718d1ed26bb6d9f883a3d52fb000d2ab/collatz/marked/Marked/Estimates.lean#L31-L61)
and bounds the two parts of a count event separately in
[marked_estimate](https://github.com/bbobcik/math/blob/625f9cfc718d1ed26bb6d9f883a3d52fb000d2ab/collatz/marked/Marked.lean#L14-L26).
The final estimate on the size of a level in Conjecture C′
by itself gives no bound with an arbitrary test.

A stronger conclusion holds on histories of small coverage.
Use the definitions and constants of [Appendix A](https://github.com/bbobcik/math/blob/7aa647d80a7b70e6ba23ce9533d330799cb1690b/collatz/uniform-limits/paper/signed.tex#L11-L33).
In the proof above set the test to the indicator of
$\mathcal C_H<\delta\ln^2(t+2)$ for $\delta<\sigma/(4C_0)$.
The [bound before summing with signs](https://github.com/singletaps/collatz-inverse-tree-growth/blob/abebb367e66a9bc160b644778bf053689e194212/cprime/RawBinSum.lean#L51-L57)
has zero contribution from every selected bin. Its left
side is a sum of [nonnegative terms](https://github.com/singletaps/collatz-inverse-tree-growth/blob/abebb367e66a9bc160b644778bf053689e194212/cprime/RawActual.lean#L13-L14)
over count histories and primitive frequencies.
For each digit $j$ sum over histories with
$M_{t-B}\le j<M_t$. Each term is the probability of
the count class times the [modulus of its mean
character](https://github.com/singletaps/collatz-inverse-tree-growth/blob/abebb367e66a9bc160b644778bf053689e194212/cprime/RawFactor.lean#L56-L75) at the offset.
The total on these histories is
$O_H(\exp(-c\ln^2(4+j+t)))$, with $c$ independent of
the scale $H$. A character evaluated at the chosen root
has modulus one, so the root can now vary with the
history. This conclusion uses the intermediate estimate
before the triangle inequality in the signed proof.

For a full word of length $s$, the [high count estimate](https://github.com/singletaps/collatz-inverse-tree-growth/blob/abebb367e66a9bc160b644778bf053689e194212/cprime/HighSections.lean#L37-L44)
at digit cutoff $s$ uses the [density for legality](https://github.com/singletaps/collatz-inverse-tree-growth/blob/abebb367e66a9bc160b644778bf053689e194212/cprime/IntervalCost.lean#L11-L13).
It bounds the full tree mass with at least $13s/50$
ones by $\exp(-s/40000)$ for all large $s$ at every root.

An alternative input is the [separated interval bound](https://github.com/bbobcik/math/blob/7aa647d80a7b70e6ba23ce9533d330799cb1690b/collatz/uniform-limits/paper/signed.tex#L92-L115).
For one high interval consisting of the entire word,
both gaps are empty. When the interval is allowed,
the integral over that event of the absolute stopped
increment is $O(\exp(-t/40000))$. In this application
the two scales are fixed.

[Section 4](https://github.com/bbobcik/math/blob/7aa647d80a7b70e6ba23ce9533d330799cb1690b/collatz/uniform-limits/paper/endpoints.tex) uses a single success
to test for a unit, and a full block of successes to test
for $-1$ modulo $3^B$. The manuscript applies the latter
test to an arbitrary number of blocks, then translates
the root separately at each fixed total.
