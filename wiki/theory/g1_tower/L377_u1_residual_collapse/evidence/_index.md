---
name: theory/g1_tower/L377_u1_residual_collapse/evidence
desc: |
  Machine evidence for L377: tower/quantization/ledger lemmas and
  the GU display validated on real T-orbit windows, the SQ constant
  bracket, the 2^88 zero census as a certified inequality, the
  exhaustive 2^32 and 2^40 censuses (271 and 107 rows), and the 2^71
  extremal rows verified exactly.
tags: []
sources: []
created: 2026-07-23T20:48:04Z
updated: 2026-09-05T00:54:50Z
---

# theory/g1_tower/L377_u1_residual_collapse/evidence

[[theory/g1_tower/L377_u1_residual_collapse/_index|..]]

[[theory/g1_tower/L377_u1_residual_collapse/evidence/main.py|main.py]]: ...

***

`main.py` runs standalone on the `tools` evidence contract: exact
integer/rational arithmetic (no floats), deterministic, `--quick` and
full modes, exit 0 iff every check passes. Full mode recomputes the
2^32 and 2^40 censuses exhaustively (271 and 107 rows) in about 7
seconds; quick mode skips the 2^40 census and runs in under a
second.
