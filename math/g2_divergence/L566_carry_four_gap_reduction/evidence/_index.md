---
name: g2_divergence/L566_carry_four_gap_reduction/evidence
desc: |
  The reduction's own arithmetic displays verified exactly: the
  pin-ceiling crossover deficit's sign (9 > 8) and its displayed
  7-place truncation of log2 3 - 3/2, by integer power
  certificates; the quoted registry constants are named
  hypotheses, not re-derived. Exit 0 = green (~2 s).
tags: []
sources: []
created: 2026-07-24T16:00:43Z
updated: 2026-08-05T02:50:54Z
---

# g2_divergence/L566_carry_four_gap_reduction/evidence

[[g2_divergence/L566_carry_four_gap_reduction/_index|..]]

[[g2_divergence/L566_carry_four_gap_reduction/evidence/main.py|main.py]]: Three
exact integer-power certificates pinning the crossover deficit
log2 3 - 3/2: its sign (9 > 8) and its displayed 7-place truncation
0.0849625 two-sidedly (3^80000 >= 2^126797, 3^5000000 < 2^7924813).
The quoted constants are consumed from live L540--L545 at tier 0 and
remain named hypotheses here, not re-derived.

[[g2_divergence/L566_carry_four_gap_reduction/evidence/verify/_index|verify/]]: Independent verification lane for L566: the pooled fresh-context verification report, whose recorded verdict refutes L566 as stated, kept beside harness/ -- the rerunnable warrant-audit and exact-arithmetic leg that reproduces the adverse finding.

***

One leg: `main.py` verifies the reduction's own arithmetic displays
exactly (the crossover deficit's sign and the displayed truncation of
log2 3 - 3/2, by integer power certificates); the registry constants
it quotes are named hypotheses of the reduction, not re-derived here.
Exit 0 = green, ~2 s.
