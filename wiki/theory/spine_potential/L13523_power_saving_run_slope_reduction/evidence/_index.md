---
name: theory/spine_potential/L13523_power_saving_run_slope_reduction/evidence
desc: |
  Exact checks for the reduction: the constants of clause (d) in ball
  arithmetic, the definition of the count in two forms, the start
  63,728,127, a census below 2^17, the inequality of one stretch on
  110,123 stretches of real orbits, and the padding and parents of
  section 3. The asymptotic statements and the power saving cannot be
  tested.
tags: []
sources: []
created: 2026-12-01T07:38:08Z
updated: 2026-12-01T07:38:08Z
---

# theory/spine_potential/L13523_power_saving_run_slope_reduction/evidence

[[theory/spine_potential/L13523_power_saving_run_slope_reduction/_index|..]]

[[theory/spine_potential/L13523_power_saving_run_slope_reduction/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/spine_potential/L13523_power_saving_run_slope_reduction/evidence/main.py

Exit status 0 means every check passed. The constants are computed in
ball arithmetic at 200 bits; everything else is exact, in integers and
rationals. With `--quick` the ranges are smaller and the census stops
at `2^13`.

**What the run checks.**

1. **The constants of clause (d).** `kappa = 2.409420839653...`,
   `a_c(9/4, 32) = 2.273136341992... < 23/10`; `a_c(9/4, L) < 7/3`
   exactly for `L >= 11`, for every L up to 200; `(7/6) kappa < 3`; and
   at the slope `23/10` the margin `0.342095855...` of section 3.
2. **The definition of the count, two ways.** On 113,626 endpoints of
   the odd starts below 4,000, at `A = 9/4` and `A = 2`: the test in
   the form "`q - A G_(q-1)` exceeds every `i - A G_i`" agrees with a
   direct count, on the orbit, of the odd terms and gaps of every
   suffix.
3. **The start 63,728,127.** It has 26 bits and 358 odd terms before a
   repeat; the largest q passing every suffix test at `A = 9/4` is 322;
   it is counted at `L = 11` and `L = 12` and not at `L = 10`, 13 or
   32. These agree with the figures of the full reading named on the
   card, which this program does not use.
4. **A census below `2^17`.** At `A = 9/4` no start is counted at
   `L = 10`, 11, 12, 13 or 32; 9,273 are counted at `L = 2` and 6,605
   at `L = 3`; the largest ratio of odd terms to bit length is `42/5`,
   at the start 27.
5. **Section 5 of the proof page.** For every start below 3,000, at
   every pd run start whose exit is not pd, 110,123 stretches in all:
   the first maximizer of the score after the exit is a pd run start;
   `Q = 3d' - 2G > 0`; the pd time of least depth in the run has depth
   `ceil(Q/5)`; `G >= o + r + 1 >= 2r + 1`; and `O - A N` grows by at
   least `d' - A - (A - 1)(G - 1)/2` at five slopes, which at `7/3` is
   `(Q - 5)/3`.
6. **The padding and the parents of section 3.** 19,000 pads: for odd
   v prime to 3 below 3,000 and each h from `b(v) + 12` to
   `b(v) + 30`, an odd u of exactly h bits with `S(S(u)) = v`, of the
   stated form; and two parents prime to 3 within 12 more bits for
   every such v.

**What the run cannot show.** The power saving is open, and no finite
computation bears on it. Clauses (b), (c) and (e) are asymptotic. The
real orbits of check 5 all reach 1, so none has the property H1 of
L527; the check is of the inequalities of one stretch, which hold on
every orbit. The census of the full reading, over every odd start
below `2^35`, is not rerun: the census here stops at `2^17`.
