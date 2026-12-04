---
name: theory/g0_cycles/L7918_one_factor_source_controls
desc: "Eight complete cells separate each conductor condition from ordinary unit target existence."
tags: []
sources: []
id: L7918
statement: |
  In cells (t,a)=(3,5),(5,8),(5,9),(7,12),(7,13),(9,15),(9,16),(9,17),
  put D=2^a-3^t and M=2^a+3^t. Among positive integer words w of length
  2t and total 2a, modulo rotation, with primitive period 2t and
  nonconstant absolute cyclic half-height, the counts with D|rho(w) are
  respectively 5,41,7,50,55,217,274,519, and those with M|rho(w) are
  0,0,2,8,22,46,122,290. Here rho(w)=sum_i 3^(len(w)-1-i)2^(sum_(j<i)w_j).
  No positive t-word of total a has D|rho(v), and no positive 2t-word of
  total 2a has DM|rho(w), in any of these eight cells.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T20:00:00Z
updated: 2026-10-27T20:17:14Z
---

# theory/g0_cycles/L7918_one_factor_source_controls

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L7918_one_factor_source_controls/_proof|_proof]]: Complete half-numerator matching and rotation reduction prove the declared finite table.

[[theory/g0_cycles/L7918_one_factor_source_controls/evidence/_index|evidence/]]: Complete half-numerator matching in the eight explicitly stated cells.

***

The [enumeration proof](_proof.md) fixes the exact finite domain and
counts rotation classes. Neither separate conductor premise suffices
to imply half-target nonemptiness. The conjunction for one ordinary
literal unit source remains a different premise.

**Standing.** Author-recorded finite theorem, tier 0; no independent
verification or infinite-domain assertion is claimed.

**How to verify.** Run the [[theory/g0_cycles/L7918_one_factor_source_controls/evidence/_index|complete exact matcher]].

## Roadmap

The finite statement is closed. It tests proposed sufficient hypotheses
in the [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/cyclic_compatibility|joint-source argument]]; it does not
require every intermediate lemma to fail on every control.
