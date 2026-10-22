---
name: theory/g1_tower/L828_single_run_companion_cover_bound/evidence
desc: |
  Complete bounded-height single-block inversion, compared with
  the reduced congruence criterion, actual branch words and the
  binary-cylinder counting bound.
tags: []
sources: []
created: 2026-10-20T15:26:00Z
updated: 2026-10-20T15:35:15Z
---

# theory/g1_tower/L828_single_run_companion_cover_bound/evidence

[[theory/g1_tower/L828_single_run_companion_cover_bound/_index|..]]

[[theory/g1_tower/L828_single_run_companion_cover_bound/evidence/main.py|main.py]]: ...

***

The entry point `main.py` treats all seeds `1<=n<=10000`.
For each seed it enumerates all possible smaller inverses of
the form `1^q 0^k`, using the proved bounds
`q<=floor(log_2 n)` and `k<=q-2`, and compares their existence
with the reduced `q_k` criterion. It directly checks every
integral value's parity word, endpoint and contraction inequality.

The driver checks the counting bound at heights
`1,2,3,10,100,1000,10000`, in all binary classes modulo
`1,2,4,8,16,32,64`. Named positive and negative examples include
the deep-prefix controls in the
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/prefix_mergers|merger account]].
Default and `--quick` have identical coverage and take a few
seconds. There are no external inputs or output files.

This bounded-height completeness does not test H1. The
[[theory/g1_tower/L828_single_run_companion_cover_bound/_proof|written proof]]
supplies the unbounded membership and density statements.
