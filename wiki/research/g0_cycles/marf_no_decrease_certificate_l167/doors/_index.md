---
name: research/g0_cycles/marf_no_decrease_certificate_l167/doors
desc: |
  Doors on L167: the two survivor axes of the MARF kill --
  richer_observables (open: atoms reading unboundedly many 2-adic
  digits with cancellation, which must absorb a +K(L3-1) log-gain on
  all-ones windows) and relaxed_schedules (open: unbounded window
  schedules, vanishing thresholds, measure-relaxed decrease --
  descent semantics outside the killed quantifier shape); a third
  door, state_gated_jsr, is walled by an exact conjugation witness.
tags: []
sources: []
created: 2026-07-23T17:30:00Z
updated: 2026-10-07T21:23:57Z
---

# research/g0_cycles/marf_no_decrease_certificate_l167/doors

[[research/g0_cycles/marf_no_decrease_certificate_l167/_index|..]]

[[research/g0_cycles/marf_no_decrease_certificate_l167/doors/relaxed_schedules/_index|relaxed_schedules/]]: Door (open): descent notions outside the killed quantifier shape
-- window schedules k(x) growing unboundedly in x (beyond every
K_max), decrease thresholds delta(x) -> 0, and measure-relaxed
(almost-every-window) decrease where single bad windows do not
refute. Proposition 2 kills all schedules bounded by a fixed
K_max uniformly; these three relaxations are what remains of the
schedule axis.

[[research/g0_cycles/marf_no_decrease_certificate_l167/doors/richer_observables/_index|richer_observables/]]: Door (open): descent formats whose atoms read unboundedly many
2-adic digits with cancellation -- signed digit functionals,
scale-mixing potentials -- or non-linear-form observables with
unbounded orbit nu2 but no entry jump. No fixed-linear-form atom
can discount the climb-entry jump, so such atoms leave the killed
class; the floating-point margin exploration prices the entry: a
survivor must absorb a +K(L3-1) log-gain on all-ones windows.

[[research/g0_cycles/marf_no_decrease_certificate_l167/doors/state_gated_jsr/_index|state_gated_jsr/]]: Door (walled): the state-gated JSR / adelic Barabanov program -- in
the pole coordinate u = x + c/3 the Syracuse step is exactly linear,
and the program's root claim was that the nonnegative-matrix / PF /
JSR / antinorm toolbox exists only at c = +1. The root claim is
false: diag(1/c, 1) conjugates the pole-coordinate family exactly to
the c = +1 family for every odd c, so all matrix-level content is
c-blind; this door's evidence carries the exact-rational witness.

***

The kill leaves exactly two ways out, and they are orthogonal:
change the atoms (richer_observables) or change the descent demand
(relaxed_schedules). Everything in between -- cutoffs, monotone
rescalings, lexicographic stacks, adaptive schedules up to a fixed
K_max, the coercivity conjunction, the 3n-1 twin -- is killed on the
claim page and its _proof.md, the adaptive schedules (Proposition 2)
and lexicographic stacks (Annex D) at prose level. The two escape
doors are open: neither escape is certified viable, and each page
states the obstacle its escape must clear; the third door,
state_gated_jsr, is walled by an exact conjugation witness.
