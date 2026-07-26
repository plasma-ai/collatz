---
name: g1_tower/L378_consecutive_germ_empty/evidence
desc: |
  Machine evidence for L378: exhaustive zero-law check over all deep
  starts below 2^24, every structural proof step swept exactly, the
  two Diophantine kill lanes, the threshold-w fixed-point scan, the
  pair identity and germ-return drift floors on a deterministic
  battery, and the direct fence check to q = 20000.
tags: []
sources: []
created: 2026-07-23T20:12:25Z
updated: 2026-07-23T20:12:25Z
---

# g1_tower/L378_consecutive_germ_empty/evidence

[[g1_tower/L378_consecutive_germ_empty/_index|..]]

[[g1_tower/L378_consecutive_germ_empty/evidence/main.py|main.py]]: Exact
integer/rational verifier: the depth readings, descent adjacency and corridor
opening, the small basin, the Diophantine kill lanes and cycle-balance integer
forms, the zero law exhaustively (every deep start below 2^24 full / 2^18
quick walked to its next deep point -- zero germ returns), the F_w fixed-point
scan, the pair identity and germ-return drift on a deterministic battery, the
1/(57 q) fence for all q <= 20000, and the fenced-quantum constants. ~1.5 s
quick, ~7 s full.

***

`main.py` runs standalone on the `tools` evidence contract: exact
integer/rational arithmetic (no floats), deterministic, `--quick` and
full modes, exit 0 iff every check passes. Full mode exhausts the
zero law over all deep starts below 2^24 in about 7 seconds; quick
mode covers 2^18 in under 2 seconds.
