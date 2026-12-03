---
name: theory/g2_divergence/L13555_squared_log_floor_two_sided_walks_and_rationals/evidence
desc: |
  Exact checks of the constants and identities in the proof of the
  squared-logarithm floor for two-sided walks, powers of blocks and
  positive rationals: the margins of the two orders, the budget and
  the heights, the stride lemma at a small side, the identity of a
  two-sided walk, the identity of a product of powers of blocks, the
  conventions for a rational start, and three controls. The
  conclusions begin at 2^1000 steps, so no instance of them is tested.
tags: []
sources: []
created: 2026-12-03T07:32:31Z
updated: 2026-12-03T07:32:31Z
---

# theory/g2_divergence/L13555_squared_log_floor_two_sided_walks_and_rationals/evidence

[[theory/g2_divergence/L13555_squared_log_floor_two_sided_walks_and_rationals/_index|..]]

[[theory/g2_divergence/L13555_squared_log_floor_two_sided_walks_and_rationals/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13555_squared_log_floor_two_sided_walks_and_rationals/evidence/main.py

The run takes a few seconds; `--quick` uses smaller samples. Exit
status 0 means every check passed. All arithmetic is exact, in
integers and fractions, and the random samples use a fixed seed.

**What is checked.**

1. The constants of clause (a): `2^19 < 3^12` and `3^200 < 2^317`;
   `0.99 (1 - 317/400) > 0.2002`; and the four entries of the table
   of section 1.7 of the proof page, each equal to the printed
   fraction and positive. The run prints them as decimals.
2. The constants of sections 2 to 5: the budget of Lemma 2.3; the two
   bounds of Lemma 2.1 at `L = 1000`, and `L + 10 <= 2^(L/10)` from
   there on; the heights of sections 3.3, 4.2 and 5; the two products
   of section 4.2; and `5 (1/100 + alpha - 1) < 3`, with
   `alpha < 317/200`.
3. Lemma 2.1 with cubes of side `1/4` in place of `2^(-20)`, on 200
   random lists of at most three positions; and Lemma 2.2 for every
   `R <= 6`, `j <= 6` and `|u| <= R`.
4. Identity (3.1), in its sum and in its product, and inequality
   (3.2), on 300 random two-sided walks of 150 steps (60 walks of 60
   steps with `--quick`).
5. Identity (4.1) on 120 words that are products of powers of blocks
   (40 with `--quick`), each with the positive integer that follows
   it; that each `Delta_A` is odd and `0 <= J_A <= 3^len - 2^len`;
   and that each `D_* gamma_i` is an integer of absolute value at
   most `3^Gamma`.
6. Section 5 on 200 positive rationals with odd denominator (60 with
   `--quick`) and 80 steps: the numerators over the fixed denominator
   are positive integers with the parity of the rational, (5.1)
   holds, and (3.1) holds with every sign `+1`.
7. The closed form of the sum in Lemma 2.4, on 30 rational samples.
8. Controls: the data `m = 100`, `Z = 1`, `S = X^100 - 1`,
   `d = 100000` satisfy the first and third conditions of clause (a);
   4, 6, 9 is a two-sided walk with one paid step in three; and the
   start `2^k - 1` has k odd steps first, for `k < 40`.

**What is not checked.** Clause (a) needs `m >= 100`, and the
conclusions of clauses (b), (c) and (d) begin at `2^1000` steps;
nothing tests them. The checks cover the constants and the identities
that their proofs use.
