---
name: research/g2_completed_coordinate_selection/envelope
title: Full-envelope consumers and the remaining run-coverage input
desc: Equal-count identity returns with bounded gaps or bounded uncovered-run cost transfer the full envelope; finite long-run fixtures separate that consumer from acquisition.
tags: []
sources: []
created: 2026-10-29T20:45:00Z
updated: 2026-10-29T20:45:00Z
---

# Full-envelope consumers and the remaining run-coverage input

These are author-derived conditional consumers for the
[[research/g2_completed_coordinate_selection/_index|whole-L528 sketch]],
not acquisition or arbitrary-source theorems. The pure-loop result
[[theory/g2_divergence/L11824_pure_loop_multiplier_floor/_index|L11824]]
replaces their extra return-spacing premise on its own restricted
complete language, using the all-clock input multiplier floor.

## Bounded gaps

Suppose actual bounded half-offset hits are cofinal and all sufficiently
late gaps are at most $B$. The completed-coordinate incidence
argument makes their accumulated count differences eventually equal.
For an output odd run of remaining length $r$ starting at $u$,
if $r>2B$, choose hits $a,b$ within the run, at distances at most
$B$ from its two ends. Equal counts between $a$ and $b$ force
the input to be all odd on $[a,b)$ as well. Therefore

$$
D(x_u)\ge3(b-a)-2(a-u)\ge3r-8B.
$$

For $r\le2B$, nonnegativity of $D$ gives the same inequality.
Apply it to every sufficiently late $u=s+h$ and use
$D(x_{s+h})-2h\le D(x_s)$. Taking the entire future supremum yields

$$
D(y_s)\le D(x_s)+8B.
$$

Thus full H2 transfers; it is not just an initial valuation bound.
The finite fixture
$(n,m)=(22290340812423163,11145170406211579)$ has an actual
$\{5,7\}$ return prefix ending at clock 56 with largest gap 8.
The maximum complete-envelope difference on clocks 0 through 56
is 3. The later near-hits at 63 through 67 have negative offsets,
so they are not additional $\{5,7\}$ hits. Both orbits converge:
the prefix is not a complete bounded-gap certificate.

## Run coverage without a bound on all gaps

It suffices that every sufficiently late output odd run $(u,r)$
either obeys $3r\le E$ or contains identity returns $a<b$ with

$$
5(a-u)+3(u+r-b)\le E.
$$

The same all-odd interval argument gives
$3r\le D(x_u)+E$, and thus the full bound
$D(y_s)\le D(x_s)+E$. This permits unbounded gaps when they do not
conceal long uncovered odd runs.

The first test restricts to actual returns with $|c|\le7$ and equal
accumulated counts on the following finite blocks:

| Original | Initial output run | Return clocks | Uncovered score | Full envelopes |
| --- | --- | --- | --- | --- |
| 673539 | 7 | 0,1,15,17 | 18 | $6,21$ |
| 13302178496118787 | 26 | 0,1,51 | 75 | $6,78$ |
| 23880117755314179 | 27 | 0,1,52 | 78 | $6,81$ |

These exact fixtures show that equal-count identities and input
envelope 6 do not give a small uncovered-run cost automatically.
They prove neither an all-bounds ordinary obstruction nor a
bounded-cost supplier. The
[[research/g2_completed_coordinate_selection/evidence/_index|evidence]]
replays their full ordinary futures through certified cycles.

## Tested extensions and their first inputs

A possible extension of the multiplier-floor potential is to more
general offset-five identity blocks, retaining the terminal source
height after the output's initial odd run. The first non-pure block
test is the 17-letter block in
[[theory/g2_divergence/L11827_paired_tail_countermodels/_index|L11827]]:
combined with 110 it admits a quadratic-multiplier schedule with
unbounded individual tails and exact signed cancellation.
It is therefore inappropriate to demand bounded individual tails.
Unlike a pure block, later output odd letters need not keep the
rational output witness at zero, so the pure bound with terminal
source height 5 needs replacement. No such all-parameter replacement
or ordinary acquisition theorem is proved here.

A second possible extension asks for a bound on uncovered-run cost
directly from a permanent ordinary minimum and actual incidence.
The table is its first test and records the costs that must be
paid. The general implication is unproved, and neither extension
selects a paid original by itself.
