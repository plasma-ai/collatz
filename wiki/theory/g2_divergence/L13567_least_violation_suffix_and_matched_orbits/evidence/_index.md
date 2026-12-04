---
name: theory/g2_divergence/L13567_least_violation_suffix_and_matched_orbits/evidence
desc: |
  Exact checks of the proof of L13567: the least violations for
  K = 1 and K = 2 with clause (a) on both, the two steps of clause
  (b) apart from it, the recurrence and the product inequality of
  clause (c) on every pair of starts up to 150, and the lemma on
  zeros with the first inequality of clause (d) on every pair up to
  300. No instance of clause (b) or of the second part of clause (d)
  is known, and none is tested.
tags: []
sources: []
created: 2026-12-03T20:16:44Z
updated: 2026-12-03T20:16:44Z
---

# theory/g2_divergence/L13567_least_violation_suffix_and_matched_orbits/evidence

[[theory/g2_divergence/L13567_least_violation_suffix_and_matched_orbits/_index|..]]

[[theory/g2_divergence/L13567_least_violation_suffix_and_matched_orbits/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13567_least_violation_suffix_and_matched_orbits/evidence/main.py

The run takes about 4 seconds. Exit status 0 means every check
passed. All arithmetic is exact, in integers and fractions.

**What is checked.**

1. The least K-violation, found by going through the charges in
   order: `(4, 5, 1)` for `K = 1` and `(14, 29, 27)` for `K = 2`;
   for `K = 2` a direct search of every `n < 2^13` and `t <= 200`
   gives the same triple. On both, `t = K Q + 1`, every `i < t` has
   `i <= K C(n, i)`, and the last K terms are odd.
2. Section 2, first step: for every `n < 2^14` (`n < 2^10` with
   `--quick`) the first run of odd terms has length at most `b(n)`
   and the second has length below `2 b(n)`.
3. Section 2, second step: for all `n, m < 2^6` and
   `0 <= j' <= j <= 5`, a common word of `6 + j` letters from
   `T^(j')(m)` and `T^j(n)` forces `T^(j')(m) = T^j(n)`. 2,005
   agreements are met.
4. Clause (c): the recurrence (3.1) at every step and the inequality
   (3.2) for every `N <= 48`, for all `n, m <= 150` (60 with
   `--quick`).
5. Section 4 and the first part of clause (d), for all pairs
   `n != m <= 300` (120 with `--quick`), the pairs `(n, n + 2^k)`
   with `8 <= k <= 20`, and every `N <= 48` up to which the even
   counts differ by at most one and the orbits do not meet: the
   common steps of odd terms with `L_i = 0` are consecutive,
   `A >= 5 (N - b(n))/8 - P`, and
   `16 log2 h_N >= 5 (N - b(n)) - 48 P`. The full run has 934,702
   cases, 4,554 of them with a zero.
6. The orbits of 331 and 330: `L_1 = 0` with the terms plus one 498
   and 166, `L_8 = 0` with 36 and 108, the even counts two apart
   between and a payment between.
7. Constants: `(3/2)^5 < 2^3`, `9/4 > 2`, `25 < 32`, and
   `1024 (1 + b + e) - 5 b - 48 (2 e + 1) = 976 + 1019 b + 928 e`.

**Data.** `K = 3` has no violation of charge at most 19.

**What is not checked.** Clause (b) itself, which asks `K >= 7`, and
the second part of clause (d), which asks `N >= 1024 C(n, N)`: no
start that meets either hypothesis is known. In check 5 the last
inequality holds with room on every case, because the small starts
have many even terms.
