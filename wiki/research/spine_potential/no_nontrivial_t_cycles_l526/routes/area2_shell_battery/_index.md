---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/area2_shell_battery
desc: |
  Five tests for divisibility in the two-defect family. The
  remaining question concerns their extension to the straddle
  class. The uniform exclusions in L576 and L587, at tier 0,
  use a different argument.
tags: []
sources: []
status: open
created: 2026-07-29T21:11:00Z
updated: 2026-12-24T11:56:11Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/area2_shell_battery

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/_index|..]]

***

**Status: open.**

This question concerns the extension of a finite family of
tests to further words. The two distinct unit changes have
a uniform exclusion in [[theory/g0_cycles/L576_uniform_area2_exclusion/_index|L576]]. A single change of size
two is treated in [[theory/g0_cycles/L587_single_seam_shell_all_magnitudes/_index|L587]]. Both are at tier 0 and follow
from [[theory/g0_cycles/L15014_two_units_of_displacement/_index|L15014]]. The tests below are separate from those
proofs.

## The battery

Five steps, in kill order: (1) size bound at the cell; (2) 3-adic pin on
the late defect positions; (3) 2-adic pin on the early positions;
(4) CRT join at the seam, folded via `2^A == 3^K (mod Delta)`; (5)
head-fold with the pair block on the positive-word head. Measured on the
two-defect non-wrap stratum by exact arithmetic: 3,120 + 185,440 +
880,464 configurations at `j = 5, 7, 8` respectively, zero survivors.
The architecture is the area-1 shell proof
([[theory/g0_cycles/L372_area1_shell/_index|L372]], tier 0) lifted one
dimension: a 2-D regime cover whose conditions are inequalities in the
cell's convergent data, large levels closed by
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]] (tier 1), finite
scans at failure levels.

## The design fence (runs FIRST)

Any word family built on this template runs the deviation-gap pre-check
before depth is spent: the caps of
[[theory/g0_cycles/L575_corner_deviation_gap_fence/_index|L575]] (tier 0, the
repaired fence: its orbit laws are unconditional, and its cell
translation carries the hypothesis `v_2(n+1) < A`, which the corner
window satisfies since `n + 1 < 2^74 < 2^A`) -- cited with that
hypothesis, never in an unconditional form. A family whose first block
position violates the surviving caps is dead at design time.

## Honest fences (what the template does not establish)

The template is the uniformity TEMPLATE, not the closer: the sign wall
sits at area 4 (wrap-pair collapse changes shape), the stratum is
confined to the top m-band (Theorem M inside
[[theory/g0_cycles/L372_area1_shell/_index|L372]], tier 0, confines area `<= 2`
to `m >= L - 2`, while candidate minima sit at `m = 92` -- the recorded
obstruction to any literal two-defect g3), and the staircase-span law
measures area in CF-local room. The battery transports; the stratum does
not reach the corner accounting.

## Posed sub-problem

Lift the battery onto the straddle residual the two-defect frontier
names -- the `r = 2` straddle class
([[research/spine_potential/no_nontrivial_t_cycles_l526/leads/straddle_class_frontier/_index|straddle-class
frontier]] counts 7357 configurations at level seven that
resist a common shift, including 2514 straddles). The three
shifts in L576's separate staircase argument cover all 7357.
Its audit is ungraded. L15014 already excludes the straddle
class. The question here is how the five tests adapt to the
straddle geometry (the seam crosses the fold, so the CRT join at step 4
is the step that changes). First cheap probe: run steps 1-3 verbatim on
the 2,514 resisting straddles at `j = 7` and tabulate the survivors per
step. This measures how much the first three tests explain.

## Lens

Sign-site: the +1 enters at the positive-word head-fold (step 5) and at
`Delta > 0` cell selection; integrality-consuming by design -- the CRT
pins read the positional structure of the cycle numerator, the licensed
lane the fixture doctrine names. Twin answer: the battery's measured
strata sit on `Delta > 0` cells the twin never inhabits; its mirror is
uninstantiated, not assumed.
