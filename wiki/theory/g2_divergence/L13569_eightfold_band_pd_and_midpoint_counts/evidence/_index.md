---
name: theory/g2_divergence/L13569_eightfold_band_pd_and_midpoint_counts/evidence
desc: |
  Exact checks for the claim on bands of width eight: the three finite
  computations of the proof (a weighted count below 2^67 and more than
  2^133 label lists on every phase cell at length 120, and a finite
  range for the rational control); the recursion behind the weighted
  count against an enumeration from the definitions; the constants;
  clause (a) and the steps of its proof on true orbits; the identities
  on labelled paths and on midpoints; and controls.
tags: []
sources: []
created: 2026-12-04T03:49:33Z
updated: 2026-12-04T03:54:25Z
---

# theory/g2_divergence/L13569_eightfold_band_pd_and_midpoint_counts/evidence

[[theory/g2_divergence/L13569_eightfold_band_pd_and_midpoint_counts/_index|..]]

[[theory/g2_divergence/L13569_eightfold_band_pd_and_midpoint_counts/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13569_eightfold_band_pd_and_midpoint_counts/evidence/main.py

The full run takes well under a minute; `--quick` takes a second or two
and uses reduced ranges. Exit status 0 means every check passed. The
program prints its runtime and the largest weighted count.

Integer and fraction arithmetic is exact. Logarithms enter only in ball
arithmetic, where a comparison counts only when it holds for every real
number in the balls. The program reads no input and writes no file.

**What the checks can and cannot show.** Items 3, 4 and 5 are the
finite computations that [the proof](../_proof.md) uses in its sections
6 and 12: the proof of clauses (b1) and (c3) is wrong if one of them
fails. Clause (a) of [the claim](../_index.md) is an inequality on
every orbit; item 8 tests it, and the two steps of its proof, on orbits
that reach 1. Clauses (b1) and (b2) concern stretches that no known
orbit has, and clauses (c1) and (c2) are asymptotic, so no finite
computation tests them. The other items confirm the definitions, the
identities and the constants.

**What is checked.** Section and lemma numbers are those of the proof
page.

1. The phase cells of section 5 at length 120: 121 cells, the phase
   list at the left end of each cell equal to the list at its
   midpoint, every advance 1 or 2, and no two consecutive advances
   equal to 1.
2. On every cell of every length up to 8: the recursion of section 6
   for the weighted count, and a direct enumeration of the label lists
   and last pairs from the definitions of the depth and the envelope,
   give the same sum.
3. **The certificate of section 6.** On each of the 121 cells at
   length 120 the weighted count is below `2^67`. The program works
   with the integer weights 1 and 16 and tests that the integer is
   below `2^547`. The largest integer is pinned, with its cell, the
   one whose left end is `u = 2^37/3^23`, and it is attained on that
   cell only. As a weighted count it is `2^66.2378...`.
4. **The first certificate of section 12.** On each of the 121 cells
   at length 120 the number of label lists with both end labels 1 is
   above `2^133`. The least number,
   12527248470280220602622019860835545288547, is pinned with the first
   cell that has it.
5. **The second certificate of section 12.**
   `2^(ceil(n alpha)) - 3^n >= 8n/3` for `6 <= n <= 64`, and the two
   integer comparisons `(3 * 3^65)^10 >= 4160^10 * 65^143` and
   `66^143 < 3^10 * 65^143`. The control of clause (c3) is replayed at
   `n = 6` and `n = 8`: every rational w lies in `[1, P]`, has an odd
   numerator and a denominator prime to 6, returns to itself after n
   steps with exactly the halving exponents of its labels, and
   distinct label lists give distinct w. At `n = 6` and the phase
   `3/2` there are 39 of them.
6. The constants: `8 * 10^10 < 3^5 * 9^9`; `3^60 > 2^91`;
   `(3/2)^6 > 8`; `3^3 < 2^5`; `ln 2 / 720 > 1/1040` and
   `ln 2 / 360 > 1/520`; `lambda_0` between 0.05853697 and 0.05853698;
   `gamma` between 0.48518220 and 0.48518221.
7. On the orbit of T of every odd start below 3000 and of `2^k - 1`
   for six values of k, followed until it reaches 1: Lemma 1.1; the
   bound and the attainment of Lemma 1.2 (i); the recursion and the
   increments of Lemma 1.2 (ii) and (iii); and Lemma 1.3 on every step
   between two odd values.
8. Clause (a) on the same orbits, for 40 band systems each and 25
   stretches of at most 400 values in each, drawn by a fixed
   pseudo-random rule: the inequality with the constants 35 and 27,
   tested in exact integers; the telescope
   `5 n_pd >= 2 n_1 + G_u - G_v`; and the bound `7 D_in + 5` for the
   values of depth at least 7.
9. Lemma 3.1 on every path of 12 steps from an odd start below `2^13`
   that lies in a band of one band system: the identity on every step,
   `a_i >= -1`, and the least residue.
10. Clause (c1) at `n = 4, 5, 6`, for every ordered pair of cells:
    every passing integer, found by direct enumeration, satisfies the
    two relations of the proof at `r = s = 1`, and for every
    difference the passing integers number at most the bound of the
    clause, taken with the largest chart in place of `C_0`.
11. Controls, each of which must fail the conclusion it is named for:
    the largest weighted count is at least `2^66`, so no smaller power
    of 2 would do; with weight 1 on every step the count on the
    extremal cell is above `2^67`, so the weight of the pd values of
    depth one is what the bound uses; and seven consecutive values
    from 127 lie in the interval `[127, 2032)` of width 16, so the
    count of deep values in clause (a) needs width 8.

With `--quick`, item 2 stops at length 5, item 3 runs every eighth
cell and the extremal cell, item 5 replays `n = 6` only, item 7 uses
the odd starts below 300, item 8 uses 10 band systems, and item 10
stops at `n = 5`.

**Limits.** The program tests no statement at large X or large n, and
it does not touch L328 or the published bound behind it. Lemma 5.1,
Lemma 5.2, Lemma 7.1 and the counts of sections 8 and 11 have no
finite check here. Item 8 cannot come near the constants of clause
(a): on the orbits tested, the left side stays well below the right.
The three certificates are exact: they are counts and comparisons of
integers, with no rounding. The pinned values are what this program
computes. The largest weighted count, the least number of label lists
and the 39 rationals at `n = 6` agree with the figures of the working
text behind the claim and of its second readers.
