---
name: theory/g2_divergence/L13614_overlap_repeated_block_cone_clause/evidence
desc: |
  Exact Python int, Fraction, and 60-digit mpmath verification for L13614:
  carry-distinctness thresholds at d = 5000, B'/P <= 11/10000, all r-table
  constants, piecewise s-block floors, and synthetic integer checks of overlap
  r = 3 across all four subcases plus shared-column term-level carry-restart.
tags: []
sources: []
created: 2026-12-07T10:35:00Z
updated: 2026-12-07T10:35:00Z
---

# theory/g2_divergence/L13614_overlap_repeated_block_cone_clause/evidence

[[theory/g2_divergence/L13614_overlap_repeated_block_cone_clause/_index|..]]

[[theory/g2_divergence/L13614_overlap_repeated_block_cone_clause/evidence/main.py|main.py]]: ...

***

## What is checked

[main.py](main.py) runs exact Python `int`, `Fraction`, and 60-digit `mpmath`
checks for
[[theory/g2_divergence/L13614_overlap_repeated_block_cone_clause/_index|L13614]]:

1. **Certified rational brackets and Lemma 1 threshold.** Verifies
   $2^{1054} < 3^{665}$, $3^{306} < 2^{485}$, the exact integer powers
   $2^{348} < 720(d + 1) d^{26.6} < 2^{349}$ at $d = 5000$, the positive
   derivative $> 0.61$, the $k_0 = 0$ bound $2(d + 1) < 2^{9 d / 10}$, and
   $B'/P \le 11/10000$ plus $(M + 2) 2^{\beta + 1} \le 2^{B'}$.
2. **Sharp $r \ge 3$ table and piecewise $s$-block constants.** Verifies all
   exact rational formulas $c_0(r), c_1(r), c_0^+(r), c_1^+(r)$, strict
   dominance $c_0(r) > c_0^+(r)$ and $c_1(r) > c_1^+(r)$, every certified
   table entry at $r \in \{3, 4, 5, 9, 17\}$, and the $s = 2$ piecewise floors
   ($\lambda_4 < 4.2059$, $z > 0.0205 P$ gen, $z > 0.0647 P$ crit,
   $z > 0.0870 P$ at $r_{\min} = 3, v \ge 1$).
3. **Synthetic exact integer overlap $r = 3$ and term-level carry-restart.**
   Across all four block-column geometries (1-column, disjoint multi-column,
   2-column boundary overlap, and 3-column boundary overlap), constructs exact
   integer cone-clause candidates with $V^2 \cdot v_0$ and verifies
   $2^W \mid 3^{A + k} L_0$ as well as shared-column term-level carry-restart
   $(\widetilde{Z}, \widetilde{S})$ with
   $\widetilde{Z} + \widetilde{S}(q^d, 2^{d'}) \in 2^\Delta \mathbb{Z}_{(2)}$.

Both `--quick` and full modes run in under one second.

## How to run

From the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13614_overlap_repeated_block_cone_clause/evidence/main.py
