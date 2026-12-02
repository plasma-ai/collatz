---
name: research/g2_divergence/growth_ceiling_l984/evidence
desc: |
  Exact finite checks of the growth-ceiling research page: the canonical
  word's seed, its Tschakaloff form and a 2^2048 non-realization control,
  the margins of L774's pair at q = 2/3, the shadow window identity,
  the window-density survey with pinned witness rows, and the table of
  the least starts of sparse words with the search that computes it.
tags: []
sources: []
created: 2026-11-03T19:56:24Z
updated: 2026-12-02T19:04:57Z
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
   compares the search with a run through all starts.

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
