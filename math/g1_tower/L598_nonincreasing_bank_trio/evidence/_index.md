---
name: g1_tower/L598_nonincreasing_bank_trio/evidence
desc: |
  Machine controls for the non-increasing-bank lead: the tail
  exclusion's control (frozen-solution enumeration, the D0 = 99
  crossover with persistence certificate, corpus scan with zero
  crash-bound violations, longest-run census) and the quantitative
  form's control (exact E-iterates, the strict-hop law, the deep-regime
  emptiness check, both essential-hypothesis mutations) — exact
  integers throughout, no floats in any verdict.
tags: []
sources: []
created: 2026-07-29T23:30:00Z
updated: 2026-07-29T23:41:42Z
---

# g1_tower/L598_nonincreasing_bank_trio/evidence

[[g1_tower/L598_nonincreasing_bank_trio/_index|..]]

[[g1_tower/L598_nonincreasing_bank_trio/evidence/main.py|main.py]]:
the aggregating entry point — runs both controls below at their
documented domains (`--m-max 2000 --g-max 64 --d-max 400
--seed-max 100000`), writing the NBT-Q payload under `output/`; exit 0
iff both runs exit 0 and end GREEN.

[[g1_tower/L598_nonincreasing_bank_trio/evidence/nbtq_control.py|nbtq_control.py]]:
the quantitative form's control — Q1 the crossover and `E(D) > D iff
D >= 99` on `[1, 400]`; Q2 exact iterates `E(99), E², E³, E⁴ = 103, 127,
444, 6,627,434,399`, gated against these exact values (a wrong iterate is
a failure, not a printout); Q3 an independent frozen-solution enumeration
by a third method (ord-based); Q4 corpus scan (1,056,632 hops: 21,818
frozen, zero crash-bound violations, zero strict-law violations, deep
regime empty; the anchor-stream walk fails loudly if `--step-cap`
truncates any stream — a truncated census is never certified); M1/M2
essential-hypothesis mutations (330 non-frozen violators;
constant-mutation fires on the solution table). Run:
`python3 nbtq_control.py --m-max 2000 --g-max 64 --d-max 400
--seed-max 100000 --json <path>.json`; expect
`NBTQ CONTROL RESULT GREEN`, `failure_count: 0`.

[[g1_tower/L598_nonincreasing_bank_trio/evidence/nonincreasing_bank_exclusion_control.py|nonincreasing_bank_exclusion_control.py]]:
the tail exclusion's control — S1 frozen-solution enumeration (exactly
three solutions on `m <= 2000, g <= 64, d <= 400`, all `d' = 1`); S3
least forbidden landing 139 at `d = 800`; S4 the `D0 = 99` crossover
(holds at 99, fails at 98, persistence certificate); S5 the corpus
longest-run census (longest non-increasing run 19, at seed `2^107 − 1`).
Run: `python3 nonincreasing_bank_exclusion_control.py --m-max 2000
--g-max 64 --d-max 400 --seed-max 100000`; expect
`EXCLUSION CONTROL RESULT GREEN`, `failure_count: 0`.

***

Two controls under one entry point: main.py runs the tail exclusion's
control and the quantitative form's control at their documented
domains and is green only if both end GREEN. Every verdict is an
exact-integer comparison, and a truncated census fails loudly rather
than certifying silently.
