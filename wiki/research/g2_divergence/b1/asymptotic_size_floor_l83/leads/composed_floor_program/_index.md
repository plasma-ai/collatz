---
name: research/g2_divergence/b1/asymptotic_size_floor_l83/leads/composed_floor_program
desc: |-
  Open lead: the composition -- four links, each filed as a lead on
  the card it moves, together raise the certified bad-set floor
  past the 41/64 fence AND extend the effective leg's coverage from
  B_div to all of B; no single candidate moves both the exponent
  and the scope. Harness (K-L k = 3 certificate), format (A-L
  tree-search rung), coverage (Thm 1.2 plus off-cycle
  re-anchoring), ceiling (the majorant half); ccchallenge rides as
  tracking. Not probed.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-28T09:00:00Z
updated: 2026-10-07T22:29:16Z
---

# research/g2_divergence/b1/asymptotic_size_floor_l83/leads/composed_floor_program

[[research/g2_divergence/b1/asymptotic_size_floor_l83/leads/_index|..]]

***

**Status: open.** Author-recorded navigation composing four leads
that each stand on their own card; the load-bearing quotes are read
off the live corpus pages and the held sources, the literature
values are tier-0 context, and nothing here asserts standing.
Corrected 2026-10-07: link 1's bar (L191's 41/64, not L104's
27/64), link 2's rung depth and L104 locator, link 3's Theorem 1.2
caveats, and link 4's premise wording.

**Where it points.** Four links raise the certified bad-set floor
past the in-house fence AND extend the effective floor's coverage
from B_div to all of B -- the B_div-only restriction lives on this
claim's effective leg (c), while the certified in-corpus rungs
already include cycle roots -- and no single candidate moves both
the exponent and the scope:

- **Link 1, the harness.**
  [[research/g2_divergence/b1/asymptotic_size_floor_l83/leads/kl_certificate_nexus/_index|The
  certificate-nexus sibling]]: one exact-rational feasible point for
  the Krasikov-Lagarias LP at k = 3, run on the corpus's own
  certified-LP harness genre --
  [[theory/models_computation/L137_macro_step_cone/_index|L137's exact
  rational simplex whose committed Farkas duals are verified
  simplex-free]],
  [[theory/g0_cycles/L282_degree2_quadratic_alias_verdict/_index|L282's
  float-LP-proposes / exact-decides verdict pattern]] --
  simultaneously tests the harness that would discharge this claim's
  numeric-LP provenance flag -- at k = 3 its exponent (gamma_3 ~
  0.6113) stays below
  [[theory/g2_divergence/b1/L191_b_floor_theta4/_index|L191's certified
  41/64]], so the exact_lp_certification door needs k >= 4 for a
  certified variant that raises the floor -- hands
  [[research/wall/format/windowed_format_infeasibility_l175/doors/kl_separation/_index|L175's
  dormant kl_separation door]] the "certified lower bound on the
  untruncated level-3 Perron value" exceeding 0.6102 it reopens on
  -- modulo the open identity connecting that certified expression
  to the untruncated Perron value, owned by the door named next --
  and anchors the gamma_k identity target on
  [[research/g2_divergence/b1/kl_ladder_rung3_l148/doors/untruncated_advance/_index|L148's
  untruncated_advance door]].
- **Link 2, the format.**
  [[research/g2_divergence/b1/b_floor_theta4_l191/leads/tree_search_fence_bypass/_index|The
  fence-bypass lead on L191]]: the Applegate-Lagarias tree-search
  format carries no advanced-term truncation toll, so an in-tree
  exact re-derivation of a depth 28-30 minorant rung (Table 3.1 of
  the held part I, printed p. 423, prints gamma*_28 = 0.643504
  through gamma*_30 = 0.654717; gamma*_27 = 0.636608 falls short)
  beats the best certified counting rung --
  [[theory/g2_divergence/b1/L149_kl_ladder_rung4/_index|L149's 41/64 =
  0.640625]], whose k >= 5 tail is fenced at
  [[research/g2_divergence/b1/kl_ladder_rung4_l149/doors/rung_five_and_the_fence/_index|the
  rung_five_and_the_fence door]] in the truncated congruence-cover
  format only -- and joins through the same two-line Step 4' that
  [[theory/g2_divergence/b1/L104_sharpened_power_floor/_index|L104
  runs at 27/64, whose card holds every future rung to the same
  even-root interface check]], with
  [[theory/g2_divergence/b1/L191_b_floor_theta4/_index|L191's roadmap
  stating any rung above 41/64 lifts by the same pre-authorized
  Step 4']] and
  [[theory/g2_divergence/b1/L81_power_law_size_floor/_index|L81's
  floor-agnostic mod-3 bridge]] consumed verbatim as at every rung.
  The owed work is making the re-derivation rung-shaped --
  root-uniform, absolute constants, even roots included -- not the
  join.
- **Link 3, the coverage.**
  [[research/g2_divergence/b1/asymptotic_size_floor_l83/leads/tree_search_cycle_root/_index|The
  tree-search cycle-root sibling]]: Theorem 1.2 (pi_a(x) >= c_a
  x^{0.65} for all x >= |a| and every a != 0 mod 3, no cycle
  condition; pi_a counts signed integers n with |n| <= x, and c_a
  is asserted positive with no value or effectivity qualifier)
  plus the p. 417 off-cycle re-anchoring step in the proof of
  Theorem 2.1's lower bound (2.15) -- both in the held part I --
  would remove the B_div-only conditionality of this claim's
  effective leg at the 0.65 exponent grade, once the
  signed-to-positive counting bridge and an effective constant are
  supplied, which the library's Theorem 1.2 extraction records as
  owed: cycle roots pass the mod-3 hypothesis by
  [[theory/g0_cycles/L77_cycle_valuation_balance/_index|L77's p = 3
  corollary (no element of any T-cycle is divisible by 3)]], and
  the pinch then covers B = B_div ∪ B_cyc. This instantiates from
  held literature two routes of the
  [[research/g2_divergence/b1/asymptotic_size_floor_l83/doors/cycle_root_effective_branch/_index|cycle_root_effective_branch
  door]], which also argues the off-cycle re-anchoring directly at
  K-L grade (anchor 4^j m'', author-recorded and unfiled).
- **Link 4, the ceiling.**
  [[research/g2_divergence/b1/bad_set_structure_l9/leads/alien_tree_majorant/_index|The
  alien-tree majorant lead on L9]]: the majorant half of the same
  paper bounds alien trees from ABOVE at level-count grade (Theorem
  2.1's upper inequality; Table 2.2's g^+(30) = 1.358386, so, as
  Theorem 1.1 states, level counts are at most (1.358386)^k for
  all sufficiently large k and every root a != 0 mod 3), supplying
  a candidate for piece (1) of
  [[research/g2_divergence/b1/bad_set_structure_l9/doors/density_zero_via_tree_bounds/_index|L9's
  re-aimed density-zero door]] and contradicting its former premise
  sentence ("nothing bounds alien trees from ABOVE"), which the door
  has since narrowed to the summable counting-function bound it
  needs.

One rider, tracking only:
[[research/g2_divergence/b1/asymptotic_size_floor_l83/leads/ccchallenge_pipeline/_index|the
ccchallenge sibling]] -- the external mechanization effort lists
Krasikov-Lagarias 2003 as being formalized, which, once a landed
artifact is audited and re-run under the corpus evidence contract,
is the kernel-grade twin of link 1. Track, take nothing on faith.

**Composed.** The density-clash program of record --
[[research/g2_divergence/b1/power_law_size_floor_l81/doors/density_clash/_index|L81's
density_clash door, the terminal target the size-floor family
exists to serve]], feeding the G2' front through
[[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528, the
G2' kill shell whose body names density facts as what a killer
consumes as ammunition]] -- would get a certified floor family at
0.6547-grade exponent covering the whole bad set, with the harness,
the format, and the coverage each named in a different candidate.
Hardening rides with it: the same k = 3 certificate upgrades the
K-L separation consequence of
[[theory/wall/format/L175_windowed_format_infeasibility/_index|L175, the
tier-0 wall row whose separation consequence is arithmetic on
a quoted literature constant]] from arithmetic-on-a-quote toward
certificate-vs-certificate.

**What it rests on.** The four candidate leads as filed, each
carrying its own endpoint quotes and honesty notes, and the two
held sources, tier-0 context throughout: I. Krasikov and J. C.
Lagarias, "Bounds for the 3x+1 problem using difference
inequalities", Acta Arith. 109 (2003) 237-258, held as the
arXiv:math/0205002v1 preprint of 2002 --
[[../library/krasikov_lagarias_2003_bounds_difference_inequalities/krasikov_lagarias_2003_bounds_difference_inequalities.pdf|the
held source on the analytic shelf]] -- and David Applegate and
Jeffrey C. Lagarias, "Density bounds for the 3x+1 problem. I.
Tree-search method", Mathematics of Computation 64(209) (1995)
411-426 --
[[../library/applegate_lagarias_1995_density_bounds_1/applegate_lagarias_1995_density_bounds_1.pdf|the
held source on the analytic shelf]].

**Chains toward.** G2' via the b1 bad-set size-floor ladder feeding
the density-clash program under L528. Possibility, not standing: no
composition claim is filed, no new rung exists, and each candidate
keeps its own recorded obstructions -- the rung-five fence in its
own format, the S3 excursion wall, the B_cyc closure on the claim
of record -- exactly as its own page states them. This entry adds
the map, not the ground.

**What would upgrade it.** In cost order: run the
float-seed / rational-perturb / exact-Fraction-verify harness on
the reconstructed K-L k = 3 system first (cheapest, and three
consumers wait on it); then port A-L I's minorant vector and Lemma
3.1 optimization at one depth with certified exponent above 41/64
into exact rationals and fire L191's pre-authorized Step 4'; then
file the B_cyc extension and the L9 door's citation of the
majorant half, citing the held PDF. Any one executed link is that link's own promotion to
route; the composition sharpens as each lands.

**Fences.** Navigation and possibility only: nothing consumed, no
statement touched, no probe run; the composition asserts that the
four links share one program, never that any link's recorded
obstruction has moved.
