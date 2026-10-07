---
name: research/g0_cycles/m92_free_kills_l374/doors/m94_wide_cells
desc: |
  Open: the m = 94 wide cells at spine-2 do NOT close under the
  kills, the ladder, or the FIFO instrument -- three k <= 2 residual
  cells totaling ~1.56e21 points, with measured power-law
  certification tails (alpha ~ 0.31, five cells). Paths: return-time
  mathematics at m >= 94, or a verified floor at 2^74 - 1 (every
  X*_j(94) < 2^74 - 1, exact).
tags: []
sources: []
status: open
created: 2026-07-23T19:20:00Z
updated: 2026-10-07T21:11:25Z
---

# research/g0_cycles/m92_free_kills_l374/doors/m94_wide_cells

[[research/g0_cycles/m92_free_kills_l374/doors/_index|..]]

***

The honest boundary of
[[theory/g0_cycles/L374_m92_free_kills/_index|L374's free-kill and ladder
closures]]. At m = 94 the spine-2 window
X*_2(94) = 9258477707015769427028 is wide (~0.82 T_2), and K6's
uniform B0 edge ends: its branch-free defect persistence stops at
step 2 (the step-3 defect renormalizes to small values on some
branches), so K6's window-wide inequality does not extend past
m = 93 (K5's (2,-3) kill does hold full-window at m = 94). What
remains at k <= 2 after the kills is three cells — (1,+1)@m94
(~9.1e20 points), (2,-1)@m94 (K6-shrunk to
442,119,144,905,105,480,540 points), and (2,+3)@m94 (~2.08e20 points
above the (3T/4)-edge) — plus the k >= 3 slice residual, the m = 93
fat positive mass being the lock tower N ~ 2^{k-1} alone.

The FIFO instrument measures WHY these do not close cheaply: the
class-certified mass follows a power-law tail with exponent
alpha ~ 0.31 (measured at five cells), so certification-by-drain has
unbounded marginal cost — kills continue branch-by-branch, never
window-wide. Two known ways through: return-time mathematics at
m >= 94 (new inequalities on the residual's orbit statistics), or
a verified floor — every spine window top satisfies
X*_j(94) < 2^74 - 1 (exact), so a verified computational floor at
2^74 - 1 would retire the whole m = 94 spine duty at once, the same
multi-target floor that
[[research/g0_cycles/rc0_statement_l367/doors/h_2e74_purchase/_index|RC-0's
2^74-floor door]] records.
