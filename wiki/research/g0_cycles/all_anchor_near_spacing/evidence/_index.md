---
name: research/g0_cycles/all_anchor_near_spacing/evidence
title: "All-anchor spacing evidence"
desc: "Exact replay of two all-anchor counterwords, finite power tests, primitive gauges, controls and the complete near-cell census through length 27."
tags: []
sources: []
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T19:28:52Z
---

# All-anchor spacing evidence

[[research/g0_cycles/all_anchor_near_spacing/_index|..]]

[[research/g0_cycles/all_anchor_near_spacing/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/research/g0_cycles/all_anchor_near_spacing/evidence/main.py
```

The default run takes a few minutes and re-executes every finite
obligation. `--quick` omits the minimality and uniqueness census only;
it retains both counterwords, all stated powers 1 through K-1,
every anchor, the gauge samples, and all controls. Running with
`python -O` retains every mathematical guard. The implementation
uses exact Python integers and `Fraction`; the public entry point
uses the shared `Checker`. No search log or cached success is read.

The input `assets/witnesses.json` holds the two constructed words,
their asserted exact points and spacing minima, and the L1106 word
as a negative control for the all-anchor condition. These are
mathematical inputs, reconstructed from their parity words. The
asset `assets/finite_cells.json` records expected finite census
counts and the unique survivor. The full entry point recomputes
these counts rather than accepting the asset as evidence by itself.

`util/replay.py` composes the shortcut branches to recover each
actual rational cycle. It checks parity, exact return, distinct
states, reduced denominator, the least Bezout choice, positive
conductor, and near orientation. Primitive transform coefficients
are computed directly from the weighted shift using extended floor
indices and compared at power one with the L1090 coefficient
formula. The recurrence uses the complete source labels. For each
nonzero pair, the code checks numerator divisibility and the exact
spacing ratio. Zero differences are omitted.

Coverage is 351 original pairs and 2312 transformed pairs at power
one for (27,17), and 2080 original pairs and 33620 transformed pairs
at power one for (65,41). The finite power families have 36992 and
1344800 transformed pairs respectively. The smaller word fails
three powers, while the larger word passes every power from 1 to
40. The old L1106 word passes exactly two of its 41 anchors.

The general anchor gauge formula is proved in
[the mathematical argument](../analysis.md). Its finite checks
compare the coefficient rows as well as values, sources and c
labels, including noncoprime cells and every Bezout choice in the
specified samples. They test the formula rather than replace its
unbounded proof. The signed and multiplier controls check every
nonzero difference and retain the zero-difference exception.

`util/census.py` enumerates every primitive fixed-weight necklace
in each canonical near cell with A<=27. Its prefix recursion
generates lexicographically least rotations; period equal to A
selects primitive necklaces. A weight bound prunes only prefixes
that cannot complete to the required number of ones. Primitive
necklace counts are also compared with the Mobius formula. Every
output is checked to be strictly smaller than each nontrivial
rotation, and a set rejects duplicate outputs. These checks and the
total count certify exhaustive coverage. The list of near cells is
recomputed by exact exponent comparisons.

All checks have author standing. Neither differently written
replays nor agreement of finite censuses establishes an independent
verification tier. The counterword statement requires only the
finite witness replays; minimality is a separate finite sharpening.
No positive integer cycle is excluded, and no statement about all
positive powers of M follows from powers 1 through K-1.
