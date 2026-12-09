---
name: theory/g1_tower/L13728_prefix_truncated_log_depth_exclusions_and_moving_slope_blaschke_rigidity/evidence
desc: |
  Pure-Python 60-digit mpmath.iv and complete outward-directed exact Fraction
  verification suite for L13728 checking all Clause (a) thresholds and DP,
  the 1,024-interval global enclosure and jump table for Clause (b), and all
  live moving-slope enumerations (53/52, 25/23, 74/73, 321/320, 9-cut LP/DP,
  and the full 10-cut < 1/120 exclusion + 500-inequality sharp 1/120 equality
  witness).
tags: []
sources: []
created: 2026-12-08T14:35:00Z
updated: 2026-12-08T22:00:00Z
---

# theory/g1_tower/L13728_prefix_truncated_log_depth_exclusions_and_moving_slope_blaschke_rigidity/evidence

[[theory/g1_tower/L13728_prefix_truncated_log_depth_exclusions_and_moving_slope_blaschke_rigidity/_index|..]]

[[theory/g1_tower/L13728_prefix_truncated_log_depth_exclusions_and_moving_slope_blaschke_rigidity/evidence/main.py|main.py]]: Pure-Python 60-digit `mpmath.iv` and complete outward-directed exact `Fraction` verification driver for L13728.

***

The verification driver [main.py](main.py) runs 60-digit `mpmath.iv`
interval arithmetic and outward-directed pure standard-library `Fraction`
certificates without bare `assert`s to verify:

1. **Clause (a):** 60-digit certified enclosures for $\mu$, $q$,
   $C_{\mathrm{chain}} = 2.507486475969...$, the prefix thresholds
   `0.494148204003...`, `0.420204967168...`, `0.469579945993...` (all
   strictly below $1/\alpha$), the two-piece margin
   $q^2 - 1 = 1.134069342941... < 3/C_{\mathrm{chain}} = 1.196417220491...$,
   and exact rational DP verification of $\max_k \mathbb{P}(S_l = k)^2 < \pi/(3 l)$
   for $l = 1..15$.
2. **Clause (b) (Cell 1, live):** 60-digit enclosures for $U_1, U_2, U_3$ at
   $\{3\alpha\}^+$, Piece-1 Mahler bound $2^{4 U_1} = 2.469267191369... < 5/2$,
   Piece-3 bound $2^{4 U_3} = 39.677529... < 64$, exact $2$-adic pole
   valuations $v_2(z_0) = \{11, 5, 9\} > q U_i$, exact jump-table brackets
   at $j \in \{1, 2, 3, 5, 8, 10, 17\}$, and the complete **1,024-subinterval**
   exact `Fraction` global enclosure $U_i < \min(c_i, 2 + t - \rho_i - 1/6)$
   across all $t \in [0, 1]$.
3. **Clause (c) moving-slope enumerations (Cells 2–4, live in default mode):**
   - Exact 3-piece `53/52` (`45413547869857/45440096060000 < 19999/20000`),
     3-piece high-phase `25/23` (`379748297852774/380224744527375 < 1`), and
     the complete `23,418`-leaf 6-piece `74/73` enumeration (`6297461/6300000 < 1`);
   - Exact 7-piece two-plateau `321/320` density floors, dominance tests,
     and ordinary capacity (`2582450058223260987639163989741 / 2595668303858472488813085349808 < 1`),
     plus the 8-interval `1/2500` moving-to-ordinary transfer (`184167/1919375 < 1/10`);
   - Exact 12-phase 9-cut historical propagation (`1988867/10^6` at
     $\{5\alpha\}^+$), 6 surviving orders, explicit LP dual
     (`973400796426737/15000000000000000 < 13/200`), and 9-cut `1/10`
     oscillation-`1/100` empty terminal DP.
4. **Clause (c) sharp `1/120` ten-cut certificate (Cells 5–6, live):**
   - Complete outward-directed `< 1/120` exclusion starting from universal
     `base10 = 2033/8400`, two high-phase passes (`47/100`, `1/2`), phases
     `j = -4, -2, 1`, discrete `{2 alpha}^+` bag minimum `1033/2100`,
     historical subtraction `265679/537600`, entrance `120989933/67200000`,
     and greedy halt at `{3 alpha}^+` (using lower brackets on cost and
     upper brackets on gain);
   - Complete **50-interval, 500-inequality** exact `Fraction` equality
     witness at oscillation `1/120`, constructing ordered schedules and
     outward-bounded entrance heights on all 50 intervals and certifying
     minimum normalized slack `4803835365011 / 78643200000000000 > 0`;
   - Exact all-phase 9/11/12-cut ordered-inequality controls.

## What the run cannot show

In default mode ($\approx 12\text{s}$), [main.py](main.py) runs **every**
finite certificate of L13728 live in outward-directed exact `Fraction`
arithmetic (passing `--quick` skips only the 23,418-leaf 6-piece search and
the 12-phase 9-cut DP, completing in $\approx 1\text{s}$). Analytic and
algebraic steps in Clauses (a)–(c) are verified by reading
[_proof.md](../_proof.md).

Run from the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/g1_tower/L13728_prefix_truncated_log_depth_exclusions_and_moving_slope_blaschke_rigidity/evidence/main.py
```
