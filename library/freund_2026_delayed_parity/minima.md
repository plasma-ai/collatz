---
name: freund_2026_delayed_parity/minima
title: "The minimum of an orbit and the excess of odd values"
desc: |
  A count in translated intervals bounds the tail
  of the minimum. The density of misses forces
  a quantitative excess in the parity test.
tags: []
sources: []
created: 2026-12-25T01:26:07Z
updated: 2026-12-25T01:26:07Z
---

# The minimum of an orbit and the excess of odd values

[[freund_2026_delayed_parity/_index|Source digest]]

***

**Read status: claims checked.**
[FLOOR, (1)–(2)](https://github.com/GettysburgResearch/collatz/blob/efcae98dabea40e84f4e789d51dfd77a0c828f80/research/delayed-parity-20261212/slopes/FLOOR.md#L1-L60)
bounds the fraction of positive starts through $X$ with
minimum at least $m$ by $O(m^{-0.08873})$. The minimum
is the same on both clocks. A second estimate concerns
the fraction of starts visiting $y$ and the weighted sum
at a fixed date. As in [FLUX](https://github.com/GettysburgResearch/collatz/blob/efcae98dabea40e84f4e789d51dfd77a0c828f80/research/delayed-parity-20261212/slopes/FLUX.md#L1-L14)
the mass starts at $1/x$ and picks up the factor
$3z/(3z+1)$ at each odd departure from $z$. The sum
allows repeated visits. In the interval and tail estimates
the supremum of this second term over dates is capped at
one for cyclic targets. The [transfer](https://github.com/GettysburgResearch/collatz/blob/efcae98dabea40e84f4e789d51dfd77a0c828f80/research/delayed-parity-20261212/slopes/FLOOR.md#L62-L283)
uses records of the inverse multiplier with a penalty
linear in time on the logarithmic scale.

[GAPS, (1)](https://github.com/GettysburgResearch/collatz/blob/efcae98dabea40e84f4e789d51dfd77a0c828f80/research/delayed-parity-20261212/tensor/GAPS.md#L1-L26) counts the starts
in any interval of $2^L$ positive integers for which the
binary logarithm of the multiplier stays above or at
$-10^{-7}L$. [LAYER, §2](https://github.com/GettysburgResearch/collatz/blob/efcae98dabea40e84f4e789d51dfd77a0c828f80/research/delayed-parity-20261212/tensor/LAYER.md#L53-L76)
uses $300L$ steps and saves $0.08947$ in the exponent.
This gives $O(Y^{0.91053})$ visits of a simple path to any
interval of length $Y$ and the saving $0.08947$ for the
minimum. The finite calculation specifies the parameters
of the multiplier test. The estimates are ineffective.

[GAP, (1)](https://github.com/GettysburgResearch/collatz/blob/efcae98dabea40e84f4e789d51dfd77a0c828f80/research/delayed-parity-20261212/local/GAP.md#L1-L29)
bounds the lower limiting excess of odd values over
one half at the central date. If $\delta$ is the density
of starts missing one, the lower bound contains a positive
constant times $\delta^{21}$. It also contains the sum of
the reciprocal minima of the other cyclic components and
the sum of the inverse squares of the minima of the escaping
components. [Sections 2–3](https://github.com/GettysburgResearch/collatz/blob/efcae98dabea40e84f4e789d51dfd77a0c828f80/research/delayed-parity-20261212/local/GAP.md#L77-L159)
give powers $16.30$ and $16.111$ with additional counts and
use two families of paths in each escaping component to
bound its contribution.

The article uses a count of distinct images and odd counts
with a longer, unspecified horizon. Its sums use first visits
with weight $1/x$ even for cyclic targets. The record argument
also gives a common lower bound for four residue tests at
several arrival dates.
