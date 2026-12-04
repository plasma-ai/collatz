---
name: theory/models_computation/L12017_alternating_run_clock_floor
title: "A GE clock floor with unbounded switches"
desc: "Alternating-run divisibility gives a common lower bound when at most 28 adjacent digit pairs are equal."
tags: []
sources: []
id: "L12017"
statement: "For the native partial map 128t'=243t-d, d in {8,9}, let B and r be the depth and switch count of the unique finite incoming history of a positive integer t, as in L9907. If B-r<=29 then R_*(t)=bitlen(t^100)-200B+105r>=-4608. For B>0 the condition means at most 28 equal adjacent digit pairs, and permits unbounded B and r. No lower bound for all histories or exclusion of all infinite native block words is asserted."
status: proved
tier: 0
depends_on: [L9907]
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T11:15:59Z
---

# A GE clock floor with unbounded switches

[[theory/models_computation/_index|..]]

[[theory/models_computation/L12017_alternating_run_clock_floor/_proof|_proof]]: Exact run divisibility and rational height bounds prove R_*>=-4608 on B-r<=29.

***

**Statement.** For the native partial map 128t'=243t-d, d in {8,9}, let B and r be the depth and switch count of the unique finite incoming history of a positive integer t, as in L9907. If B-r<=29 then R_*(t)=bitlen(t^100)-200B+105r>=-4608. For B>0 the condition means at most 28 equal adjacent digit pairs, and permits unbounded B and r. No lower bound for all histories or exclusion of all infinite native block words is asserted.

**Standing.** Author-recorded, tier 0. The [full proof](_proof.md) has no
independent examination or Lean verification.

**Dependency roles.** [[theory/models_computation/L9907_integer_switch_clock/_index|L9907 supplies the intrinsic incoming history and paid signed clock]].
The alternating-run bound controls its lower value only on the stated subset.

**How to verify.** From the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/nonlinear_divisibility_reserves/source_ordered/continuation_accounting/evidence/main.py
```

The declared finite tests include all 8190 words of lengths 1..12 at
their least compatible incoming roots, and long words with one or 29
alternating runs. They supplement the proof and do not extend its domain.
The [digit account](../../../research/models_computation/nonlinear_divisibility_reserves/source_ordered/continuation_accounting/digit_accounting.md) states the
remaining uniform bound and exact limitations of the paired residues.

## Roadmap

The stated partial floor is closed at author standing. A common floor
for unbounded B-r and r remains open, separately from both added block
languages and from the full-unit rank construction.
