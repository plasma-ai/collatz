---
name: freund_2026_ordinary_collatz_trajectories
title: "Ordinary Collatz trajectories and their arithmetic"
desc: |
  Freund on arrivals, the geometric offset, fixed durations,
  inverse frequencies and word multiplicities. Draft notes.
tags: []
sources: []
created: 2026-12-24T17:58:12Z
updated: 2026-12-25T00:23:32Z
---

# Ordinary Collatz trajectories and their arithmetic

[[_index|..]]

[[freund_2026_ordinary_collatz_trajectories/clock|clock]]: An offset collision with equal durations has an extra factor
of order the inverse square root of the depth.

[[freund_2026_ordinary_collatz_trajectories/clock_moments|clock_moments]]: The power rate at four controls the time to reach the pair.

[[freund_2026_ordinary_collatz_trajectories/distance|distance]]: Meetings with smaller starts suffice to test moment thresholds.

[[freund_2026_ordinary_collatz_trajectories/four|four]]: The harmonic mass at four detects delays.

[[freund_2026_ordinary_collatz_trajectories/maxwell|maxwell]]: At a random endpoint the normalized multiplicity has a
Maxwell distribution in the limit.

[[freund_2026_ordinary_collatz_trajectories/one_date|one_date]]: A reciprocal sum of signs at one date tests the
conjecture. The parity word can grow with the date.

[[freund_2026_ordinary_collatz_trajectories/ray|ray]]: Positive weights count misses or escaping paths.

[[freund_2026_ordinary_collatz_trajectories/reconstruction|reconstruction]]: One table of multiplicities modulo two suffices. A longer
table needs only the support and permits translations.

[[freund_2026_ordinary_collatz_trajectories/rigidity|rigidity]]: A family of composition blocks gives square integrable
offsets above the entropy threshold.

[[freund_2026_ordinary_collatz_trajectories/rows|rows]]: The lower end of the duration range has a fourth-root scale
for the difference of the two sums.

[[freund_2026_ordinary_collatz_trajectories/series|series]]: One odd count on square dates gives a positive series.

[[freund_2026_ordinary_collatz_trajectories/sharp|sharp]]: A strict inequality characterizes the finite moments through
order two.

[[freund_2026_ordinary_collatz_trajectories/solenoid|solenoid]]: A uniform occupied residue has a Rayleigh multiplicity
limit and a two-sided limit law for the gaps under tripling.

[[freund_2026_ordinary_collatz_trajectories/split|split]]: Keeping only ordered pairs with different first gaps gives a
uniform moment of order greater than one.

[[freund_2026_ordinary_collatz_trajectories/supplied|supplied]]: The optimal limiting frequency occurs along one infinite
inverse path from each ternary unit.

***

## Source

Gideon Freund, [*Ordinary Collatz trajectories and their arithmetic*](https://github.com/GettysburgResearch/collatz/blob/f5fd2bf15543c05146dcfd4d0561eea82cfcb07b/research/ordinary-rigidity-20261212/README.md),
December 12, 2026. The linked edition is revision
`f5fd2bf15543c05146dcfd4d0561eea82cfcb07b` of the
[draft submission](https://github.com/GettysburgResearch/collatz/pull/230).
The [guide](https://github.com/GettysburgResearch/collatz/blob/f5fd2bf15543c05146dcfd4d0561eea82cfcb07b/research/ordinary-rigidity-20261212/STATUS.md) separates hypotheses, written arguments
and formal declarations. We use the shortcut map
$T(2x)=x$, $T(2x+1)=3x+2$ on positive integers.

## Reading status

**Claims checked.** The result pages identify the passages used.
These are statements of the written arguments. For the forward
estimates, the comparison at a starting residue and the supply
of strict first visits have separate proofs in the article.
The independent deductions there do not rely on the reported
build or on the truth of the conjecture.

For the offset we use the full Haar probability on the ternary
integers. A gap is the number of bits through the next one.
The article extends the count argument to blocks whose numbers
of ones are specified exactly and gives the joint law of a
common prefix and both durations up to a total variation error.
For the inverse frequencies it proves the counting and dimension
statements from prescribed profiles. The density of the proposed
composition blocks follows separately from the word criterion.

For word multiplicities the source uses a uniform seed in two
coordinates or a prescribed ternary phase on a residue table.
The article treats integer labels and residues together. It
also gives the law at a fixed seed, the cost of changing the
phase on bounded windows at the square root scale and a
bound on how many entire rows may be changed in recovery.

At one date the article gives the error for arbitrary future
words and residue observations under reciprocal weights.
See [[freund_2026_delayed_parity/sampling|the sampling formulas]]
for the corresponding comparison under uniform sampling.
