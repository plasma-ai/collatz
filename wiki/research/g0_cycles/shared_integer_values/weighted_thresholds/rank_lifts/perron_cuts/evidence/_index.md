---
name: research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/perron_cuts/evidence
desc: Reconstruct rank-gap refinements on twenty sources, certify both mixed-cut sign failures exactly and check the terminal binary/ternary rectangles on eight integer controls.
tags: []
sources: []
created: 2026-10-27T19:20:00Z
updated: 2026-10-27T19:33:17Z
---

# research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/perron_cuts/evidence

[[research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/perron_cuts/_index|..]]

[[research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/perron_cuts/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/perron_cuts/evidence/main.py
```

The default is the full finite check, normally under one minute and
less than 1 GiB. There is no reduced mode. The checker uses exact
integer and rational arithmetic, remains active under `python -O`,
and reads no cached result. It writes no output files.

The profiles are the eight retained unit sources from prefixes573,
903,3073,2043,899, the L2185 word and two ordinary-prefix shadows;
the eight literal integer controls; the three normalized offset
controls; and the offset13 unit source. Sixteen stages are checked
on each source except the two shadows, which have eight stages:
304 stages and608 two-order endpoints in total. This checks the
rank-gap formula, whole floor cone, row-selected digits, both
incidences and both selected refinement endpoints, with the stated
first failed-floor and zero stages.

The arithmetic helper is the existing file
`wiki/research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/evidence/util/arithmetic.py`.
Every small source is reconstructed from the literal word or seed,
multiplier, forcing and length in the new helpers. The large input
remains the existing
`wiki/research/g0_cycles/shared_integer_values/adaptive_arity/evidence/assets/word.json`.
Its role is a finite large-source control, not a recheck of the
simple-four-value absence theorem. The shadows use the37-row prefix
from31 followed by9482 ones and5549, or8817 ones and5160.

The deciding sign witnesses are the two explicit words in
`util/mixed.py`, identified on the
[[research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/perron_cuts/_index|owning mathematical page]].
Their complete source values, actual ranks and four lifts are rebuilt.
The program checks that all four floor systems pass, verifies both
six-digit formulas against actual path increments, and encloses
the weighted signs using rational brackets for r^K=2^E.
It fails if the bracket cannot decide a nonzero sign. Algebraic
zero checks use an exact polynomial reduction, never a tolerance.
The discovery enumeration and cached interval outputs are unnecessary.

All eight integer controls also receive actual2/3 profile checks,
including the multiplier-five cases where the row matrix is singular
modulo3 and the source selects the ternary branch. The finite sign
sets and last dyadic terminal moduli are checked. Their native2/5
row-selected refinements are included in the profile checks.

The symbolic proof of
[[theory/g0_cycles/L2601_rank_gap_radix_terminal/_index|L2601]]
is the warrant for its universal formulas. These finite checks do
not establish the missing ordinary-unit zero exclusion or an
independent verification tier. No Decimal diagnostic is used in a
retained sign certificate.
