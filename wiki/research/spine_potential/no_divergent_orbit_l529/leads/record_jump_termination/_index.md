---
name: research/spine_potential/no_divergent_orbit_l529/leads/record_jump_termination
desc: |
  Open reformulation lead, equivalent direction: no divergent orbit
  iff the record-jump map terminates from every start (cycles
  invisible) iff finitely many well-founded relations cover all
  composed record pairs -- the disjunctive transition-invariant
  form, one piece held free (depth descent), plus the tag-system
  sharpening: the divergence fragment is space-boundedness where
  the full conjecture is termination.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-29T18:20:00Z
updated: 2026-12-03T09:25:53Z
---

# research/spine_potential/no_divergent_orbit_l529/leads/record_jump_termination

[[research/spine_potential/no_divergent_orbit_l529/leads/_index|..]]

***

**Status: open.** Tier 0 throughout. **Implication direction: equivalent.**
**Bridge obligation:**
[[theory/wall/foundations/L29_divergence_dichotomy/_index|L29]](i) (tier 1, read
live) plus infinite Ramsey for pairs (the Podelski–Rybalchenko
transition-invariant gluing, classical) — one short lemma if promoted.

**The statement.** Let `NR(n)` be the first iterate exceeding `n`
(undefined if none). NR-chains from `n` are exactly the record sequence of
`n`'s orbit, and records are infinite iff the orbit diverges (L29(i));
eventually periodic orbits have finitely many records, so CYCLES ARE
INVISIBLE: termination of NR from every start is exactly the no-divergence
statement, not the full conjecture. Disjunctive form: no divergence iff
there exist finitely many well-founded relations `W_1..W_m` such that every
composed record pair of every orbit lies in some `W_k` — no single `W_k`
need be invariant or total; Ramsey does the gluing.

**One piece held free.** `W_depth := {(x,y) : v2(y+1) < v2(x+1)}` is
well-founded outright, and it is the depth-descent identity
`v2(T(x)+1) = v2(x+1) − 1` in relation form. The uncovered record pairs are
exactly those where checkpoint depth rises or stalls between records — the
two horns' territory as a COVERAGE question about one finite family, with
the fronts' quantities (clearance, record margin, coset minimum) as
candidate pieces at their live tiers.

**The tag-system sharpening.** The
[[theory/models_computation/L17_tag_system_equivalence/_index|tag bridge]] can state only
the full conjecture (an infinite run conflates a cycle with divergence); by
its segment inventories (clauses (i)–(ii), which its clause (iii) assembles
for halting runs) the pure-`a` words visited are exactly `a^{n_j}`, so
"the run from `a^n` has bounded configuration length" iff `n` is
non-divergent: the divergence fragment is the tag system's
SPACE-boundedness, the full conjecture its termination, the delta exactly
the cycle question.

**Separations that make this non-rename.** The recorded termination walls
(L41/L51/L90, tier 0) quantify over single strictly-decreasing measures for
the tag step and kill syntactic certificate classes; here both the relation
(record pairs — free increase inside excursions) and the certificate class
(finite disjunctions, Ramsey-glued) differ. Warning carried with the lead:
a `W_k` presented as a size-only or residue-affine functional of record
values likely dies to an L51-style forcing transported to record
granularity — that transported forcing is the PRE-REGISTERED KILL TEST to
run before any interpretation search is attempted; size-only covering
families die on the constant-stride ghost outright (its record pairs are
all consecutive sizes). The tropical limitedness toolbox does not import:
value-function recognizability over a regular language fails at the
non-regularity of the carry-bounded parity languages (L114, tier 0) and of
the Terras coding relation (L69, tier 0).
[[theory/g2_divergence/L13556_three_state_usage_record_pair/_index|L13556 (tier 0) gives one record pair on which the depth does not fall and every function of the edge counts of automata with at most three states, read from the highest digit, takes one value]]:
the pieces of a cover beside `W_depth` cannot all be falls of such
functions.
[[theory/g2_divergence/L13559_pumping_record_pairs/_index|L13559 (tier 0) gives record pairs whose numerals differ in the length of one run, as long as wanted and by a multiple of any period]]:
nor can they all be falls of max-plus readers of the digits that
have no cycle of negative weight on one of the two digits, whatever
their size. A signed reader with three states does fall on one of
its two families.

**Sign-site.** Records exist only through the odd step's +1 carry;
`W_depth` is the depth-descent identity verbatim (erase the +1 and the
family collapses to size pieces, which the ghost kills); on tower-horn
pairs the candidate covering observable is the coupling
`g = v2(3^d m − 1)`.

**First increment.** A coverage audit — the fraction of composed record
pairs `W_depth` already covers, stratified by pd/non-pd and depth movement
— makes the uncovered stratum's shape visible; then the pre-registered
kill test above decides whether an interpretation search is worth
attempting at all.
