---
name: theory/g2_divergence/L875_joint_prefix_survivor_completion/evidence
desc: |
  Exact inverse-chain certificates and joint completions for every
  capped parity word of length at most seven, at bounds one through
  three, with all 64 leading seven-bit words represented for each.
  Finite controls do not prove the infinite distribution statement.
tags: []
sources: []
created: 2026-10-21T00:13:12Z
updated: 2026-10-21T00:13:12Z
---

# theory/g2_divergence/L875_joint_prefix_survivor_completion/evidence

[[theory/g2_divergence/L875_joint_prefix_survivor_completion/_index|..]]

[[theory/g2_divergence/L875_joint_prefix_survivor_completion/evidence/main.py|main.py]]: ...

***

Run `main.py` from the repository root with `uv run --no-sync python`.
Default and `--quick` agree. The driver uses exact integers, writes no
files, and runs in seconds. The 256 backward edges certify complete
convergence and depth-one survival of the endpoint values. For every
capped word of lengths one through seven and `B=1,2,3`, the driver
checks the actual initial orbit and the endpoint leading into that
chain. The word counts are 86, 175, and 222, respectively; all 64
leading words of length seven occur for each, giving 30,912 joint
prefix pairs. The largest first-cover index is 148. No floating-point
test is used for equidistribution, and no finite list proves it.
The driver also checks the `110` affine return map on all seeds
`3 (mod 8)` below `2^12`; clause (c)'s obstruction is a written
compactness argument, not a finite search for potentials.
Clause (d)'s growing equal-zero-count return family is checked at
`r=0,...,8`, including its actual seven-step prefix and power-of-two
endpoint; the two 54-bit complementary blocks are checked exactly.
