---
name: theory/g1_tower/L13728_prefix_truncated_log_depth_exclusions_and_moving_slope_blaschke_rigidity/evidence
desc: |
  Pure-Python 60-digit mpmath.iv and exact rational Fraction verification
  suite for L13728 checking the 42.02%/46.95%/49.41% thresholds,
  q^2 - 1 < 3/C_chain, Piece-1 Mahler < 5/2 and Piece-2/3 constants,
  moving-slope rational bounds, and sharp 1/120 ten-cut witness inequalities.
tags: []
sources: []
created: 2026-12-08T14:35:00Z
updated: 2026-12-08T14:35:00Z
---

# theory/g1_tower/L13728_prefix_truncated_log_depth_exclusions_and_moving_slope_blaschke_rigidity/evidence

[[theory/g1_tower/L13728_prefix_truncated_log_depth_exclusions_and_moving_slope_blaschke_rigidity/_index|..]]

[[theory/g1_tower/L13728_prefix_truncated_log_depth_exclusions_and_moving_slope_blaschke_rigidity/evidence/main.py|main.py]]: ...

***

The verification driver [main.py](main.py) runs 60-digit `mpmath.iv` interval
arithmetic and exact `Fraction` arithmetic to verify:

1. Clause (a): 60-digit certified enclosures for $\mu$, $q$,
   $C_{\mathrm{chain}} = 2.507486475969...$, the prefix thresholds
   `0.494148204003...`, `0.420204967168...`, `0.469579945993...`, the
   two-piece margin $q^2 - 1 = 1.134069342941... < 3/C_{\mathrm{chain}} = 1.196417220491...$,
   and exact rational DP verification of $\max_k \mathbb{P}(S_l = k)^2 < \pi/(3 l)$
   for $l = 1..15$.
2. Clause (b): 60-digit certified values of $U_1, U_2, U_3$ at $\{3\alpha\}^+$,
   Piece-1 fourth-power Mahler bound $2^{4 U_1} = 2.469267191369... < 5/2$,
   Piece-3 bound $2^{4 U_3} = 39.677529... < 64$, exact $2$-adic pole
   valuations $v_2(z_0) = \{11, 5, 9\} > q U_i$, and global enclosure
   $U_i < \min(c_i, 2 + t - \rho_i - 1/6)$ across 256 sample phases.
3. Clause (c): exact rational checks of all moving-slope exclusion scores
   (`53/52`, `25/23`, `74/73`, `321/320`, `184167/1919375 < 1/10`, 9-cut LP
   dual `< 13/200`) and live verification of the greedy 10-cut halt at
   $\{3\alpha\}^+$ (`entrance <= 120989933/67200000`, halting at piece 5).

## What the run cannot show

To keep default verification well under 5 seconds, [main.py](main.py) checks
all exact rational inequalities, 60-digit constants, random-halves DP, and
the 10-cut greedy halt live. The exhaustive `23,418`-leaf 6-piece moving
enumeration (`74/73`), the 1,024-interval global phase enclosure, and the
500-inequality 50-interval `1/120` witness certificate (`min slack = 4803835365011 / 78643200000000000`)
were independently verified in pure-`Fraction` arithmetic ($\approx 30\text{s}$).

Run from the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/g1_tower/L13728_prefix_truncated_log_depth_exclusions_and_moving_slope_blaschke_rigidity/evidence/main.py
```
