---
name: theory/g2_divergence/L962_positive_two_state_rank_obstruction/evidence
desc: |
  Exact odd-length carry permutations, complete positive realizations,
  noncomplementary and singular rank increases, and one long actual
  segment check the boundaries of the analytic two-state obstruction.
tags: []
sources: []
created: 2026-10-21T16:02:37Z
updated: 2026-10-21T16:02:37Z
---

# theory/g2_divergence/L962_positive_two_state_rank_obstruction/evidence

[[theory/g2_divergence/L962_positive_two_state_rank_obstruction/_index|..]]

[[theory/g2_divergence/L962_positive_two_state_rank_obstruction/evidence/main.py|main.py]]: ...

***

The driver supplements the
[[theory/g2_divergence/L962_positive_two_state_rank_obstruction/_proof|analytic
proof]]. It enumerates all 677 periodic blocks at lengths 1, 3, 5, 7
and 9 and checks their multiplier loops and permutations. For each it
replays zero, one and two repetitions inside an actual positive `110`
segment, checking all guards, both canonical ends, the fixed residue
and the complete final carry. This gives 2031 finite segment controls.

Two explicit positive matrix pairs check literal rank increases at 64
repetitions: a noncomplementary invertible pair and a pair of rank-one
matrices. A third pair sharing its positive eigenvector checks one
actual orbit segment of 64 macros, whose endpoints gain eleven bits.
Damaging the output word or dropping its final positive carry bit must
be rejected. All exact inputs are displayed in `main.py`; no discovery
output or solver is a premise.

From the repository root, run
`uv run --no-sync python wiki/theory/g2_divergence/L962_positive_two_state_rank_obstruction/evidence/main.py`.
The expected runtime is a few seconds. Standard-library integer
arithmetic and the shared Checker are the only dependencies. Full and
quick modes have the same scope, and no files are written.

These finite checks neither establish the uniform real-parameter
theorem nor exclude a bounded-depth divergent orbit. The adjacent
proof supplies the infinite argument. All checks are author work by
Plasma AI, with no independent tier.
