---
name: theory/g2_divergence/L13736_realizable_multiblock_threshold_stratified_t1_and_edit_merger_rigidity/evidence
desc: |
  Zero-assert exact Fraction and 80-dps outward mpmath.iv verifier for L13736:
  full 17,193-box hybrid L13587 certificate, 36-term rational log-series realizable
  obstruction, physical-shell T1 Parseval, all 8 asymptotic cubic bounds, ternary
  suffix residue lists, all 9 inverse Perron levels through M = 59049 + 3 tilted
  M = 2187 rows, k = 8186 automaton and physical q = 60 mergers, unnormalized
  diagonal < 0.99003, live mod-256 additive-energy DP, and optional --replay-c
  L = 12..24 C moment certification (assets/moments.c).
tags: []
sources: []
created: 2026-12-08T15:11:51Z
updated: 2026-12-08T22:53:40Z
---

# theory/g2_divergence/L13736_realizable_multiblock_threshold_stratified_t1_and_edit_merger_rigidity/evidence

[[theory/g2_divergence/L13736_realizable_multiblock_threshold_stratified_t1_and_edit_merger_rigidity/_index|..]]

[[theory/g2_divergence/L13736_realizable_multiblock_threshold_stratified_t1_and_edit_merger_rigidity/evidence/main.py|main.py]]: Zero-assert live verifier for L13736 (default fast mode replaying all Python certificates from scratch, plus optional `--replay-c` compiling and checking `assets/moments.c`).

***

## What `main.py` checks

1. **Clause (a) — Full 17,193-box hybrid certificate and realizable mixed-cell obstruction.** Replays the complete outward-squaring + homogeneous upper-tangent bisection from scratch (visiting all $17{,}193$ boxes, max depth $62$, max coarse leaf $499{,}999{,}999{,}041$, SHA-256 `b5dee206...`), replays the $36$-term rational log-series realizable obstruction at $D = 10^{20}$ (exact floors `10000, 119757, 43160`, ceiling `10001`, SHA-256 `e9c4e87b...`, mark-forgetting inequality $20 x_0 < 11(x_0 + y_0)$ and $2^{52} \cdot 11^{64} < 20^{64}$), and verifies exact interval width $706187 / 10^{15}$.
2. **Clause (b) — Physical-shell $T_1$ Parseval, 8 cubic bounds, ternary suffix filtering, and 9-level + tilted inverse Perron.**
   - Computes the actual weighted physical shell density $D(u) = (H/B) \sum_{n \in [B, 2B), T_c^s(n) \equiv u \bmod H} X^{s - a_s(n)} Y^{a_s(n)}$ at $L = 2, s = 3, c = 1$ ($H = 2$, confirming odd counts $[1, 1, 2, 3]$, $Z_3 = 1 + (b + b^3)/2 > 1$, $\mathbb{E}[D^2] - Z_3^2 = |\hat{f}(1)|^2$, and exact $\mathbb{E}[D^3]$) and at $L = 4, s = 5, c \in \{1, -1, 5\}$ ($H = 8$, nontrivial multi-mode Parseval and cubic Fourier identities) in 80-dps `mpmath.iv`.
   - Certifies all $8$ asymptotic cubic millionth bounds (`[27758, -43287]`, `[23537, -473135]`, `[3580, 63886]` vs `[28981, 65770]`) and ternary suffix saving $> 1/20$ at $(p, \gamma) = (3, 3/2)$.
   - Enumerates all ternary suffix residue sets $\mathcal{R}_{t, k}$ for $(t, k) \in \{(8, 5), (12, 7), (16, 10), (20, 12)\}$ across $c \in \{1, -1, 5\}$, confirming sizes `35, 417, 4458, 57741` and SHA-256 `d3dee375...`.
   - Runs all $9$ inverse Perron levels $M = 3^2, \dots, 3^{10} = 59{,}049$ (180 iterations each, confirming all $9$ bounds down to `1334512137 / 10^9`, `M = 59049` SHA-256 `1b072d24...`, and $\gamma = 6/5$ survival $\varepsilon > 0.06669304$) plus all $3$ tilted $M = 2187$ rows (combined 9-vector SHA-256 `68cfd577...`, verifying $\varepsilon > 0.30108488, 0.42208608, 0.48279787$).
3. **Clause (c) — Zero-import $k = 8186$ 3-block automaton and physical mergers.** Verifies the 6 expanded strings (SHA-256 `efae1790...`), exact integer transition identities $3^{a(u)} d + C(u) - C(v) = 2^{|u|} e$ for High/Low/Exit, $3^{63} < 2^{100}$ ($> 2/5$ aligned $64$-cell coverage), and direct $q = 60$ physical mergers for $c \in \{1, -1, 5\}$.
4. **Clause (d) — Unnormalized diagonal $< 0.99003$, live mod-$256$ additive-energy DP, and Parseval/Jensen bounds.** Certifies $\frac{1}{4} + \frac{5}{4}(\frac{1}{64} H_2(2/5) + \frac{3}{5} H_2((p_0 - 2/5)/(3/5))) < 0.99003$, runs the live 64-step DP modulo $256$ computing exact offset histograms for weights $24$ and $25$ and exact additive-energy ratios $< 2/3$ (SHA-256 `aa8b3594...`), verifies $\frac{9}{4} e_{\mathrm{can}} - \frac{3}{1280}\log_2(3/2) < 1.226868$ and $2 e_{\mathrm{can}} > 1$ directly in 80-dps `mpmath.iv`, and verifies all 5 exact integer certificates.
5. **Optional `--replay-c` mode — Exact $L = 12..24$ physical moments.** Compiles `assets/moments.c` (`cc -O3 -Wall -Wextra -Werror`), verifies all 13 SHA-256 polynomial streams, and evaluates all 1,062 distinct dumped polynomials in 80-dps outward `mpmath.iv` to confirm all 96 table integers, the $\gamma = 1.20$ reversal, all 6 pass counts (`59/120, 57/120, 59/120` and `26/48`), and all 6 all-cut thresholds (`15/11`, `4/3`, `37/24`, and `1.5437927515047510...`).

## What the run cannot show

- In default mode (without `--replay-c`), the exhaustive $L = 12..24$ C moment generator is skipped for speed; pass `--replay-c` to replay all 13 streams and 96 table integers from scratch.
- Asymptotic onsets in Clause (a)(1), Clause (c)(1)–(2), and Clause (d)(1) are non-effective via `L13587`, Corvaja-Zannier (2005), and Ru-Vojta (1997) / Vojta (1999, Theorem 7.7).
