---
name: research/spine_potential/no_divergent_orbit_l529/leads/strengthened_gt_ceiling
desc: |
  Lead (reformulation): "every divergent trajectory of T has O(log X)
  odd points below X" -- the full occupancy ceiling stated as a
  foreign-readable strengthening of Garcia-Tal's power-saving
  count (their window bound (6), behind L683's reciprocal sum, tier
  0), from O(X^(1-c) log X) points to O(log X). Equivalent to "the
  sub-linear band is seedless" modulo the score dichotomy; no
  o(X^epsilon) count is known in print. Bridge obligation: exactly
  the dichotomy's mint. Tier 0.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-08-01T01:00:00Z
updated: 2026-10-07T21:02:01Z
---

# research/spine_potential/no_divergent_orbit_l529/leads/strengthened_gt_ceiling

[[research/spine_potential/no_divergent_orbit_l529/leads/_index|..]]

***

**Status: open.** Tier-0 reformulation note; the terminal statement of
the
[[research/spine_potential/no_divergent_orbit_l529/routes/entry_ceiling_ladder/_index|entry_ceiling_ladder]]
route, filed separately because its value is independent of that
route's mechanism: it is the one form of the band kill stated in the
language every analytic-number-theory reader of the problem already
speaks.
On 2026-10-07 the print-status sentences were corrected against the
held Garcia-Tal PDF: the page had said no o(X) count of a divergent
orbit's odd points is in print, but the paper's window bound (6) and
its Corollary 1 give one.

## The statement

> Every divergent trajectory of T has O(log X) odd points below X.

**Implication direction.** EQUIVALENT to the sub-linear band kill
(X-SUB-full <=> "no E-word of sub-linear profile is seeded") modulo
the score dichotomy (tier 0; its held inputs at their ledger tiers, read live on
[[research/spine_potential/no_divergent_orbit_l529/leads/realized_score_dichotomy/_index|realized_score_dichotomy]]).
As a foreign statement it strengthens Garcia-Tal (1999) -- the source of
the corpus's FLOOR, L683 (tier 0, read live): Sigma_p 1/x_p < infinity
over a divergent orbit's odd points. The paper itself already counts
points: an infinite orbit embeds in a complete transversal, so its
window bound (display (6), p. 249 of
[[../library/garcia_tal_1999_dossier/_index|the Garcia-Tal card]]) gives
at most O(X^(1-c) log X) orbit points below X for some c > 0, and its
Corollary 1 (p. 249) states that the orbit has Banach density zero;
FLOOR is the corpus's dyadic summation of that bound. The ceiling
strengthens this power-saving count to the ghost's own profile (L34,
tier 1: the ghost ray has O(log N) points below N, so the ceiling is
exactly the statement that genuine divergent orbits cannot beat the
ghost's sparseness).

**Bridge obligation.** The dichotomy's mint (B-b: every divergent
orbit's word lies in E, every realized E-word's realizer diverges) and
nothing else -- one mintable row of held-input assembly.

**Print status.** The statement mentions no words, no tape, no
2-adics. The counting bound in print is Garcia-Tal's power saving
above (o(X), indeed O(X^(1-c) log X), odd points below X); no
published bound of the form o(X^epsilon) odd points below X for
divergent trajectories was found on a directed search of the
Garcia-Tal lineage and its citing literature. The gap between that
power saving and the logarithmic ceiling is untouched ground in print.

**What it opens.** Foreign tools built for counting functions --
sieve-free density arguments, second-moment methods on return counts,
the induced-map bootstrap -- can be aimed at a one-sentence statement
with no corpus vocabulary; any partial rung (O(X^epsilon), or O(log^K
X)) transports back through the occupancy dictionary (L327, L343 and
L547, tier 0) as a named stratum kill in the band.

## Lens

Sign-site: inherited from the ceiling route -- rho-positivity orients
the returns and the dichotomy's helds spend L683 (tier 0) and L147(c)
(tier 0); the counting statement itself is sign-blind, and its
consumption lives entirely in the bridge (which is why the bridge is
the obligation). Ghost: the ceiling equals the ghost's profile, so the
statement is exactly ghost-critical -- any proof must consume block
capacity over distinct integers (the input the ray lacks); a proof by
axioms the ghost satisfies is impossible (L34, tier 1, read live).
Twin: L683 has no twin counterpart (its scope note), and the
conclusion is divergence-side; no cycle content.
