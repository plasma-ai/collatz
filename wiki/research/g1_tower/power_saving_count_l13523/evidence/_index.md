---
name: research/g1_tower/power_saving_count_l13523/evidence
desc: |
  The census program for the count of L13523, its retained tables for
  every odd start below 2^40, a few figures cited from a table of
  confirmed delay records, and a checker that replays the definition on
  small starts, reruns the program below 2^30, recomputes the page's
  figures and the model, and derives the bound that the cited records
  give on the odd terms.
tags: []
sources: []
created: 2026-12-01T11:36:46Z
updated: 2026-12-01T11:52:06Z
---

# research/g1_tower/power_saving_count_l13523/evidence

[[research/g1_tower/power_saving_count_l13523/_index|..]]

[[research/g1_tower/power_saving_count_l13523/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/research/g1_tower/power_saving_count_l13523/evidence/main.py

Exit status 0 means every check passed. The run needs a C compiler
with `unsigned __int128`; it writes the compiled programs and their
outputs to the ignored folder `output/`. The model is computed in ball
arithmetic at 200 bits, and everything else is exact, in integers.

## What is kept here

- [`util/census.c`](util/census.c): the census program. For every odd
  start below a bound it follows the orbit to its first 1 and applies
  the suffix tests at the six slopes. Compiled as it stands it uses
  the horizons 8, 12, 16, 20, 24, 28, 32; with `-DSMALL` it uses the
  horizons 2 to 12 and 16 to 32, and is slower.
- [`util/model_counts.py`](util/model_counts.py): the model's expected
  count of the starts of one bit length, by dynamic programming, in
  floating point.
- [`assets/census_40.txt`](assets/census_40.txt): the output for every
  odd start below `2^40` at the horizons from 8, merged from eight
  processes. One line per fact, by bit length: `terms b F y`, the
  largest number of odd terms and the least start that attains it;
  `best b a q y`, the longest passing prefix at the slope `a/20`;
  `count b a L n y`, the number of counted starts at the horizon L and
  the least of them.
- [`assets/census_small_35.txt`](assets/census_small_35.txt): the same
  for every odd start below `2^35` at the horizons from 2.
- [`assets/delay_figures.txt`](assets/delay_figures.txt): 26 figures
  cited from the table of confirmed delay records of the ordinary map,
  as read on 2026-12-01 and described on the
  [[../library/roosendaal_2026_delay_records/_index|library card of the record tables]]:
  for each b from 41 to 65 the last record below `2^b`, and the last
  record of the table. The table itself is not held. The file holds
  the numbers only; the checker recomputes their delays.

## What the checker does

1. **The definition, replayed.** Every odd start below `2^16` is
   followed state by state to its first repeated state, and the tests
   are applied as the definition states them. The result agrees with
   every row of both tables up to 16 bits.
2. **The program, rerun.** The program is compiled and run below `2^30`
   and, with the small horizons, below `2^27`; every row it writes
   agrees with the tables.
3. **The figures of the page** are recomputed from the tables.
4. **The model**: its exponents to four decimals, its zero, and the
   agreement of the zero with the constant of the random-walk model.
5. **The measured exponents** against the model, and the census
   against the model's count at finite size, which
   [`util/model_counts.py`](util/model_counts.py) computes by dynamic
   programming.
6. **The delay records**: the delays of the cited figures, the bound
   they give on the odd terms at each bit length from 41 to 66, and
   the census's own maxima up to 40 bits.

**What is not recomputed.** The rows of `census_40.txt` from 31 to 40
bits and of `census_small_35.txt` from 28 to 35 bits are retained
output of the same program. To reproduce them, compile the program and
run it on eight processes, `census 40 k 8 <file>` for `k = 0, ..., 7`.
The first table took 78 minutes and the second 29.

**What the run cannot show.** The tables are data up to 40 bits and
bound nothing beyond. The model is a heuristic. That the cited figures
are records, and that no smaller number has a larger delay, rests on
the table they were read from.
