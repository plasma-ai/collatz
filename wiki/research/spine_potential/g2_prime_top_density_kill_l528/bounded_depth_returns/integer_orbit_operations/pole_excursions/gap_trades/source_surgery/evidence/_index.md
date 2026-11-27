---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/gap_trades/source_surgery/evidence
title: "Exact source-surgery checks"
desc: "Signed ancestor bounds, delayed trades, companion depth amplification, exact source exclusions, and certified-return checks for L10369 through L10372."
tags: []
sources: []
created: 2026-10-28T11:00:00Z
updated: 2026-10-28T12:23:08Z
---

# Exact source-surgery checks

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/gap_trades/source_surgery/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/gap_trades/source_surgery/evidence/main.py|main.py]]: ...

***

From the repository root run `uv run --no-sync python` followed by
`wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/gap_trades/source_surgery/evidence/main.py`.
The default and `--quick` execute the same checks. Runtime is under a
minute and memory below one GiB; only exact integer and rational arithmetic
is used. The script writes no files.

For L10369 the check classifies every positive signed start below $32$,
checks both cycles and the high-state rational inequality, and checks the
weight-to-price inequalities on every cycle phase. Its written first-entry
argument supplies all heights and path lengths.

For L10370 it checks the two base words, the prepend residual, all prefix
floors at $r=27,28,32,64$, and modular-power certificates specifying
convergent positive originals without materializing enormous powers of two.
It separately replays the least positive word-cylinder representatives for
these four $r$, their actual companions, and their complete trajectories to
one with exact full depths. The universal family and the absence of early
trades are warranted by the written proof, not extrapolated from those four
sources. Native $3x-1$ and $5x+1$ carry guards are checked.

The selector tests read the three signed and the $703$ fixtures from
`../../evidence/assets/fixtures.json`, whose original owner retains them.
They keep every remaining ternary digit, compare successful words to literal
inverse replays, and check both failed greedy rules. The original all-future
no-donor evidence remains at that owner's entry point.

For L10371 the same complete ordinary representatives give exact binary
valuations for both quarter companions. Their full trajectories verify
depth six at the center $-5$ and depths $241,250,286,574$ at the center
$-1$. The universal unbounded amplification follows from the valuation
identity in the proof.

For L10372 the script certifies the entire initial depth envelopes of
$27$ and $703$, with a rigorous bound for every unexamined future step.
The exact completion bound restricts every possible strict ancestor into
their stated target windows to $1$ through $29$ and $1$ through $704$,
respectively. Every such source is replayed to the disjoint $1,2$ cycle;
all visits to all targets are checked at their full multiplier prices.
These finite exclusions cover arbitrary history length and odd count.
The compactness theorem itself is proved in prose, not inferred from them.

Additional first tests select rounded actual-prefix centers on eight
specified originals, then test the richer gains on four of them. Each
successful history on the hard signed fixture is also checked for absence
from its entire actual future, including both phases of its periodic tail.
Completion-cap exit times are checked on four fixed companions. Native
signed cap phases, both shifted-coordinate identities, the failed quinary
cube decrease, and candidate coverage for both multipliers are exact
controls. Candidate coverage is never counted as a paid inverse history.
