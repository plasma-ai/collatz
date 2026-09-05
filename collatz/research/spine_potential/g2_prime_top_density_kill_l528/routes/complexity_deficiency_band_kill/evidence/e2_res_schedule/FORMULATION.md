---
name: research/spine_potential/g2_prime_top_density_kill_l528/routes/complexity_deficiency_band_kill/evidence/e2_res_schedule/FORMULATION
title: P2 formulation fixed before execution
desc: The pre-registered P2 formulation, fixed before the history search ran -- pins, repair scope (W4 pre-step only), and falsification conditions.
tags: []
sources: []
created: 2026-07-30T19:16:11Z
updated: 2026-07-30T19:16:11Z
---

# P2 formulation fixed before execution

Original lead: **E2 re-materialization**.

Probe exactly the plan's recipe.  Locate, from the parent branch/history and
starting at commit `15a0cc73`, the archived RESOLVE package source script
whose recorded SHA-256 begins `cbe2c267`.  Preserve the source bytes and its
hash.  Repair only W4: its loop must test the L581 altitude at the pre-step
`A(j)` and must not multiply the odd-step numerator by 3 before that test.
Run a self-contained deterministic materialization to horizon 200,000 and
check, with exit-determining assertions:

1. `schedule.bin` SHA-256 begins `72335028`;
2. exactly 23 completed cycles satisfy W1--W6;
3. exactly 199,966 length-35 windows are checked;
4. repaired W4 counts are 82 <= 1620 for theta=4 and 196 <= 6480 for
   theta=16.

Arithmetic is exact integer/rational arithmetic.  The history search is
bounded by `timeout 120s`; the materialization and independent audit are each
bounded by `timeout 300s`.  A mismatch in any pinned datum falsifies the
re-materialization as probed.  Passing all pins establishes only recovery of
the word-level countermodel package: it supplies no fixed realizer and does
not settle (RES).
