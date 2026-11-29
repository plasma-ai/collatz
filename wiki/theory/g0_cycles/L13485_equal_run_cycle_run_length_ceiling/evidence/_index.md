---
name: theory/g0_cycles/L13485_equal_run_cycle_run_length_ceiling/evidence
desc: |
  Certified interval arithmetic for the run-length ceiling: the constant
  of the ceiling, the inequality that excludes the remaining case, the
  monotonicity of the bound in its level, and the thresholds the claim
  page tabulates.
tags: []
sources: []
created: 2026-11-29T07:15:20Z
updated: 2026-11-29T07:15:20Z
---

# theory/g0_cycles/L13485_equal_run_cycle_run_length_ceiling/evidence

[[theory/g0_cycles/L13485_equal_run_cycle_run_length_ceiling/_index|..]]

[[theory/g0_cycles/L13485_equal_run_cycle_run_length_ceiling/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L13485_equal_run_cycle_run_length_ceiling/evidence/main.py

The full run takes about 5 seconds; `--quick` leaves out the last row
of the table. Exit status 0 means every check passed.

[The claim](../_index.md) is a composition of four claims and a
published theorem. This run does not rerun their evidence or any
published computation. It checks the arithmetic that
[the proof](../_proof.md) adds, in ball arithmetic at 256 bits: a
comparison counts only when it is certain for every real number in the
balls compared, and an integer part is taken only when it is unique.

**What is checked.**

1. `log2(120 / ln 2) < 15/2`, the constant of the ceiling (C').
2. The bound `B(r)` increases with r over the admissible levels, for
   every run length from 13 to 2000. The proof shows this for every run
   length from 13 on.
3. The inequality that excludes the remaining case, in the form it has
   before the proof's estimates are applied, for every run length from
   13 to 5000; and the proof's inequality (Q) at run length 13. The
   proof shows (Q) for every run length from 13 on.
4. The table of the claim page: for each listed bound X on `log2 K`,
   every run length from the listed `k_0` to the cap of the proof's
   last section is excluded, and `k_0 - 1` is not.
5. The three lower bounds for `log2 K` on the claim page, at run
   lengths 43, 100 and 200.

**Scope.** The table and the lower bounds are consequences of the claim
at particular values. The claim itself is the inequality for every run
length from 13 on and every admissible level, which the proof
establishes from its inputs.
