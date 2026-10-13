---
name: research/wall/wallb/d2_d3/coupled_perk_sweep_l198/leads/refuted_premise_in_survival_clause
desc: |
  L198's c = 1 survival clause located its satisfiability inside "the
  forced alpha = 0 cone (L301)", and L301 is refuted. The cone itself
  survives — L558 re-derives alpha = 0 from JUMP_X1 on a fixed
  constancy class together with JUMP_X — so the observation is about
  which row the clause points at, not about whether the cone exists;
  the amended gloss names L558's part (ii).
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-27T13:30:00Z
updated: 2026-10-07T22:37:34Z
---

# research/wall/wallb/d2_d3/coupled_perk_sweep_l198/leads/refuted_premise_in_survival_clause

[[research/wall/wallb/d2_d3/coupled_perk_sweep_l198/leads/_index|..]]

***

**Observation (tier 0; awaiting a filing and standing decision).** L198's
statement, in its `c = 1` clause, read: "SURVIVAL holds along the coupled
sequence inside the forced alpha = 0 cone (L301): the survival side is an
EXISTENCE (satisfiability) claim, not a validity theorem". The pointed-at row
L301 is `refuted`. On 2026-10-07 that gloss was amended on
[[theory/wall/wallb/d2_d3/L198_coupled_perk_sweep/_index|L198]] to "(L301,
refuted as stated; the forcing is part (ii) of its successor L558)", and its
Scope paragraph says the same. The sibling kill row
[[theory/wall/wallb/d2_d3/L247_shallow_chain_kill/_index|L247]], whose
consumption rides `depends_on` edges to the live L558/L559
re-derivations rather than to L301, carries no `standing:` mark;
L198, whose only tie to L301 is statement prose, carries none
either.

**Why this is narrow, and what it is not.** The `alpha = 0` cone is not lost
with L301. Its two forcing rows are re-derived from scratch in
[[theory/wall/wallb/d2_d3/L558_horizon_non_closure_repair/_proof|L558's proof]]:
JUMP_X1 restricted to one fixed constancy class `C(eps,v)` has every read
frozen, giving the pure-alpha row `alpha(L3-1) <= 0`, and JUMP_X gives
`-alpha <= 0`; with `L3 > 1` these force `alpha = 0`, and the resulting cone
carries row-for-row the same inequalities L301 listed
(`alpha = 0`, `B1 >= 0`, `B0 >= 0`, and the beta pair conditional on
`B1 = 0`). So the object L198's clause quantifies over still exists and is
unchanged; what was stale was the citation, not the mathematics.

**What would settle it.** Two questions, both for standing custody rather than
for a prover:

1. Does a statement-level *pointer* to a refuted row — as against a
   `depends_on` edge consuming it — trigger the `stale` mark? L247's
   consumption is a `depends_on` edge; L198's reference is inside its
   statement prose only.
   Standing custody's current reading is graph-edge: the mark propagates
   along `depends_on` edges, not statement-prose pointers, so L198 carries
   no mark; a fragment-level refinement of that reading is a standing-custody
   question for the maintainers, not this lead's.
2. If the answer is no, is the citation still worth redirecting to a live row
   that carries the same cone, so that a reader of L198 alone is not sent to a
   refuted card? The 2026-10-07 amendment answers this: the gloss now marks
   L301 refuted as stated and names L558's part (ii) as the forcing.

**Scope.** This lead asserts nothing about L198's mathematical content, which
this observation does not touch, and it proposes no `standing:` change: the
mark is standing custody's to set or withhold.
