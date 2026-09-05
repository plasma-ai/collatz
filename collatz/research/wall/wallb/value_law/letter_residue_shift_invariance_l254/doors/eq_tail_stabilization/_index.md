---
name: research/wall/wallb/value_law/letter_residue_shift_invariance_l254/doors/eq_tail_stabilization
desc: |
  Open door: the general-E structure of the equality locus --
  EQ_c(r, .) eventually periodic with period dividing D_{r+1},
  constant-FALSE tails as the period-1 case. The missing lemma is
  optimal-word residue-pattern stability past the strip: P1 moves
  realized words, but census minima compare values across cells.
tags: []
sources: []
status: open
created: 2026-07-23T23:45:00Z
updated: 2026-09-05T00:54:50Z
---

# research/wall/wallb/value_law/letter_residue_shift_invariance_l254/doors/eq_tail_stabilization

[[research/wall/wallb/value_law/letter_residue_shift_invariance_l254/doors/_index|..]]

***

**Target.** The general-E claim the page's strip/tail section
fences: EQ_c(r, .) is eventually periodic with period dividing
D_{r+1} = ord_{q^{r+1}}(2), the observed constant-FALSE tails
being the period-1 case. In-window support: total EQ agreement at
lag D_{r+1} for r <= 2 both signs, and tails covering at least
D_{r+1}/2 consecutive realized cells there (which already refutes
any shorter-period non-constant tail inside the window).

**What is missing.** P1 shifts individual realized words; the EQ
predicate compares census MINIMA, i.e. value optima over whole
cells. The gap is a stabilization lemma for the optimizers:
past the strip, the rho-minimizing word's per-letter residue
pattern mod D_{r+1} should become a function of E mod D_{r+1}
alone (min-pattern stabilization under budget growth). With that
lemma, P1 transports the minimizer along E -> E + D_{r+1} and the
block algebra of L253 transports its value, making EQ_c(r, .)
periodic outright. Without it, a minimizer could keep migrating
between residue patterns as E grows, and the tail claim stays
in-window.

**Routes recorded.**

- **Value route.** The spine-growth value law
  ([[theory/wall/wallb/value_law/L264_spine_growth_skeleton/_index|L264]]
  terrain)
  prices cheapest INTO-u budgets; a growth law for those budgets
  would bound how far a migrating minimizer can wander and could
  force stabilization directly. This is the same mechanism gap as
  the spine-growth question -- progress there transfers here.
- **Pattern route.** Enumerate realized residue patterns mod
  D_{r+1} at small r and track which pattern wins per E residue
  class; in-window the winner is constant per class at r <= 2.
  A hands-on proof at r = 1 (single letter, patterns = residues)
  looks approachable and would be the first unconditional tail
  theorem past the window.

**Fence discipline.** Any progress must keep the width-law
lesson in view: both closed-form width extrapolations died at
depth 8 (L262) while every fenced value survived. The door's
target is the periodicity STRUCTURE, not any particular onset or
width formula.
