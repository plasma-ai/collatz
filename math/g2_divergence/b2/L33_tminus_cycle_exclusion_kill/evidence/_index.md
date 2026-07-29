---
name: g2_divergence/b2/L33_tminus_cycle_exclusion_kill/evidence
desc: |
  Machine evidence for L33: exhaustive Lemma-M word counts on
  residues for T, T_minus, and mixed (Nd) systems at j = 2 and j = 3
  (all depths to 9), the degenerate negative control breaking without
  (Nd), the three T_minus cycles and the {5 * 2^m} non-reaching-1
  family by exact orbit arithmetic, and the tight Ax3 checked
  directly on integer ranges against the level-map prediction.
tags: []
sources: []
created: 2026-07-23T20:15:30Z
updated: 2026-07-23T20:37:26Z
---

# g2_divergence/b2/L33_tminus_cycle_exclusion_kill/evidence

[[g2_divergence/b2/L33_tminus_cycle_exclusion_kill/_index|..]]

[[g2_divergence/b2/L33_tminus_cycle_exclusion_kill/evidence/main.py|main.py]]:
Exact integer verifier (~0.3 s full, `--quick` shrinks depths and ranges):
Lemma-M word counts of exactly 2^j residue classes per depth-k word,
exhaustively to k = 9 for T, T_minus, and mixed j = 2 and j = 3 (Nd) systems;
the degenerate j = 2 control whose uniform count breaks without (Nd); the three
T_minus cycles, their disjointness, and the {5 * 2^m} non-reaching-1 family by
exact orbit arithmetic; the tight Ax3 on integer ranges to N = 2^16 by direct
orbit computation cross-checked against the level-map prediction; and the
sigma(10) = 1 consistency remark.

***

One entry point. `main.py` proves nothing -- it certifies: the residue
counts the induction predicts, the (Nd) boundary from both sides, the
witness cycles by exact arithmetic, and the tight Ax3 by direct orbit
computation cross-checked against the level maps.
