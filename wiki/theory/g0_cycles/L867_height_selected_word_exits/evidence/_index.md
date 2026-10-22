---
name: theory/g0_cycles/L867_height_selected_word_exits/evidence
desc: Exact finite reductions for the selected-word zero exclusion, literal descent below one hundred thousand, selected-word exit controls and retained adaptive rank counterexamples.
tags: []
sources: []
created: 2026-10-21T06:49:28Z
updated: 2026-10-21T06:49:28Z
---

# theory/g0_cycles/L867_height_selected_word_exits/evidence

[[theory/g0_cycles/L867_height_selected_word_exits/_index|..]]

[[theory/g0_cycles/L867_height_selected_word_exits/evidence/main.py|main.py]]: ...

***

From the repository root, run
`uv run --no-sync python wiki/theory/g0_cycles/L867_height_selected_word_exits/evidence/main.py`.
The default run uses exact integer or rational arithmetic and returns a
nonzero status on failure. It does not read cached output. Checks remain
active under `python -O`.
The expected runtime is a few seconds in the repository's Python
environment; no additional data files are required.

The proof-bearing finite work always runs in full, including with
`--quick`: the rational constant and height comparisons; all 559
odd-count bounds; and literal descent from all 49999 odd starts in
$[3,100000)$. The latter has a 10000-step guard per start, which fails
on exhaustion. This is a finite reduction of the selected-word period
case, not a numerical basis for general cycle exclusion. L328's external
irrationality measure is used by the prose proof and is not proved by
these checks.

Supplementary controls compare the selected affine word and its exact
repetition count with literal trajectories for odd anchors up to 20001
(1001 with `--quick`). They check the size bounds and contracting case.
The excluded anchor 1 retains its actual zero coordinate. The infinite
family in the linked
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/bounded_climb_exit_rank/height_selected_returns|adaptive-rank account]]
is tested at $r=14,30,46,62,126,254$; its proof is symbolic, not inferred
from these samples. Literal checks preserve the digit-count witness
1152771578875, the moving-coordinate failures on the chain from 31,
and the five-renewal chain from 827503 with cap five and fixed floor
827503. None of these controls asserts a general bound on renewals.
