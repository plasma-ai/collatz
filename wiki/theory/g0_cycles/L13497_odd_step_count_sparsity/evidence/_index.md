---
name: theory/g0_cycles/L13497_odd_step_count_sparsity/evidence
desc: |
  Certified arithmetic for the sparsity of odd-step counts: the exponents
  and the constant, the step for one gap, the convexity step, the bound
  on evenly split gaps, the threshold against the restriction of one
  cycle, and a control.
tags: []
sources: []
created: 2026-11-29T10:06:35Z
updated: 2026-11-29T10:06:35Z
---

# theory/g0_cycles/L13497_odd_step_count_sparsity/evidence

[[theory/g0_cycles/L13497_odd_step_count_sparsity/_index|..]]

[[theory/g0_cycles/L13497_odd_step_count_sparsity/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L13497_odd_step_count_sparsity/evidence/main.py

The run takes under a second; `--quick` uses shorter ranges. Exit status
0 means every check passed.

Comparisons are made in ball arithmetic and count only when they hold
for every real number in the balls.

**What is checked.**

1. The exponents `133/10`, `133/143` and `10/143`, and the constant 180.
2. The step for one gap, in the form [the proof](../_proof.md) uses, for
   every gap up to `10^5` and both integers next to the gap's multiple of
   `log2 3`.
3. The convexity step on every vector of gaps with sum at most 16.
4. For 2005 lengths H, that the largest number of evenly split gaps the
   margin budget allows stays below the bound of
   [the claim](../_index.md).
5. The constant `180^(10/143)`, between `1437/1000` and `1438/1000`.
6. The length beyond which the bound is below a quarter of the length,
   bracketed between `7.3 * 10^10` and `7.4 * 10^10`.
7. A control: the counts 1 to 200 satisfy the step for every gap, but
   their margins sum to more than a quarter and they exceed the bound.
   Without the collective margin the conclusion fails.

**What is not checked.** L13496, L328 and the published verification
below `2^68` are inputs and are not rerun. The finite checks accompany
the proof and do not replace it.
