---
name: research/spine_potential/no_nontrivial_t_cycles_l526/leads/no_bounded_term_reduction
desc: |
  Closed (refuted): no bounded-term reduction of the m-block closure equation
  exists. Content-freeness blocks rescaling, wrap quantization blocks
  recentering, multiplicative independence of 2 and 3 conserves the
  monomial count, and x is word-determined — so "absorb the rest into
  x" and every fixed-term-count normal form fails structurally.
  Fences proposals feeding the m-block demand to fixed-arity
  machinery. Reopen only with an explicit term-count-reducing
  identity checked at a toy cell.
tags: []
sources: []
research_state: closed
review_status: unreviewed
created: 2026-07-31T05:20:35Z
updated: 2026-09-05T00:54:50Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/leads/no_bounded_term_reduction

[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/_index|..]]

***

**Status: dead** (an obstruction entry, tier-0 recorded).

**The obstruction.** The m-block closure equation carries one
monomial per block, and four independent structural facts jointly
deny every reduction to a bounded number of terms: (i) the equation
is content-free — no common factor can be divided out to merge terms
(rescaling is blocked); (ii) the wrap contribution is quantized —
recentering shifts move integer wrap counts, not continuous
parameters, so no choice of origin cancels terms; (iii) 2 and 3 are
multiplicatively independent, so distinct block monomials
2^(e_i) 3^(k_i) never combine — the monomial count is conserved under
every unit substitution; (iv) the free variable x is word-determined
— it is pinned by the word's own data, so "absorb the remaining
terms into x" merely renames the demand without reducing its arity.
Consequence: fixed-arity machinery (two-term unit equations,
three-term S-unit shelves, Pillai-type results) cannot receive the
m >= 3 demand by any normal form; instruments must engage the
unbounded term count directly (stratification, divisibility sieves,
per-rotation size tests).

**Scope.** Every proposal whose first move is a normal form with
boundedly many terms for the general m-block demand. Out of scope:
strata that are GENUINELY two-term-reducible (the reduction there is
a property of the stratum, not a normal form for the general demand)
— that class is exactly the reach of the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/opposite_symbol_reciprocity_ladder/_index|opposite-symbol
route]].

**Reopen if** a term-count-reducing identity is exhibited explicitly
and survives an exact check at one toy cell — the four blocks above
say where such an identity must cheat, so the check is cheap.
