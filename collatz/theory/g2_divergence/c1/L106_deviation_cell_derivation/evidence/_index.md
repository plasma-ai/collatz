---
name: theory/g2_divergence/c1/L106_deviation_cell_derivation/evidence
desc: |
  Machine evidence for L106: the coding solutions' genuine words and
  the class bijection, the window dictionary against independent
  two-rig step simulation, the opening closed forms with the full
  sign trichotomy (m = 5 flip and silent zero), the m = 3 and m = 5
  deviation tables via Lemma A's indicators, and the boundary law
  against direct count differences. Exact integers, exhaustive
  enumeration, no sampling.
tags: []
sources: []
created: 2026-07-23T20:29:05Z
updated: 2026-09-05T00:54:50Z
---

# theory/g2_divergence/c1/L106_deviation_cell_derivation/evidence

[[theory/g2_divergence/c1/L106_deviation_cell_derivation/_index|..]]

[[theory/g2_divergence/c1/L106_deviation_cell_derivation/evidence/main.py|main.py]]: ...

[[theory/g2_divergence/c1/L106_deviation_cell_derivation/evidence/verify/_index|verify/]]: Second-route check for L106, preserved from the fresh-context
adversarial verification round: the m = 3 deviation table verified
by direct two-rig simulation at l = 15..20 (beyond the filed
l <= 14), the closed-form trichotomy tested at fresh m in
{7, 9, 11, 13}, and the window dictionary matched set-exactly
against simulation at m = 7, 9. Exit 0 = all checks green.

***

`main.py` re-derives the deviation tables from the dictionary alone
and cross-checks every layer against independent step-by-step
simulation of both signed rigs: 15 checks, exit 0 = green. `--quick`
runs the table on l <= 12, j <= 6 (10 of the 12 recorded m = 3 cells
are in range) in ~0.1 s; the full run reproduces the complete 12-cell
table on l <= 20, j <= 7 and re-verifies the boundary law on l <= 14,
j <= 8 in ~1 s.
