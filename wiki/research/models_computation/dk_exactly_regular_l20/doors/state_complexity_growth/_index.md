---
name: research/models_computation/dk_exactly_regular_l20/doors/state_complexity_growth
desc: |
  Dormant door: characterize the growth of the minimal D_k state
  counts. The nine even-k data points grow about x1.8 per two
  levels — exponential but far below the 2^k trie bound — and odd-k
  minimal sizes are not claimed (a reviewer harness computes them).
  Open program: minimal sizes at odd k, counts beyond k = 18, and a
  structural account (which classes share comparators, how the
  Beatty first-dip levels of L21 shape the state count) turning the
  observed rate into a theorem.
tags: []
sources: []
status: dormant
created: 2026-07-23T16:30:00Z
updated: 2026-10-07T21:09:51Z
---

# research/models_computation/dk_exactly_regular_l20/doors/state_complexity_growth

[[research/models_computation/dk_exactly_regular_l20/doors/_index|..]]

***

**Dormant** (nothing wrong; nobody has pushed).

**The program.** The claim asserts exact minimal counts at nine even levels and
every effective threshold M_c in {0, 1} at those levels; the growth of about
x1.8 per two levels is filed as data, not claimed. Three natural extensions.
(i) Odd k: the construction works verbatim at odd k, but no minimal count is
asserted; the claim's retained reviewer harness computes an odd-k table
k = 1..17 whose non-Beatty levels repeat the k-1 size, and
[[theory/models_computation/L129_dk_machine_rederivation/_index|L129]] records
odd-k sizes 4, 5, 10, 15, 25, 38, 118, 237, 352 at k = 1, 3, ..., 17 as data
— file the counts as a claim and explain the shape. (ii) Beyond k = 18: the
constructed automaton has about 2^k states before minimization (262,154 at
k = 18), so pushing past 18 wants either a smarter direct construction (build
the minimal machine without materializing the trie) or a streaming minimizer;
direct composition chains of the one-step transducer stop at a
documented 400,000-state budget wall at j = 7 for m = 3 and j = 6 for (5, +1)
([[theory/models_computation/L67_transducer_dk_rederivation/_index|L67]]), well
before this range, so the per-class threshold route is the viable one. (iii)
Structure: the minimal count is determined by the residual classes of the
threshold family {(c, M_c)}; since M_c only takes values 0 and 1 at even
k <= 18, the machine is essentially the characteristic automaton of the set of
classes with a dip level, refined by the M_c = 1 exceptions (the classes c = 0
and c = 1 at every even k <= 18, a review observation filed as data) — and the
first-dip levels sit at the Beatty positions of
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
