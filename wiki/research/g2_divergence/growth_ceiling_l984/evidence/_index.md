---
name: research/g2_divergence/growth_ceiling_l984/evidence
desc: |
  Exact finite checks of the growth-ceiling research page: the canonical
  word's seed, its Tschakaloff form and a 2^2048 non-realization control,
  the margins of L774's pair at q = 2/3, the shadow window identity,
  the window-density survey with pinned witness rows, and the table of
  the least starts of sparse words with the search that computes it;
  the finite facts of the page on the class of n + 1 modulo 3; and
  those of the page on the assignment of marks to binary digits, with
  the two integers on which its statement (P) fails.
tags: []
sources: []
created: 2026-11-03T19:56:24Z
updated: 2026-12-03T10:34:13Z
---

# research/g2_divergence/growth_ceiling_l984/evidence

[[research/g2_divergence/growth_ceiling_l984/_index|..]]

[[research/g2_divergence/growth_ceiling_l984/evidence/main.py|main.py]]: ...

[[research/g2_divergence/growth_ceiling_l984/evidence/sparse_starts.py|sparse_starts.py]]: ...

***

Run `main.py` using `uv run --no-sync python` from the repository root. The
default run takes under a minute and writes no files; `--quick`
shortens the certificate to `2^512`, the Padé range to `n <= 40`, the
survey to `b <= 14`, and the search of item 5 to the rows with
`s <= 4` and to clocks up to 8.

1. The seed of `w_lin = 1 0 11 0 111 0 ...` modulo `2^2048` follows
   `w_lin` for 2048 steps and equals `-(1 + T_q(4/3))/2` with `q = 2/3`
   modulo `2^2047`. Its least residue modulo `2^2304` is at least
   `2^2048`, so no positive integer below `2^2048` has this word.
2. The pair `Q_n`, `P_n` of L774's shape for `T_q` has exact order `2n+1`
   and remainder valuation `n(3n+1)/2 + 2(2n+1)` at `Y = 4/3` for every
   `n <= 60`. Every later remainder term is strictly deeper, because the
   `k`-th coefficient of `Q_n` has valuation exactly `kn`. The Liouville
   margin, the valuation minus the bit size of the integral form, is
   largest at `n = 17`, between 24 and 25, and negative for
   `35 <= n <= 60`.
3. The window identity
   `2^(L-t) y_L = 3^(O_L - O_t) y_t + sum_(t<=j<L, w_j=0) 2^(j-t) 3^(O_L - O_j)`
   holds on five sample orbits at several windows.
4. For `4 <= b <= 20` and `A` in `{1.5, 2, 3, 4, 6}`, the largest `O_t/t`
   over `t >= A log_2(x_0 + 1)` and `2^(b-1) <= x_0 < 2^b`, printed per row,
   with five witness rows pinned.
5. The least starts of sparse words. For every row of the page's table
   the driver builds the start of the pinned word and checks its bit
   length and, by replay, that its first T letters are even exactly at
   the pinned positions; it checks the range of the starts against
   `2^T / C(T, s)`, the constant that Hypothesis 2.2 needs on the rows,
   and the totals of the counts and of the chains. For the rows that
   take seconds (`s <= 6` at `T <= 600`, `s <= 5` at `T = 1000`, and
   `(100, 10)`) it runs the search and checks the least start, the
   number of starts at most `64 * 2^T / C(T, s)`, the number of chains
   among them, and that the list is closed under `n -> (2n - 1)/3`.
   For every clock from 5 to 10 and every number of even letters it
   compares the search with a run through all starts. For the three
   starts with one even letter at `(T, p) = (85, 56)`, `(2858, 1270)`
   and `(643921, 500108)` it builds `2^p u - 1` with
   `u = -3^(-p) mod 2^(T-p)`, checks the word (by replay at the two
   smaller clocks, by the divisibility `2^(T-p) | 3^p u + 1` at all
   three) and the bit lengths 72, 2836 and 643878, and checks that
   the last forces `C >= 1.15` in Hypothesis 2.2.
6. For
   [[research/g2_divergence/growth_ceiling_l984/class_proportion_criteria|the page on the class of n + 1 modulo 3]]:
   the step identity for the weights `4^(-E_j(n)) / (n + 1)^2`, term
   by term, for `n <= 1200` and `j < 12`; that every start up to
   `2^16` reaches 1, the entrance times of the starts 1 to 15 into
   `{1, 2}` and `2 E_j(m) >= j - 13` for `j <= 400`; the constants of
   the proofs, the rational ones exactly and those with a logarithm
   in floating point; and, for `j <= 12` (`j <= 8` with `--quick`),
   enclosures over all positive integers of the masses `S_j` and of
   the shares `c_j`, which are below `5/12` and agree with
   `S_(j+1) = ((9/4) c_j + e_j) S_j`, `1/16 < e_j <= 1/9`, and with
   `M_j <= S_j <= 2 sqrt(M_j)`. The enclosures sum each class modulo
   `3 * 2^12` exactly for 48 terms and bound the rest between two
   integrals. For Proposition 5 of that page: at
   `(L, u, eps) = (6, 1, 1/100)`, `(8, 5, 1/100)` and
   `(10, 1, 1/1000)`, with the end point `z = 2 * 3^L u - 1`, the
   weights `sum of P^d delta_z over d <= D` are built in exact
   fractions; they have `D = 8, 9, 18`, 81, 114 and 1640 starts, the
   least of them 127, 2559 and 1819, a defect equal to
   `W_(D+1) + 1` and at most `(eps + (4/9)^L)` times their sum, the
   norm of their image as the page's formula has it, and a share
   within the stated bounds of `5/12`. For Proposition 6: 200 rounds
   from `2^60 - 1` for `(k, q) = (1, 1), (3, 3), (8, 7)` with
   `b_h = max(0, floor(9h/10) - 2k - 8)`: the size condition holds,
   the moved integer is in the same cell, its next k steps are odd,
   and it lands in a shell `h' <= h + k` in the class `-1` modulo
   `2^(b_h')`.
7. For
   [[research/g2_divergence/growth_ceiling_l984/mark_assignment|the page on the assignment of marks to binary digits]]:
   its step 1 on every `n < 2^11` (`2^9` with `--quick`) at the
   clocks b, 2b and 4b in the full band; the count of its step 5 on
   the integers `(x + 1) 2^t - 1` with `x < 2^8` and t = 8, 16, 32;
   the two maps of its step 4, for `k <= 7` and `k <= 10`; the integer
   of 60 bits at the clock 53, with its ten marks, their
   neighbourhoods of nine columns in all and a largest assignment of
   nine; and the integer of 601 bits at the clock 532, with 61 marks
   on rows 0 and 5, neighbourhoods of 57 columns in all and a largest
   assignment of 57. The program computes the marks from the
   definitions of the page and shares no code with the programs of
   the texts that found the two integers.

**The search.** `sparse_starts.py` in this folder finds, for one T and
s, every start at most `64 * 2^T / C(T, s)` over all `C(T, s)` words.
It stores the sorted 64-bit keys of half of the terms of the class
formula, runs through the other half, rebuilds with exact integers
every pair whose keys fall in a short window, and replays each start
it keeps for T steps. The keys only choose the pairs to examine; the
window covers their rounding, so no start below the bound is missed.
The seven rows that the driver does not recompute take from twenty
seconds to a little over an hour on one core and up to 5 GB of memory:

    uv run --no-sync python \
        wiki/research/g2_divergence/growth_ceiling_l984/evidence/sparse_starts.py \
        1000 7

and likewise `500 7`, `700 7`, `150 10`, `1000 6`, and with
`--parts 4` after the numbers `200 10` and `500 8`.
