---
name: theory/models_computation/L9578_native_2187_2048_exclusion
desc: "Open exclusion of an infinite positive integer path in the native 11110111000/11110110100 grammar."
tags: []
sources: []
id: L9578
statement: |
  No positive integer has a shortcut Collatz orbit whose entire parity
  sequence is an infinite concatenation of the two words 11110111000 and 11110110100.
status: open
depends_on: []
created: 2026-10-28T20:25:56Z
updated: 2026-10-28T20:30:15Z
---

# theory/models_computation/L9578_native_2187_2048_exclusion

[[theory/models_computation/_index|..]]

***

**Standing.** Open; no proof, independent verification or strict-weakness
claim is supplied.

[[theory/models_computation/L9570_negative_cycle_z_transfer/_index|The
negative-cycle dictionary]] gives the guarded continuing-source
normalization and the one-way implication from a Z-number at base
2187/2048 to a positive orbit in this grammar. Thus this exclusion
would imply nonexistence of that Z-number. No converse for the whole
grammar is known here; the weighted native sublanguage has the narrower
equivalence in that proof.

Every hypothetical infinite path diverges at shortcut rate
(7 log2(3)-11)/11. Its reciprocal is approximately 116.110298603.
The [[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/further_grammars|native compiler and clock analysis]]
gives the exact SLOW/FAST price and finite affine comparison tests.
[[theory/spine_potential/L529_no_divergent_orbit/_index|Boundedness of every
positive orbit]] implies this exclusion, but no reverse implication
is established.

## Roadmap

The periodic numerator argument excludes eventually periodic codes.
Nonperiodic ordinary-integer exclusion remains open. The
[[theory/models_computation/L9574_vanishing_compiler_source_floor/_index|conditional
compiler source floor]] applies at this base, but its required family
with maximal slope tending to zero has not been constructed.
