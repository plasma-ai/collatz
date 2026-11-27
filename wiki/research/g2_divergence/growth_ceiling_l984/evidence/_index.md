---
name: research/g2_divergence/growth_ceiling_l984/evidence
desc: |
  Exact finite checks of the growth-ceiling research page: the canonical
  word's seed, its Tschakaloff form and a 2^2048 non-realization control,
  the margins of L774's pair at q = 2/3, the shadow window identity, and
  the window-density survey with pinned witness rows.
tags: []
sources: []
created: 2026-11-03T19:56:24Z
updated: 2026-11-03T19:56:24Z
---

# research/g2_divergence/growth_ceiling_l984/evidence

[[research/g2_divergence/growth_ceiling_l984/_index|..]]

[[research/g2_divergence/growth_ceiling_l984/evidence/main.py|main.py]]: ...

***

Run `main.py` using `uv run --no-sync python` from the repository root. The
default run takes under half a minute and writes no files; `--quick`
shortens the certificate to `2^512`, the Padé range to `n <= 40` and the
survey to `b <= 14`.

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
