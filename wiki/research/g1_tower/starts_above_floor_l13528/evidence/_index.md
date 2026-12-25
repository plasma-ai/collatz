---
name: research/g1_tower/starts_above_floor_l13528/evidence
desc: |
  Checks for the research page on starts above a floor: the row of 18
  bits of its table and the figures drawn from the table, the lemma on
  excursions in a small case, the family 2^d k - 1 at 240 bits, the
  constants and a literal case at 400 bits of the lower bound for a
  prescribed word, the finite facts at 263, the constants of the
  inverse moment, and a family of starts at 46 bits. The statements of
  the page are asymptotic.
tags: []
sources: []
created: 2026-12-01T15:06:49Z
updated: 2026-12-24T10:51:36Z
---

# research/g1_tower/starts_above_floor_l13528/evidence

[[research/g1_tower/starts_above_floor_l13528/_index|..]]

[[research/g1_tower/starts_above_floor_l13528/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/research/g1_tower/starts_above_floor_l13528/evidence/main.py

Exit status 0 means every check passed. The real constants are in ball
arithmetic; everything else is exact. The run takes a few seconds.

1. **The table.** The row of 18 bits is recomputed on the whole shell:
   `A = 1419` at `w = 7381`, `C = 2008` on the orbit whose first high
   term is 2693, `J = 119`. From the recorded rows: A and C grow from
   18 to 32 bits with exponents `0.5968...` and `0.5962...` per bit,
   and J is below 11.2 terms per bit in every row.
2. **The lemma on excursions**, with `Y = 256` and `R = 12`: the
   integers up to `2^16` that fall to `[1, Y]` within R steps and lie
   on the orbit of an integer up to Y number 114, at most `R Y`.
3. **The family `x = 2^d k - 1`** at `B = 240`, on 60 pseudo-random k:
   the bit length, the identity `T^i(x) = 3^i 2^(d-i) k - 1`, and the
   fall of `3^d k - 1` to `2^(7B/8)` within `B - d - 1` steps whenever
   its word of parities has at most half odd letters; `3^13 < 2^21`.
4. **A prescribed word.** The exponent `0.34926782...`, above `1/3` and
   `21/64` (and below `1/2`, the threshold of
   [[theory/spine_potential/L15000_depth_count_threshold_one_half/_index|L15000]]),
   and the integer comparison behind it; the rotation of 200
   pseudo-random words; and a literal case at 400 bits, where each of
   the 8 starts that carry the chosen word of 396 parities reaches the
   odd target with 120 odd steps, stays above `2^200` through the
   prescribed word, and ends below every earlier value.
5. **The facts at 263.** The two odd heads below 32 that reach it; the
   stretch from 161, of score zero; the fourteen exponents from 27;
   and the cores from 675 and 1807.
6. **The inverse moment.** `sqrt(3)/(2^(3/2) - 1) = 0.94729...`, below
   `19/20`, and `((3/25) 263)^(3/2) < 32^(3/2) < 182`.
7. **The starts built from blocks of five letters**, at 46 bits: the
   3,125 words of ten odd letters, five blocks of five letters with
   one even letter each, and ten odd letters. Each is the word of one
   start; the starts and their last odd terms are distinct; the first
   51 terms of each are distinct and at least the start;
   `3^(O_t) > 2^t` at every horizon up to 51; and on every suffix of
   the 40 odd terms there are at least four terms per gap. In
   integers, `5^64 > 2^105` and `5^16 > 3^21`.

**What the run cannot show.** Every statement of the page beyond these
finite facts is asymptotic: the two results marked as derived again
hold for large sizes, and the second result of the barrier is read
once and is not tested beyond the facts of check 5. The rows of 20 to
26 bits of the table are recomputed elsewhere, as the page says; the
rows of 28 to 32 bits are not recomputed.
