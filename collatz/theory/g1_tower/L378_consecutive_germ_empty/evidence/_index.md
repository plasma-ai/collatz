---
name: theory/g1_tower/L378_consecutive_germ_empty/evidence
desc: |
  Machine evidence for L378: exhaustive zero-law check over all deep
  starts below 2^24, every structural proof step swept exactly, the
  two Diophantine kill lanes, the threshold-w fixed-point scan, the
  pair identity and germ-return drift floors on a deterministic
  battery, and the direct fence check to q = 20000.
tags: []
sources: []
created: 2026-07-23T20:12:25Z
updated: 2026-09-05T00:54:50Z
---

# theory/g1_tower/L378_consecutive_germ_empty/evidence

[[theory/g1_tower/L378_consecutive_germ_empty/_index|..]]

[[theory/g1_tower/L378_consecutive_germ_empty/evidence/main.py|main.py]]: ...

***

`main.py` runs standalone on the `tools` evidence contract: exact
integer/rational arithmetic (no floats), deterministic, `--quick` and
full modes, exit 0 iff every check passes. Full mode exhausts the
zero law over all deep starts below 2^24 in about 7 seconds; quick
mode covers 2^18 in under 2 seconds.
