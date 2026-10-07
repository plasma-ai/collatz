---
name: research/g0_cycles/marf_no_decrease_certificate_l167/doors/richer_observables
desc: |
  Door (open): descent formats whose atoms read unboundedly many
  2-adic digits with cancellation -- signed digit functionals,
  scale-mixing potentials -- or non-linear-form observables with
  unbounded orbit nu2 but no entry jump. No fixed-linear-form atom
  can discount the climb-entry jump, so such atoms leave the killed
  class; the floating-point margin exploration prices the entry: a
  survivor must absorb a +K(L3-1) log-gain on all-ones windows.
tags: []
sources: []
status: open
created: 2026-07-23T17:20:00Z
updated: 2026-10-07T20:48:13Z
---

# research/g0_cycles/marf_no_decrease_certificate_l167/doors/richer_observables

[[research/g0_cycles/marf_no_decrease_certificate_l167/doors/_index|..]]

***

**Status: open.**

**The target.** A descent format whose 2-adic side is richer than
finitely many nu2-of-linear-form atoms: observables reading
unboundedly many digits with cancellation (signed weight sums over
digit indicators, non-monotone digit functionals, potentials mixing
scales), or non-linear-form observables whose nu2 grows along orbits
without exhibiting an entry jump. Both leave the killed class: the
climb-entry jump is an unbounded upward jump in every trailing-ones
read (nu2 of a form c(x+1)) and no fixed linear-form atom can
discount it, but a functional that reweights digits across scales
can in principle see the jump coming and discount it.

**Why the lane is genuinely open, and hard.** The kill consumes
exactly two structural facts about the class: each atom's read is
pinned by finitely many low digits away from its jump locus, and the
jump hits each atom linearly and independently. An observable
violating either fact evades the recession reduction -- the linear
program simply has no row for it. But the margin face is a real
quantitative demand, not bookkeeping: with the Archimedean atom normalized
(alpha >= 1), the best candidate in the killed class overshoots by
exactly K(L3-1) at every tested template (L3 = log2 3), and the
binding window is the all-ones (deep climb) window. This margin is
L167's Annex A exploration, floating-point and evidence-layer only,
with no claim weight. Any survivor must produce a
+K(L3-1)-scale gain on those windows from its richer 2-adic side --
the digits available there are a single maximal trailing-ones block,
so the cancellation structure has one run to work with. Bounded-nu2
observables are gamma-absorbable and dead (Annex B); cutoffs and
monotone rescalings are dead (Annexes B, C); the survivor has to be
genuinely scale-mixing.

**What entering here would establish.** The clause-inventory reading of the
kill says the format died because its congruence side was too weak
to stabilize its single order-consuming atom. A working scale-mixing
atom would be the first order-coupled congruence observable in the
program -- exactly the "richer order-coupled atoms" the inventory
names as the survivor requirement -- and would carry past this kill
to face the amortized (Proposition 2) and lexicographic (Annex D)
walls with new rows the linear program has never carried.
