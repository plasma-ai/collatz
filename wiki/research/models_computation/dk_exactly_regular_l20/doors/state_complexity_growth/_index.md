---
name: research/models_computation/dk_exactly_regular_l20/doors/state_complexity_growth
desc: |
  Dormant door: characterize the growth of the minimal D_k state
  counts. The nine even-k data points grow about x1.8 per two
  levels — exponential but far below the 2^k trie bound — and odd-k
  minimal sizes are not claimed (a reviewer harness computes them). Open program: minimal
  sizes at odd k, counts beyond k = 18, and a structural account
  (which classes share comparators, how the Beatty dip levels of
  L21 shape the state count) turning the observed rate into a
  theorem.
tags: []
sources: []
status: dormant
created: 2026-07-23T16:30:00Z
updated: 2026-10-07T20:06:37Z
---

# research/models_computation/dk_exactly_regular_l20/doors/state_complexity_growth

[[research/models_computation/dk_exactly_regular_l20/doors/_index|..]]

***

**Dormant** (nothing wrong; nobody has pushed).

**The program.** The claim records exact minimal counts at nine even levels and
two observations filed as data, not claims: growth about x1.8 per two levels,
and every effective threshold M_c in {0, 1}. Three natural extensions. (i) Odd
k: the construction works verbatim at odd k, but no minimal count is asserted;
the claim's retained reviewer harness computes an odd-k table k = 1..17 whose
non-Beatty levels repeat the k-1 size — file the counts as a claim and explain
the shape. (ii)
Beyond k = 18: the constructed automaton has 2^k trie states before
minimization, so pushing past 18 wants either a smarter direct construction
(build the minimal machine without materializing the trie) or a streaming
minimizer; direct product-composition chains of one-step transducers are known
to blow up in memory well before this range, so the per-class threshold route is
the viable one. (iii) Structure: the minimal count is determined by the residual
classes of the threshold family {(c, M_c)}; since M_c only takes values 0 and 1,
the machine is essentially the characteristic automaton of the set of classes
with a dip level, refined by the M_c = 1 exceptions — and the dip levels sit at
the Beatty positions of
[[theory/models_computation/L21_fixed_level_obstruction/_index|L21]]. A structural
account through [[theory/models_computation/L21_fixed_level_obstruction/_index|L21]]'s
first-dip census could turn the observed growth rate into a theorem and predict
counts without construction.

**What opening it would take.** For (i) and (ii), engineering on
the existing evidence harness. For (iii), a counting argument over
first-dip classes per level — the same census
[[theory/models_computation/L21_fixed_level_obstruction/_index|L21]]'s
evidence already computes — mapped through Myhill-Nerode equivalence of
class suffix languages.
