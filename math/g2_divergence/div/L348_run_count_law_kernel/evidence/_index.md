---
name: g2_divergence/div/L348_run_count_law_kernel/evidence
desc: |
  Machine evidence for L348: letter dichotomy + step zones
  exhaustively on every window P = 4..1000, Lemma T pinning /
  balance / per-word cover / interval convexity / left-special
  uniqueness / complexity per window and word length, the
  run-count law and its exactly-linear cap brute-forced on every
  window P = 4..2000 (non-dyadic included), the dyadic threshold
  table with L3 = L** exact, the supersession grid, and the b134
  witness re-verified exactly. Exit 0 = green.
tags: []
sources: []
created: 2026-07-24T01:18:13Z
updated: 2026-07-24T04:55:40Z
---

# g2_divergence/div/L348_run_count_law_kernel/evidence

[[g2_divergence/div/L348_run_count_law_kernel/_index|..]]

[[g2_divergence/div/L348_run_count_law_kernel/evidence/main.py|main.py]]:
Exhaustive exact-integer verification of the letter dichotomy and step zones on
every window to P = 1000, the word machinery (Lemma T pinning, balance, cover
counts, interval realizers, complexity p_W(m) <= m + 1), the run-count law and
exactly-linear cap brute-forced on every window to P = 2000, the dyadic
threshold table j = 2..64, the supersession scope grid, and the recorded
51-dwell kernel witness at the 2^134 scale. `--quick` ~0.15 s, full ~0.7 s.

[[g2_divergence/div/L348_run_count_law_kernel/evidence/verify/_index|verify/]]:
Second-route check for L348 from the fresh-context adversarial round: full brute
force of every clause (dichotomy, zones, pinning, balance, convexity with hole
detection, DIRECT left-special counting, complexity, law, linear cap) on six
random non-dyadic windows with P in (2000, 60000), the adversarial P = 3^10,
degenerate windows P = 4..9 covering all cut mod-3 classes, and near-threshold
windows bracketing the linear-cap activation. Exit 0 = all attacks survived.

***

One deterministic suite: parts (a)-(d) brute-forced fresh on
every window in range (the law itself, not a sample of it),
the exact threshold and supersession tables, and the recorded
b134 witness re-verified. ~0.15 s quick, ~0.7 s full; exact
integers in every verdict path; exit 0 = green. The recorded
Lean artifact is provenance, not evidence, and is not consumed.
