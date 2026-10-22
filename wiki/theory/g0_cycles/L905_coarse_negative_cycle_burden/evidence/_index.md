---
name: theory/g0_cycles/L905_coarse_negative_cycle_burden/evidence
desc: |
  Fresh negative trajectories through absolute value 267, rational
  exponent margins and exact finite controls of the rotation that
  escapes kernel zeros. The infinite implication rests on the proof.
tags: []
sources: []
created: 2026-10-21T06:29:54Z
updated: 2026-10-21T06:29:54Z
---

# theory/g0_cycles/L905_coarse_negative_cycle_burden/evidence

[[theory/g0_cycles/L905_coarse_negative_cycle_burden/_index|..]]

[[theory/g0_cycles/L905_coarse_negative_cycle_burden/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/theory/g0_cycles/L905_coarse_negative_cycle_burden/evidence/main.py`.
Default and `--quick` run the same checks and write no files.
Expected runtime is a few seconds. All arithmetic is integer or rational;
no floating-point sine comparison or cached orbit report is used.

The declared code dependency is the research-owned
`wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/evidence/util/coarse_shadow_checks.py`.
It resolves from this entry point by a repository-relative path.
The entry point calls its constant, literal shadow and negative-kernel
controls, and freshly follows all 267 negative starting values. It
checks that deleting the five-cycle makes that finite check fail.

The kernel controls use each of the three known negative words at 64
and 128 repetitions and prefixes `(10)^(r*r)`. These prefixes check
the exact rotation and numerator-separation identities; they are not
a census in the asymptotic narrow-density family. Rational logarithm
series include explicit remainder bounds. The uniform upper estimate
and the all-cycle implication are not inferred from a finite sample.
