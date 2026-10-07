---
name: research/g2_divergence/b1/bad_set_structure_l9/leads/compact_never_dip_skeleton
desc: |
  Closed (refuted): compactness of the coefficient-survival cylinders
  produces a 2-adic itinerary whose periodic cores are the
  negative-rational twin skeleton, but that b-blind class is not
  L9's integer threshold set S_V. The missing threshold/integrality
  bridge is exactly where +1 enters.
tags: []
sources: []
research_state: closed
review_status: unreviewed
created: 2026-07-26T09:23:52Z
updated: 2026-10-07T20:50:55Z
---

# research/g2_divergence/b1/bad_set_structure_l9/leads/compact_never_dip_skeleton

[[research/g2_divergence/b1/bad_set_structure_l9/leads/_index|..]]

***

**Status: dead** (obstruction and reopening condition below).

The proposal transmutes a choice-flavored diagonalization ("build a
divergent number") into a compactness statement: never-dipping is a
Pi^0_1 condition, so the nested survival cylinders have a compact
symbolic limit, and the periodic words of the coefficient-survival
class are supercritical -- by
[[theory/wall/wallb/d1/L261_cf_ladder/_index|L261]] Theorem B(i) their
3n + 1 rational cores are negative and their 3n - 1 transports are
positive rational twin cores. That is a genuine skeleton -- of the
wrong class.

[[theory/g2_divergence/b1/L9_bad_set_structure/_index|L9]](d) defines
S_V = {m > V : sigma_T(m) = infinity}, the actual integer threshold
set, and that identification is exact. What the compactness argument
runs on is instead
[[theory/models_computation/L47_survival_sturmian_cocycle/_index|L47]]'s
coefficient layer m^{a_i} > 2^i, which
[[theory/models_computation/L48_b_blindness_theorem/_index|L48]](i) proves
independent of the additive constant. The two are not the same
condition, and the reason is sharp: a nontrivial positive T-cycle
has core c/(2^p - 3^k) > 0 with c >= 0, hence 2^p > 3^k --
subcritical -- so its word FAILS coefficient survival at the full
period while its orbit never dips, the accumulated rho carrying it.
L48(iii)'s 5 -> 7 -> 10 witness on 3n - 1 is the mirror case: its
word 110 is supercritical (9 > 8) and survives, a positive cycle
sharing every survival quantity with 3n + 1. Sign
therefore enters through the prefix remainder and its descent
threshold, the layer the compact skeleton omits -- the same split
[[theory/models_computation/L496_first_dip_automata/_index|L496]] records
between the b-blind staircase and the finite threshold pieces.
Declaring the periodic skeleton of the ACTUAL never-dip set negative
already assumes the cycle kill.

**Obstruction.** Compactness returns a 2-adic itinerary, not a
positive integer, and choice adds no bound that compactness does
not. The lead reopens only with +1-dependent threshold cylinders and
a uniform height/integrality theorem returning a bounded positive
representative; any construction using the L47 survival cocycle
alone stays closed by L48.

The choice-flavored literal form of the same instinct is separately
dead -- conservativity, absoluteness, limit-computability, with no
reopening condition -- at the sibling grave
[[research/g2_divergence/b1/bad_set_structure_l9/leads/choice_conservativity_grave/_index|choice_conservativity_grave]].

On 2026-10-07 this page's reading of L48(iii)'s 5 -> 7 -> 10 witness
was corrected: that cycle's word survives (supercritical), so it is
the mirror of a subcritical positive T-cycle, not an instance of one.

The live ledger dependencies remain exactly the stated obstruction:
L261 Theorem B(i), L47's coefficient layer, L48's b-blindness and
its cited 5 -> 7 -> 10 -> 5 witness in clause (iii), and L496's
staircase/threshold split all stand with the content used above.
