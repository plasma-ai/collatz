---
name: theory/g0_cycles/L2536_height_guarded_placement_count/evidence
desc: "Exact rotation, height and residue checks for two counterexamples, one common target and a positive control."
tags: []
sources: []
created: 2026-12-22T21:03:15Z
updated: 2026-12-22T21:08:03Z
---

# theory/g0_cycles/L2536_height_guarded_placement_count/evidence

[[theory/g0_cycles/L2536_height_guarded_placement_count/_index|..]]

[[theory/g0_cycles/L2536_height_guarded_placement_count/evidence/main.py|main.py]]: ...

***

From the repository root run
`uv run --no-sync python wiki/theory/g0_cycles/L2536_height_guarded_placement_count/evidence/main.py`.
The full check takes a few seconds or less. The `--quick` option omits
the second counterexample. Checks remain active under `python -O`.

The program uses integer arithmetic throughout. It computes each
rotated numerator separately, checks the cyclic steps and verifies
both boundaries of each displacement range in the
[[theory/g0_cycles/L2536_height_guarded_placement_count/_refutation|counterexamples]].
For each of the two sources the full product gives 138240 sums,
five divisible by 39409 and none divisible by 275863. For each source
the program verifies that the common target has the same primitive
period and gcd and a strictly smaller maximum.

For the control $(1,2,2,3,2,2)$ the caps are $(2,2,2,1,1,1)$.
All 216 vectors satisfy the cyclic constraints because each cap is
at most the following run length. Four give zero modulo $1307551$.
These three rational inputs do not test the ordinary case $G=D$.
