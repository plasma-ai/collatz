---
name: research/g1_tower/mixed_mass_past_bit_length/evidence
desc: |
  The program for the histograms of the odd count at the horizons 1 to
  21, its retained histograms for the intervals [0, 2^h) and
  [-2^h, -1] from 16 to 36 bits, and a checker that replays the
  definition at 16 bits, reruns the program up to 24 bits, and
  recomputes the tables and the other figures of the page from exact
  integers.
tags: []
sources: []
created: 2026-12-01T19:08:23Z
updated: 2026-12-01T19:08:23Z
---

# research/g1_tower/mixed_mass_past_bit_length/evidence

[[research/g1_tower/mixed_mass_past_bit_length/_index|..]]

[[research/g1_tower/mixed_mass_past_bit_length/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/research/g1_tower/mixed_mass_past_bit_length/evidence/main.py

Exit status 0 means every check passed. The run needs a C compiler
with `__int128` and POSIX threads; it writes the compiled program and
its outputs to the ignored folder `output/`. Sums and comparisons are
exact, in integers; the logarithms of the tables are in ball arithmetic
at 200 bits. The run takes a few seconds.

## What is kept here

- [`util/mixed.c`](util/mixed.c): the program. For one interval of
  `2^h` starts and each horizon L in 1, 2, 3, 4, 5, 8, 12, 21 it counts
  the starts with each number of odd terms among the first `L h`. It
  works in signed 128-bit integers and advances 16 steps at a time by
  `T^16(2^16 u + v) = 3^c u + T^16(v)`, where c is the number of odd
  terms among the first 16 terms of v; then 4 steps at a time, then
  single steps. It counts the starts whose orbit leaves
  `|x| < 2^108` at a step of 16 and fails if there is one.
- `assets/mixed_<h>_<m>.txt`, for `h = 16, 20, 24, 28, 30, 32, 34, 36`:
  the output of the program on `[0, 2^h)` (`m = 0`) and on the mirror
  interval `[-2^h, -1]` (`m = 1`). The first line gives h, the
  interval, the number of starts and the number of orbits out of
  range, which is 0 in every file. Then, for each horizon, a line
  `L <L> values <k>` and k lines `<a> <count>`: the number of starts
  with a odd terms among the first `L h`.

## What the checker does

1. **The definition, replayed.** At 16 bits, on both intervals, the
   map is applied one step at a time with Python integers, and the
   histograms agree with those of the program at that size, hence with
   the retained files of 16 bits.
2. **The program, rerun.** It is compiled and run on both intervals at
   16, 20 and 24 bits; the output agrees byte for byte with the
   retained files.
3. **The retained files.** Each horizon of each file counts `2^h`
   starts, and at the horizon 1 the mass is exactly
   `2^h ((1 + z)/2)^h`, on both intervals and at both tilts.
4. **The tables of the page**, to three decimals. For `z = p/q` the
   mass at the horizon L is the exact integer
   `sum over a of count[a] p^a q^(L h - a)` over `q^(L h)`.
5. **The interval `[0, 2^h)`**, by integer comparison: the mass is
   below the free-letter value from 20 bits on, above it at 16 bits at
   the horizons 3, 4 and 5, and below `2^(h/100)` times it at 16 bits
   and the horizon 3. For `7 <= h <= 15`, the horizon 3 and the tilt
   `8/5`, every start is followed step by step: the mass is above
   `2^(h/100)` times the free-letter value up to `h = 14`, and the
   entry is largest at `h = 9`.
6. **The mirror interval.** One start has every letter odd, at every
   horizon and size; the two thresholds; the growth per bit between
   the last two sizes against the line; and the mass over `z^(L h)`,
   which is the same at the horizons 8, 12 and 21.
7. **The horizon 21 on `[0, 2^h)`**: the share of the nine starts with
   356 odd terms at 28 bits, of the one start with 440 at 34 bits, and
   of the sixty starts with 453 to 457 at 36 bits.
8. **The consequences**: the constants `theta/(1 - theta)`, `eta*`,
   `21 eta* - 1` and `20 eta* - 1`; Remark 2 of the page for every
   start below `2^12`; the constants at the horizon 3, with the
   exponent `0.94685...`; and the cycles through `-5` and `-17`.

**What is not recomputed.** The files from 28 to 36 bits are retained
output of the same program. To reproduce one, compile the program and
run `mixed <h> <m> <threads>`. On twelve threads one interval took
about a minute at 32 bits, five minutes at 34 and, on a loaded
machine, 25 minutes at 36.

**What the run cannot show.** The tables are data up to 36 bits. They
bound the mass at no other size. The remarks of the page are proved
there, not by the run.
