---
name: research/g0_cycles/cycle_margin_block_balances/evidence
desc: |
  Exact checks for the collective cycle margin by block balances: the
  finite count of surviving parity words and its sum below 3/32, the
  rounded test against the exact one, the parity lemma, the negative
  test on samples, the shells above 2^1001, the final comparisons, the
  tail exponent, and two controls.
tags: []
sources: []
created: 2026-11-29T22:45:00Z
updated: 2026-11-29T22:45:00Z
---

# research/g0_cycles/cycle_margin_block_balances/evidence

[[research/g0_cycles/cycle_margin_block_balances/_index|..]]

[[research/g0_cycles/cycle_margin_block_balances/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/research/g0_cycles/cycle_margin_block_balances/evidence/main.py

The full run takes two to three seconds; `--quick` uses shorter ranges
and omits the sum in item 5. Exit status 0 means every check passed.
All arithmetic is in exact integers and fractions. The program needs
only the repository environment, reads no input and writes no file.

**What is checked.** The section numbers are those of
[the research page](../_index.md).

1. The constants of the argument: `12 * 2^61 < D < 2^65`,
   `24 * 3^37 < D`, `8000 / (3D) < 1/16`, the sum of the eight
   reciprocals of section 8, and the identity behind the one-step bound
   `15 / (4x)` of section 6.
2. Lemma 1 on every start `b 2^d + u` with `0 <= b <= 23`,
   `0 < u < 2^d` and `d <= 10`: the word of length d depends only on u,
   distinct u give distinct words, and
   `b 3^k < T^d(x) < (b + 1) 3^k`.
3. Lemma 4 on 240 odd sample starts above D, of sizes from D to
   `2^200 D`: on every prefix whose inputs all exceed D, the inequality
   of its proof holds, and `V_t <= 127/16` gives a negative balance. The
   sample must reach the threshold at least once.
4. The rounded test of section 8 against the exact one, on every word
   of length at most 14 whose first letter is odd: a discarded word has
   `V_t <= 127/16` at some t, the rounded value is never below the exact
   one, and the transfer count equals a direct count.
5. The finite count for `m = 61..1000`: the number of kept words with at
   least 38 odd letters. Its values at `m = 61, 62, 63, 80, 100` equal
   those printed in Table 12 of the preprint the research page cites;
   the sum of the count over `2^m` is below `3/32`, and its first 29
   decimals equal those of the preprint's display (164).
6. Lemma 3: the two integer comparisons for `r_1` and `r_2`, and the
   three terms against `(4/15) * 10^-6`.
7. The last comparisons of section 9: the reciprocal budget
   `45/256 + 10^-6`, the bound `56/81 < ln 2` from two terms of its
   series, and the margin bound below `85/1000`.
8. The exponent of section 10: `3^(3/5) / 2 < r_2`, and
   `29/1000 < delta < 291/10000`, as integer comparisons.
9. Controls, each of which must fail the conclusion it is named for:
   without the negative test the words with at least 38 odd letters give
   a sum above `3/32`; and the trivial cycle has reciprocal sum 1, above
   the budget.

**Limits.** No nontrivial cycle is known, so nothing here examines one:
Lemma 2 and Lemma 5 of the research page are proved there and have no
finite check. The pinned values show agreement with the preprint's
printed numbers at the entries compared, not at every entry of its
table. The program does not rerun any published verification of
convergence. Its checks accompany the argument and do not replace it.
