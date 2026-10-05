---
name: research/g0_cycles/duty_atlas_descent_l370/doors/hover_branch
desc: |
  Door (open): close the hover branch of the general-cell dichotomy.
  Descent is settled by this claim; a nonvanishing checkpoint sum
  (hover) has an unconditional norm floor at every gcd >= 2 cell,
  but the floor sits ~66 bits below what a kill needs at the corner.
  Hover content thins fast: the first hover-vacuous live cell is
  rung 94 spine-3, and content persists only on small-eps even-d
  cells (each CF generation's doubled corner, where T = F).
tags: []
sources: []
status: open
created: 2026-07-23T18:40:00Z
updated: 2026-09-05T00:54:50Z
---

# research/g0_cycles/duty_atlas_descent_l370/doors/hover_branch

[[research/g0_cycles/duty_atlas_descent_l370/doors/_index|..]]

***

**Status: open.**

**The other half of the dichotomy.**
[[theory/g0_cycles/L370_duty_atlas_descent/_index|L370 settles the descent
half]]; at every cell with
d = gcd(K, A) >= 2, a cycle-equation solution either descends
(periodic word — emptied below 184 by this claim) or hovers: its
checkpoint sum in Z[zeta_L] is nonzero, forcing a norm floor — some
conjugate has absolute value >= 1, which translates to a positive
lower bound on the hover offset. The bound is unconditional but
quantitatively weak: at the corner cell it sits roughly 66 bits
below what an exclusion needs. Closing the hover branch at the live
cells is the remaining content of the window dichotomy.

**Where hover matters.** Hover content thins quickly along the
atlas: the even-spine content law admits only small even
checkpoint indices, odd-prime-only spines fall below the verified
no-cycle floor from entry, and the first hover-vacuous live cell
appears already at rung 94 (spine-3). Persistent content
concentrates on the small-eps even-d cells — each continued-fraction
generation's doubled corner, exactly where the T = F threshold
identity holds ([[theory/g0_cycles/L371_t_equals_f/_index|L371]]). Any
quantitative attack should therefore be evaluated at doubled corners,
not generic cells.
