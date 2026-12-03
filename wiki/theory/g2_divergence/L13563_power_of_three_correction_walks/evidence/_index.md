---
name: theory/g2_divergence/L13563_power_of_three_correction_walks/evidence
desc: |
  Exact checks of L13563: the scaled orbit as a walk with the
  corrections 3, 9, 27, ... on the starts up to 2000; the two walks
  of the proof built with exact integers, with every property of the
  claim checked at each round and the lengths 71987 at k = 300 and
  10949 at k = 1000; and the exponent of the one correction for the
  first fourteen cases.
tags: []
sources: []
created: 2026-12-03T10:32:41Z
updated: 2026-12-03T10:32:41Z
---

# theory/g2_divergence/L13563_power_of_three_correction_walks/evidence

[[theory/g2_divergence/L13563_power_of_three_correction_walks/_index|..]]

[[theory/g2_divergence/L13563_power_of_three_correction_walks/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13563_power_of_three_correction_walks/evidence/main.py

The run takes about a second. Exit status 0 means every check passed.
All arithmetic is exact, in integers; the two lower bounds for the
lengths are compared in floating point.

**What is checked.**

1. Clause (a). For `1 <= n <= 2000` and 300 steps,
   `W_s = 3^(E_s) (T^s(n) + 1)` has `2 W_(s+1) = 3 W_s` at an odd
   step of n and `2 W_(s+1) = 3 W_s + 3^j` at the j-th even step.
2. Clause (b). The walk of the proof is built for `k = 10`, 100 and
   300 (10 and 100 with `--quick`), with the correction of least
   absolute value at each round. It has k paid edges; its j-th
   correction is odd with absolute value at most `3^j`; every state
   is at least `3^k`; and its length is 103, 8141 and 71987, each
   above `log2(3) k (k + 1)/2`.
3. Clause (c). The walk of the proof is built for `k = 10`, 100 and
   1000. It has k paid edges; its j-th correction is a signed power
   of 3 with exponent below `max(1, 2^floor(log2 j))`, and exactly
   one such power fits at each round; every state is at least `3^k`;
   and its length is 47, 776 and 10949, each at least
   `k log2 k - 0.45 k`.
4. Clause (d). `15 + 3^12 = 2^10 * 519`; and for `1 <= g <= 14` there
   is `c <= 2^g + 1` with `2^(g+2)` dividing `15 + 3^c`, and the walk
   from 5 with that one correction has at least `g + 2` edges.

**What is not checked.** The walks for other k, and clause (d)
beyond `g = 14`; they rest on the proof page.
