---
name: research/spine_potential/no_nontrivial_t_cycles_l526/leads/no_bounded_term_reduction
desc: |
  Closed (refuted): no bounded-term reduction of the m-block closure equation
  by rescaling, recentering or absorption into x. Content-freeness
  blocks rescaling, wrap quantization blocks recentering, and x is
  word-determined, so "absorb the rest into x" fails; multiplicative
  independence of 2 and 3 keeps distinct block monomials distinct but
  does not prevent additive merging (3^k + 2*3^k = 3^(k+1)), so normal
  forms that merge terms by carries are not excluded. Fences
  proposals feeding the m-block demand to fixed-arity machinery.
  Reopen only with an explicit term-count-reducing identity checked
  at a toy cell.
tags: []
sources: []
research_state: closed
review_status: unreviewed
created: 2026-07-31T05:20:35Z
updated: 2026-10-07T22:37:25Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/leads/no_bounded_term_reduction

[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/_index|..]]

***

**Status: dead** (an obstruction entry, tier-0 recorded). Fact (iii)
below was corrected on 2026-10-07: it had said that distinct block
monomials never combine and that the monomial count is conserved,
which additive merging refutes, and the consequence is narrowed to
the moves the four facts block.

**The obstruction.** The m-block closure equation carries one
monomial per block, and four independent structural facts jointly
deny a reduction to a bounded number of terms by rescaling,
recentering, coincidence of terms or absorption into x: (i) the
equation is content-free — no common factor can be divided out to
merge terms (rescaling is blocked); (ii) the wrap contribution is
quantized — recentering shifts move integer wrap counts, not
continuous parameters, so no choice of origin cancels terms; (iii) 2
and 3 are multiplicatively independent, so distinct block monomials
2^(e_i) 3^(k_i) are distinct integers and no two coincide — this does
not prevent additive merging (3^k + 2 * 3^k = 3^(k+1)), so it blocks
merges by coincidence, not merges by carries; (iv) the free variable
x is word-determined — it is pinned by the word's own data, so
"absorb the remaining terms into x" merely renames the demand without
reducing its arity. Consequence: fixed-arity machinery (two-term unit
equations, three-term S-unit shelves, Pillai-type results) cannot
receive the m >= 3 demand by any of these moves; a normal form that
merges block monomials by carries is not excluded by these facts.
Short of an explicit carry identity, instruments must engage the
unbounded term count directly (stratification, divisibility sieves,
per-rotation size tests).

**Scope.** Every proposal whose first move is a normal form with
boundedly many terms for the general m-block demand, reached by
rescaling, recentering, coincidence of terms or absorption into x;
a carry-merging normal form is not covered. Out of scope:
strata that are GENUINELY two-term-reducible (the reduction there is
a property of the stratum, not a normal form for the general demand)
— that class is exactly the reach of the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/opposite_symbol_reciprocity_ladder/_index|opposite-symbol
route]].

**Reopen if** a term-count-reducing identity is exhibited explicitly
and survives an exact check at one toy cell — the four blocks above
say which moves such an identity cannot use, leaving carries between
block monomials, so the check is cheap.
