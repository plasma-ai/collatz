---
name: theory/g2_divergence/L13559_pumping_record_pairs/evidence
desc: |
  Exact checks of the pumping record pairs: nine pairs built from
  their formulas, with their steps, the record and the two numerals
  compared digit by digit; pairs for small thresholds and periods;
  the inequality of Lemma 4.1 on random max-plus readers with weights
  at least 0; clause (d) on one pair with a control where the period
  does not divide the growth of the run; and the reader of clause (e).
tags: []
sources: []
created: 2026-12-03T09:24:59Z
updated: 2026-12-03T09:24:59Z
---

# theory/g2_divergence/L13559_pumping_record_pairs/evidence

[[theory/g2_divergence/L13559_pumping_record_pairs/_index|..]]

[[theory/g2_divergence/L13559_pumping_record_pairs/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13559_pumping_record_pairs/evidence/main.py

The run takes about ten seconds, and about five with `--quick`. Exit
status 0 means every check passed. All arithmetic is exact, in
integers, and the random samples use a fixed seed.

**What is checked.**

1. Clause (a), on the pairs `(K, a) = (3, 1)`, `(4, 1)`, `(7, 2)`,
   `(8, 2)`, `(10, 3)`, `(11, 3)`, `(13, 4)`, `(14, 4)` and, without
   `--quick`, `(21, 6)`: with N the least multiple of the order of 2
   that the shape needs, `x' = T^t(x)` along a even steps and K odd
   steps, `x'` is greater than every earlier term, and
   `y' - y = (2^a - 1) 2^N`. The run prints the shape, n and N of
   each pair; N runs from 10 to 1,761,540.
2. Clause (b), on the same pairs: the numerals of y and `y'` are
   `1 0^n s` and `1 0^(n+a) s`, or `1^n 0 r` and `1^(n+a) 0 r`, with
   the n of the claim, compared digit by digit. The least pair is
   1486, 2510.
3. Clause (c), in a range: for the thresholds 1, 2, 3 and the periods
   1, 2, 6 the run finds and prints the least K, among `K <= 400`,
   with a pair of each shape. The first shape with `n >= 2` and
   `6 | a` begins at `(20, 6)`, the second at `(21, 6)`.
4. Lemma 4.1, on 300 random max-plus readers of dimension at most 3
   with finite weights at least 0 (100 with `--quick`): a run of at
   least 3 equal digits made longer by 6 does not lower the value, on
   random words around it, reading from either end.
5. Clause (d), on the pair of `(14, 4)`, of the second shape with
   `n = 2` and `a = 4`: 40 random readers of dimension 2 with weights
   at least 0 (10 with `--quick`) have `G(y') >= G(y)`. As a control,
   on the pair of `(10, 3)`, where a is odd, some reader of a sample
   of 200 has `G(y') < G(y)`.
6. Clause (e), on the pairs of the first shape with `n >= 1`:
   `G(y) = N - 2n` and `G(y') = max(0, N - 2n - a) < G(y)`.

**What is not checked.** Clause (c) is an existence statement for
every threshold and period; the run exhibits pairs for nine of them.
Clause (d) is checked on samples of readers, not on all of them; its
proof is Lemma 4.1.
