---
name: g1_tower/L377_u1_residual_collapse/evidence
desc: |
  Machine evidence for L377: tower/quantization/ledger lemmas and
  the GU display validated on real T-orbit windows, the SQ constant
  bracket, the 2^88 zero census as a certified inequality, the
  exhaustive 2^32 and 2^40 censuses (271 and 107 rows), and the 2^71
  extremal rows verified exactly.
tags: []
sources: []
created: 2026-07-23T20:48:04Z
updated: 2026-07-23T20:48:04Z
---

# g1_tower/L377_u1_residual_collapse/evidence

[[g1_tower/L377_u1_residual_collapse/_index|..]]

[[g1_tower/L377_u1_residual_collapse/evidence/main.py|main.py]]: Exact
verifier (exit 0 = green, ~0.7 s --quick, ~7 s full): re-certifies the
log2(3) fence prefix, validates LEMMA TOWER / LEMMA Q / the depth ledger
and the GU display on u = 1 mantissa-return windows harvested from real
T-orbits, brackets the SQ constant 57 ln3/(ln2)^2 and pins O*(71) by
boundary flip, and proves the 2^88 zero census by a single endpoint
inequality (no scan). Full mode recomputes the 2^32 and 2^40 censuses
exhaustively (271 and 107 rows, 52 multiples of q_13), verifies the 2^71
extremal rows and the per-O benchmark at O = 10^6 exactly, and a planted
fake constant must break the GU display. No floats anywhere.

***

`main.py` runs standalone on the `tools` evidence contract: exact
integer/rational arithmetic (no floats), deterministic, `--quick` and
full modes, exit 0 iff every check passes. Full mode recomputes the
2^32 and 2^40 censuses exhaustively (271 and 107 rows) in about 7
seconds; quick mode skips the 2^40 census and runs in under a
second.
