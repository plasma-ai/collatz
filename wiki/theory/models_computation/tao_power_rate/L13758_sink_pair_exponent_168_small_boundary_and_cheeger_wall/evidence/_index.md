---
name: theory/models_computation/tao_power_rate/L13758_sink_pair_exponent_168_small_boundary_and_cheeger_wall/evidence
desc: |
  Zero-assert flint.arb and exact int/Fraction verification suite for L13758
  certifying all analytic thresholds (2.979492999..., 5.8974232...,
  6.5283529..., Haar beta = 0.633971523939...), exact inverse-tree DP through
  depth 14 (B_14 = 149 at 996452, mean squares 6/3..1066/81), AL Table 2.2
  w^+(30) tilting (2^30 A(3/2) < 2^51, 1 + 0.14*xi < 1.04), arithmetic zero
  cuts, 5x+1 13-vertex giant chain, and live strict k=14 4-map graph census.
tags: []
sources: []
created: 2026-12-10T01:28:00Z
updated: 2026-12-10T01:28:00Z
---

# theory/models_computation/tao_power_rate/L13758_sink_pair_exponent_168_small_boundary_and_cheeger_wall/evidence

[[theory/models_computation/tao_power_rate/L13758_sink_pair_exponent_168_small_boundary_and_cheeger_wall/_index|..]]

[[theory/models_computation/tao_power_rate/L13758_sink_pair_exponent_168_small_boundary_and_cheeger_wall/evidence/main.py|main.py]]: Zero-assert `flint.arb` and exact `int`/`Fraction` verification driver for L13758 Clauses (a)–(c).

***

The verification driver [main.py](main.py) uses 60-digit `flint.arb` ball
arithmetic and exact Python `int`/`Fraction` arithmetic (zero bare `assert`s,
zero uncertified floats) to check:

1. **Analytic thresholds (Clauses (a)–(c)):** certified `flint.arb` enclosures
   for $K_* = 4.818841679306...$, the exact deep-arrival threshold
   $0.84/\gamma_{30} + b_*/a_0 = 2.979492999... < 2.98$, the shallow-load
   thresholds $K_* + b_*/a_0 = 5.8974232...$ and $K_* + 1/a_0 = 6.5283529...$,
   the Haar multiplicative minimizer $t_* = 0.52420506921751075412...$,
   $m(t_*) = 0.86374428122430567770...$, and rate
   $\beta = 0.63397152393935861369...$, and the $5x+1$ drift
   $2\log_2 5 - 4 = +0.64385618977... > 0$.
2. **Exact inverse-tree DP & Applegate–Lagarias Table 2.2 tilting (Clause (b3)):**
   - First four exact mean squares $6/3, 32/9, 192/27, 1066/81$ and total sums
     $4^j$; full depth-14 DP ($3^{14} = 4{,}782{,}969$ residues in full mode;
     depth-10 DP plus direct exact recursion $b_{14}(996452) = 149$ in
     `--quick`) verifying $B_{14} = 149$ at $v = 996452$ and the clocked
     $0.087 k$ exponent $H_2(1/\sigma) + 2(0.087)(\log_2 149)/14 = 1.03967947... < 1.04$.
   - Exact integer evaluation of Applegate–Lagarias Table 2.2 $\mathbf{w}^+(30)$
     (31 entries, sum $9788$, $2^{30} A(3/2) = 2{,}015{,}098{,}045{,}331{,}155 < 2^{51}$)
     and certified `flint.arb` tilting bounds $(9/4)^{a_0/\sigma} < 2$,
     $\xi = 0.27844665... < 0.285$, and $1 + 0.14\xi = 1.0389825... < 1.04$.
3. **Witnesses and live strict-graph census:** run alignment $l \in \{2, \dots, 7\}$,
   arithmetic zero-cut witnesses ($39 \bmod 96$ isolated; $103 \bmod 288$ with
   odd child $p = (8 r - 5)/9 \equiv 11 \pmod{16}$), internal Cheeger bridge
   paths $13 \to 5 \to 1$ and $85 \to 1$, the 13-vertex $5x+1$ giant chain
   $1849 \to \dots \to 8024901 \to 78368177$, and live exact strict-graph
   enumeration across all four maps at $k = 14$ ($k = 12$ in `--quick`)
   verifying exact sinks, $U$, $P_{\mathrm{sink}}$, peak, exit, $\max W$,
   $C_1$, the $13 \to 5$ subtree cut, exact weight-$1$ atoms at odd multiples
   of $a$, and the exact last-small-vertex decomposition `(4)`.

## What the run cannot show

The driver certifies all analytic constants, depth-14 inverse-tree widths,
Applegate–Lagarias Table 2.2 integer/tilting inequalities, arithmetic cut
witnesses, and finite strict-graph identities; the asymptotic theorems
(Clauses (a)–(c)) are proved on [the proof page](../_proof.md).

## Commands and runtime

Run from the repository root (default full mode takes under 2 seconds;
`--quick` takes under 1 second):

```sh
uv run --no-sync python -O \
  wiki/theory/models_computation/tao_power_rate/L13758_sink_pair_exponent_168_small_boundary_and_cheeger_wall/evidence/main.py
uv run --no-sync python -O \
  wiki/theory/models_computation/tao_power_rate/L13758_sink_pair_exponent_168_small_boundary_and_cheeger_wall/evidence/main.py --quick
```
