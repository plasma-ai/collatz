---
name: research/g1_tower/shifted_pairs_meeting/evidence
desc: |
  Checks for the page on pairs of starts at a shift: the clock of the
  target up to 20 bits, the arithmetic of its two propositions, the
  three cycles of the mirror map with exact counts of pairs that end
  apart at 16 and 20 bits, a rerun of the first three rows of the
  sampled census with their seed, and the figures the page derives
  from the retained rows.
tags: []
sources: []
created: 2026-12-02T10:59:00Z
updated: 2026-12-02T11:24:29Z
---

# research/g1_tower/shifted_pairs_meeting/evidence

[[research/g1_tower/shifted_pairs_meeting/_index|..]]

[[research/g1_tower/shifted_pairs_meeting/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/research/g1_tower/shifted_pairs_meeting/evidence/main.py

Exit status 0 means every check passed. The run takes under a minute.
With `--quick` the exact parts stop at 16 bits and the census is rerun
at 64 bits only.

**What the run checks.**

1. **The clock.** For `h <= 20`, every start below `2^h` reaches 1
   within `21h + 5` steps of the shortcut map, so `U_h(d) = 0` for
   every d at these sizes.
2. **The arithmetic of the two propositions.** `19^3 < 32 * 6^3`; the
   starts 2, 3, 4, 5 reach 1 within five steps; and
   `kappa + (3/5)(21 - 2 kappa) = 12.118...` is above 12, in ball
   arithmetic at 200 bits.
3. **The mirror map, exactly.** Its cycles through 1, 5 and 17 have
   lengths 1, 3 and 11. Every start below `2^20` enters one of them.
   The pairs that end in different cycles number 17107 of 32764 at 16
   bits and 255482 of 524284 at 20 bits, at the shift 4.
4. **The census.** The first three rows, at 64, 128 and 256 bits with
   20000 pairs each, are drawn again with the seed 20261202 and give
   8826, 7961 and 7174 pairs that end in different cycles.
5. **The table.** The shares and standard errors of the retained
   rows, with the two streams at 32768 bits added; the factor between
   consecutive shares up to 8192 bits; the share that a fall at that
   rate would give at 65536 bits, `0.133` at the mean factor and
   `0.140` at the slowest, and that the sampled share lies more than
   four and more than three errors above them; the three largest sizes
   together, 2650 of 16500; and the value `0.666` for independent
   starts.

**The retained rows.** The rows above 256 bits are output of the
function `census` of the program, kept in its table `ROWS` with their
seeds and their order in each stream of random numbers. The default
run does not recompute them. To recompute a stream, pass `--census`
with its seed and its sizes in order:

    uv run --no-sync python \
        wiki/research/g1_tower/shifted_pairs_meeting/evidence/main.py \
        --census 20261202 64:20000 128:20000 256:20000 512:20000 \
        1024:12000 2048:8000 4096:6000 8192:5000

    uv run --no-sync python \
        wiki/research/g1_tower/shifted_pairs_meeting/evidence/main.py \
        --census 20261203 16384:4000 32768:2500

    uv run --no-sync python \
        wiki/research/g1_tower/shifted_pairs_meeting/evidence/main.py \
        --census 20261204 32768:7500 65536:2500

On one core the first takes about three minutes, the second about
fifteen and the third about seventy.

**What the run cannot show.** The census is a sample. It gives shares
with their standard errors at the sizes drawn and no limit. The step
budget of the program would raise an error at a start that enters none
of the three cycles; none did.
