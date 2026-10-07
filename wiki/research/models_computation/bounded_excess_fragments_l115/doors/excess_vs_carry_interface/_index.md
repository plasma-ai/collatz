---
name: research/models_computation/bounded_excess_fragments_l115/doors/excess_vs_carry_interface
desc: |
  Open door: the excess ceiling E (coefficient-layer, e_j = a_j -
  nu_m(j) on the survival cocycle) versus the carry bound C of the
  carry-bounded language W^(C) (normalized additive accumulator of
  the extension state). Distinct layers with parallel phenomena —
  bounded-window coverage failure on both sides — but no
  identification is proved or claimed; the correspondence is an
  open interface question.
tags: []
sources: []
status: open
created: 2026-07-23T19:40:00Z
updated: 2026-10-07T21:08:44Z
---

# research/models_computation/bounded_excess_fragments_l115/doors/excess_vs_carry_interface

[[research/models_computation/bounded_excess_fragments_l115/doors/_index|..]]

***

**Open.**

**The question.** Two bounded-window hierarchies live on this
frontier. The excess ceiling E of this claim bounds
e_j = a_j - nu_m(j), a purely combinatorial coordinate of the
survival cocycle (b-blind, coefficient layer). The carry bound C
of [[theory/models_computation/L114_carry_language_nonregular/_index|L114]]
and [[theory/models_computation/L128_carry_bounded_atoms/_index|L128]]
bounds the normalized additive accumulator max_i ceil(|rho_i|/2^i)
of the exact orbit extension state (sign-sensitive before its
sign-frame reduction). Is there a translation — an inequality
between E and C under which fragment membership and carry-bounded
membership imply one another, or an exact functional relation on
some subfamily?

**What is known.** The phenomena run parallel: both hierarchies
are nested and exhaustive in the limit, both fail to cover the
survivor spine at any fixed level (the all-ones word exits every
fragment here; its carries exit every fixed C there). Only the
fragment side has a proved coverage-collapse statement (share
collapse along the dyadic subsequence for the certified set
E in {2, 4, 5, 6}); the carry side has finite per-level coverage
data and no proved collapse. But the coordinates measure
different things: E ignores the additive constant entirely, while
C is defined through it; and
the fragment family is a counting/DP object while W^(C) is a
language whose non-regularity is a theorem. No inequality in
either direction is on record.

**Why it matters.** A proved translation would let the two walls
reinforce: non-regularity at every fixed C
([[theory/models_computation/L114_carry_language_nonregular/_index|L114]])
and rate separation for the certified set E in {2, 4, 5, 6}
(this claim; E in {7,...,11} is undecided) would become
two faces of one obstruction, and any exact-tools program (the
beyond-regular door on L114) would inherit the fragment family's
certified rate data as test material.
