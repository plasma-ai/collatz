---
name: research/models_computation/per_r_buchi_definability_l274/doors/untaken_roads
desc: |
  OPEN, recorded not planned: two roads never taken against the
  uniform-in-r wall. (a) r-as-input parameterized or regular-cost
  automata — narrowed by Reading A's section bound: any reopening
  needs a mechanism that evades it, not more instances. (b)
  base-3-side or mixed-base logics for the tower — genuinely open
  and outside this claim's scope (the tower moduli are 3-powers,
  invisible to base-2 logics by FACT B).
tags: []
sources: []
status: open
created: 2026-07-23T17:54:11Z
updated: 2026-09-05T00:54:50Z
---

# research/models_computation/per_r_buchi_definability_l274/doors/untaken_roads

[[research/models_computation/per_r_buchi_definability_l274/doors/_index|..]]

***

**Status: open — registry material if the uniform wall is ever
reopened; recorded, not planned.**

Two roads were identified but never taken when the uniform-in-r sentence was
killed as posed (see
[[research/models_computation/per_r_buchi_definability_l274/doors/the_uniform_sentence/_index|the_uniform_sentence]]):

- **Parameterized / regular-cost automata with r as input.** Move
  the uniformity question out of FO(N, +, V_2) into a machine
  model whose size or cost is allowed to depend on the parameter
  (parameterized automata, regular cost functions, or families
  indexed by advice). NARROWED by Reading A's section bound: a
  fixed finite-state object with r on a track still has O(log r)
  sections, so any positive result in such a model must come from
  a mechanism the section bound does not see (cost semantics,
  advice growth, or non-finite-state parameter handling). More
  per-r instances can never decide this road either way.
- **Base-3-side or mixed-base logics.** The tower moduli are
  3-powers: {3^r} is not 2-recognizable (FACT B) but trivially
  3-recognizable, so a base-3 or mixed-base logic
  (FO(N, +, V_3), Buchi-3 automata on the modulus track, or a
  two-base product logic) could express the r-indexed family
  directly. Genuinely open, and outside this claim's scope: the
  per-r decidability of L274 consumes only base-2 automaticity at
  fixed r (E enters through 2^E mod 3^r, a value-sort congruence
  — no exponent predicate, no Cobham-Semenov conflict), while a
  mixed-base uniform object would have to negotiate
  Cobham-Semenov head-on.

Neither road is priced beyond these notes; both start from the
kill door's routes as the bar to clear.
