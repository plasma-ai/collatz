---
name: g1_tower/L376_no_u1_return_pw/evidence
desc: |
  Machine evidence for L376: the certified CF of log2(3) with the
  fence facts, the exhaustive fenced-measure sweep below q_14, the
  kappa = 57 optimality certificate, the benchmark and coverage
  tables by exact integer comparison, the reduction-collapse N*
  values, and LEMMA D validated on real T-orbit windows.
tags: []
sources: []
created: 2026-07-23T20:48:04Z
updated: 2026-07-23T20:48:04Z
---

# g1_tower/L376_no_u1_return_pw/evidence

[[g1_tower/L376_no_u1_return_pw/_index|..]]

[[g1_tower/L376_no_u1_return_pw/evidence/main.py|main.py]]: Exact
integer/rational verifier (exit 0 = green): the certified continued
fraction of log2(3) through index 530, the LEMMA PW slot bound
a_{k+1} + 2 <= 57 below the fence, the exhaustive fenced measure at
every q < q_14 = 10590737, kappa = 57 integer-optimality, the 53/100
constant, the benchmark brackets and the coverage and
reduction-collapse tables by pure integer power comparison, LEMMA D
end-to-end on harvested T-orbit windows, and a perturbed-product
control.

***

`main.py` runs standalone on the `tools` evidence contract: exact
integer/rational arithmetic (no floats), deterministic, `--quick` and
full modes, exit 0 iff every check passes. Full mode sweeps the
fenced measure exhaustively below q_14 = 10590737 in about 7
seconds; quick mode stops the sweep at 3e5 (past the binding site
q_13 = 190537) and runs in under a second.
