---
name: theory/g1_tower/L376_no_u1_return_pw/evidence
desc: |
  Machine evidence for L376: the certified CF of log2(3) with the
  fence facts, the exhaustive fenced-measure sweep below q_14, the
  kappa = 57 optimality certificate, the benchmark and coverage
  tables by exact integer comparison, the reduction-collapse N*
  values, and LEMMA D validated on real T-orbit windows.
tags: []
sources: []
created: 2026-07-23T20:48:04Z
updated: 2026-09-05T00:54:50Z
---

# theory/g1_tower/L376_no_u1_return_pw/evidence

[[theory/g1_tower/L376_no_u1_return_pw/_index|..]]

[[theory/g1_tower/L376_no_u1_return_pw/evidence/main.py|main.py]]: ...

***

`main.py` runs standalone on the `tools` evidence contract: exact
integer/rational arithmetic (no floats), deterministic, `--quick` and
full modes, exit 0 iff every check passes. Full mode sweeps the
fenced measure exhaustively below q_14 = 10590737 in about 7
seconds; quick mode stops the sweep at 3e5 (past the binding site
q_13 = 190537) and runs in under a second.
