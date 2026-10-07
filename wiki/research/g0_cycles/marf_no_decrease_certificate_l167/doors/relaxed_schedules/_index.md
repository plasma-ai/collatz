---
name: research/g0_cycles/marf_no_decrease_certificate_l167/doors/relaxed_schedules
desc: |
  Door (open): descent notions outside the killed quantifier shape
  -- window schedules k(x) growing unboundedly in x (beyond every
  K_max), decrease thresholds delta(x) -> 0, and measure-relaxed
  (almost-every-window) decrease where single bad windows do not
  refute. Proposition 2 kills all schedules bounded by a fixed
  K_max uniformly; these three relaxations are what remains of the
  schedule axis.
tags: []
sources: []
status: open
created: 2026-07-23T17:20:00Z
updated: 2026-10-07T21:01:41Z
---

# research/g0_cycles/marf_no_decrease_certificate_l167/doors/relaxed_schedules

[[research/g0_cycles/marf_no_decrease_certificate_l167/doors/_index|..]]

***

**Status: open.**

**The target.** Keep the MARF atom language but change the descent
demand. Three relaxations survive the kill because they leave its
quantifier shape: (i) state-dependent window schedules k(x) with no
uniform bound K_max -- Proposition 2's dichotomy needs the "every
k <= K_max fails" quantifier, and a schedule allowed to grow with x
can outrun each fixed family member; (ii) vanishing thresholds
delta(x) -> 0 as x grows -- the kill produces windows with
Delta R > -delta for every FIXED delta > 0, which no longer refutes
a demand whose delta shrinks along the family; (iii)
measure-relaxed decrease (almost every window), where single bad
windows do not refute. The killer families are thin residue classes
but not null ones: at each depth t a family member class (the CLIMB
start x = 2^t - 1 mod 2^{t+1}, density 2^{-(t+1)}) has positive
density, so an exceptional set of starts of density zero cannot
absorb it, and the four family constraints of the fixed-K kill
still bind; what this relaxation must give up is a positive-density
exceptional set, or counting bad windows along each orbit rather
than among starts.

**Why the lane is genuinely open, and hard.** Each relaxation buys
survival exactly by giving up what made the certificate useful. An
unbounded schedule k(x) must still be computed and verified per
start, and the certificate's global consequence (no divergent orbit,
or a cycle bound) now needs a well-foundedness argument over a
non-uniform step relation -- the bookkeeping the fixed-K format
existed to avoid. A vanishing delta(x) breaks the telescoping sum
that converts per-window decrease into a global height bound unless
delta(x) is summable along orbits, which reintroduces a quantitative
demand the climb families again test. The measure-relaxed version is
the deepest: the killer windows are rare, but orbits are not
measure-theoretic objects -- a single orbit can visit the thin
classes infinitely often, so almost-everywhere decrease certifies
nothing per orbit without an additional recurrence or ergodicity
input, which is its own open problem.

**What entering here buys.** The schedule axis is the only one where
the kill's uniformity visibly ends: Proposition 2 stops at fixed
K_max, and nothing on L167's page or its evidence constrains
schedules beyond it. A worked relaxation -- even a conditional one -- would
locate the exact boundary of the climb-entry jump's reach and say
whether the obstruction is the atom language (see the
richer_observables door) or the descent semantics itself.
