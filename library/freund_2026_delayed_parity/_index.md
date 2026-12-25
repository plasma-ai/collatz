---
name: freund_2026_delayed_parity
title: "Delayed parity and ordinary Collatz trajectories"
desc: |
  Freund on reading an orbit at a given date, the parity
  bias and tests by sparse residue classes. Draft notes.
tags: []
sources: []
created: 2026-12-25T00:23:32Z
updated: 2026-12-25T03:57:51Z
---

# Delayed parity and ordinary Collatz trajectories

[[_index|..]]

[[freund_2026_delayed_parity/clocks|clocks]]: The two clocks at first entry, reduced modulo a
varying lattice, are uniform precisely when the
scaled dual has no short nonzero vector.

[[freund_2026_delayed_parity/information|information]]: Agreement after prescribed delays measures the
cycle masses. The late entropy measures escape.

[[freund_2026_delayed_parity/input|input]]: The fraction of successful guesses for the leading
bits changes when the count is hidden. A residue
of the count permits an intermediate fraction.

[[freund_2026_delayed_parity/minima|minima]]: A count in translated intervals bounds the tail
of the minimum. The density of misses forces
a quantitative excess in the parity test.

[[freund_2026_delayed_parity/one_bit|one_bit]]: One parity at the central date gives a criterion for
every positive integer to reach one.

[[freund_2026_delayed_parity/records|records]]: A single class modulo nine suffices. A growing list
can have both relative size and baseline tending to zero.

[[freund_2026_delayed_parity/sampling|sampling]]: The last parity bits and the terminal ternary coordinate
use a common sequence of bits.

***

## Source

Gideon Freund, [*Delayed parity and ordinary Collatz trajectories*](https://github.com/GettysburgResearch/collatz/blob/efcae98dabea40e84f4e789d51dfd77a0c828f80/research/delayed-parity-20261212/README.md),
December 12–13, 2026. The linked edition is revision
`efcae98dabea40e84f4e789d51dfd77a0c828f80` of the
[draft submission](https://github.com/GettysburgResearch/collatz/pull/237).
The [further results](https://github.com/GettysburgResearch/collatz/blob/efcae98dabea40e84f4e789d51dfd77a0c828f80/research/delayed-parity-20261212/TWINS.md) have separate hypotheses.

## Reading status

**Claims checked.** The pages here describe specific arguments in
the draft. We use the shortcut clock. The component densities in
the article are natural densities. Partial summation gives the
same numbers for the logarithmic densities used in the draft.

The sampling theorem in the article uses the first visit law
and the coupling with a fair walk. It gives the absolute error
in first norm at arbitrary resolution. The earlier date result
of the draft estimates a relative error in a smaller range.
Neither estimate gives an upper bound on the excess in the
one bit criterion without assuming convergence to one.

The article also estimates the error when both clocks
at a first visit are known modulo a changing lattice.
For a fixed infinite target set the square root summability
criterion for first labels lets us pass from finite
truncations to the full law.

The estimate for minima in the article uses records
of the inverse multiplier. Counting distinct images in
translated intervals also improves the power of the
density of misses in the parity test.

For independent starts see [[freund_2026_delayed_parity/information|agreement after delays]].
The site probabilities also determine the power sums and
the entropy in bits. The proof in the article uses the
information in the observed odd count given the site.

For the leading bits of the starting position see
[[freund_2026_delayed_parity/input|the observation at one date]].
The site alone and the site with the count have the same
leading information law, but they can give different
probabilities of a correct guess.

See [[freund_2026_ordinary_collatz_trajectories/one_date|the reciprocal sum through one cutoff]]
for a different use of parity words at one date.
