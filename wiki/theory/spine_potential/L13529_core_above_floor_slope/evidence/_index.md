---
name: theory/spine_potential/L13529_core_above_floor_slope/evidence
desc: |
  Exact checks for the claim on long cores above a floor: the constants
  and the four exponents at the half floor, the lemma of the earliest
  maximum on every short word of gaps, the parents of an odd integer,
  the bound of clause (a) at every time on small orbits, the longest
  core above the half floor on four whole shells, and the retained
  census below 2^40. Clause (b) is asymptotic and cannot be tested.
tags: []
sources: []
created: 2026-12-01T15:01:01Z
updated: 2026-12-01T15:27:57Z
---

# theory/spine_potential/L13529_core_above_floor_slope/evidence

[[theory/spine_potential/L13529_core_above_floor_slope/_index|..]]

[[theory/spine_potential/L13529_core_above_floor_slope/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/spine_potential/L13529_core_above_floor_slope/evidence/main.py

Exit status 0 means every check passed. The real constants are computed
in ball arithmetic at 200 bits; everything else is exact, in integers
and fractions. The run takes about ten seconds. With `--quick` the
words have 10 gap indicators, the orbits start below `2^11`, and the
cores are computed at 18 bits only.

1. **The constants.** `4 - 9/a = 1/16` at `a = 16/7`;
   `16/7 < 23/10 < 7/3`; `21/64 > 41/128`; `1 - 25/22 < 0`. And the
   four figures that the open claim
   [[theory/spine_potential/L13530_no_long_core_above_half_floor/_index|L13530]]
   sets side by side at the half floor: `1 - I/2 = 0.9854752972...`;
   `eta = 1 - H_2(1/log2 3) = 0.0500447...`, so
   `1 - eta = 0.9499552...`; and the cost, in the model of independent
   parities, of 16 odd terms per bit above the half floor:
   `16 log2 3 + 1/2 = 25.8594...` steps per bit, a proportion
   `0.61873...` of them odd, and `1.062...` bits per bit.
2. **The earliest maximum.** For every word of 14 gap indicators, at
   the slopes `16/7` and `23/10`: the earliest maximum of
   `j - a g(0, j)`, when it is not at 0, passes every suffix test at the
   slope, hence at `9/4`, and satisfies (3) of the proof page.
3. **The parents.** Every odd `y < 30000` prime to 3 has three parents
   `(2^e y - 1)/3` with `2 <= e <= 7`, two of them prime to 3, each at
   least y and at most 6 bits longer.
4. **Clause (a) on real orbits.** For every `n < 2^14` and every
   `t <= rho(n)`, `7 O_t <= 16 N_t + 224 b(n)`. On the whole prefix,
   the blocks of section 2 of the proof satisfy its inequality (5), and
   the earliest maximum of each block is below 16 times the bits of its
   head. The largest value of `(O_t - (16/7) N_t) / b(n)` over every
   time is `73/42`, at `n = 63` and `t = 43`; at `t = rho(n)` it is
   `6/7`, at `n = 12135`. The clause allows 32. The function `surplus`
   of the program gives the same figures for a larger range when
   called apart.
5. **The longest core above the half floor**, on the whole shells of
   18, 20, 21 and 22 bits, among the cores with `16 G <= 7 j`: 119,
   141, 170 and 191 terms, first at 205417, 886953, 1676703 and
   2725659. Each is below 16H, so `D_(1/2)(H) = 0` there. These are
   the figures of the reading recorded on the card, found again by
   another program.
6. **The retained census.** The census of the
   [[research/g1_tower/power_saving_count_l13523/_index|research page of L13523's count]]
   covers every odd start below `2^40` and records the largest number
   of odd terms before the first 1 at each bit length. It is below 16
   per bit everywhere; the largest ratio is `358/26`, at 63,728,127. A
   core cannot be longer than that number, so `D_tau(h) = 0` for every
   `h <= 40` and every floor.

**What the run cannot show.** Clause (b) is asymptotic: its first term
speaks of starts that no computation has found, and its second of
sizes beyond `2^(2^(2^163))`. Check 4 confirms the conclusion of clause
(a) in a range where its hypothesis is known to hold. Check 6 reads
the census by path and does not recompute it; the research page's own
evidence does that.
