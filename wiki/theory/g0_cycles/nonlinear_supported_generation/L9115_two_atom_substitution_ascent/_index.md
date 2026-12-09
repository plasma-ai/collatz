---
name: theory/g0_cycles/nonlinear_supported_generation/L9115_two_atom_substitution_ascent
desc: "Three exact substitutions on words in12 and122 always increase the maximum, and their mixed image languages cannot be reparsed into one another."
tags: []
sources: []
id: L9115
statement: |
  Let alpha=(1,2), beta=(1,2,2), and let a positive rational ordinary
  cyclic word in these atoms have all states>=5. The substitutions
  (alpha,beta)->(21,113),(21,131),(21,311), with boundary maps respectively
  (9x-11)/8,(11x-1)/8,7(x+1)/4, are exact functional identities and each
  target maximum strictly exceeds the source maximum. For cyclic words
  containing both atoms, the three image languages are pairwise disjoint,
  even up to rotation and repetition. The words
  (alpha beta)^n alpha beta beta, n>=1, are primitive rational ordinary
  cycles with2n+3 local minima and every state>=14501/1631>5.
  No ordinary integer cycle in this family is asserted.
status: proved
tier: 0
depends_on: [L9113]
created: 2026-10-28T19:10:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9115_two_atom_substitution_ascent

[[theory/g0_cycles/nonlinear_supported_generation/_index|..]]

[[theory/g0_cycles/nonlinear_supported_generation/L9115_two_atom_substitution_ascent/_proof|_proof]]: Three exact substitutions on words in12 and122 always increase the maximum, and their mixed image languages cannot be reparsed into one another.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) gives the
stated argument and its exact scope. No independent or Lean review is claimed.

The [[research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/_index|source-conditioned carry sketch]] explains which
construction this result constrains and keeps ordinary source selection
and frozen-support payment open.

## Evidence

Run the [[research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/evidence/_index|exact witnesses and complete finite graph checks]]:

    uv run --no-sync python -O wiki/research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/evidence/main.py

## Roadmap

The stated two-atom substitution ascent and reparsing obstruction are closed at author standing (tier 0; no independent review or Lean formalization). Ordinary source selection and frozen-support payment remain open in [[research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/_index|the source-conditioned carry sketch]]. This result does not prove L526 or supply a smaller ordinary cycle.
