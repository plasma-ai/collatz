---
name: theory/g0_cycles/L2509_two_state_unit_supplier
desc: >-
  L2509: the strict two-state anchored bound for normalized primitive unit sources remains open.
tags: []
sources: []
id: L2509
statement: >-
  For every primitive positive cyclic label word e of length K>=2 with
  D=2^(sum e_i)-3^K>0 and closed literal unit source of minimum at least
  three, root at a minimum of KS_i-Ei and form the normalized balanced
  forcing f_i=2^(S_i-ceil(Ei/K)). Let h_0=sigma(f), h_1=sigma(2h_0).
  Then the certificate C_2 of L2507 satisfies C_2<D.
status: open
depends_on: [L2507]
created: 2026-10-27T17:23:50Z
updated: 2026-10-27T17:23:23Z
---

# theory/g0_cycles/L2509_two_state_unit_supplier

[[theory/g0_cycles/_index|..]]

***

The [[theory/g0_cycles/L2507_opposite_anchor_consumer/_index|full-divisor consumer]]
shows that this would imply the positive integer-cycle target. The
converse is unknown. Keeping both changed-state upper anchors repairs
three consecutive neutral zeros in the retained primitive source.

The [[research/g0_cycles/shared_integer_values/paired_anchors/coupled_states|coupled odometer identity]]
is exact but does not yet bound the common resultant divisor. Replacing
the literal power entry by an arbitrary nonintegral stable source gives
the refuted relaxation
[[theory/g0_cycles/L2510_stable_two_state_bound/_index|L2510]].
Its counterexample does not refute the present statement.


**Standing.** Open; no proof tier or independent verification is claimed.

## How to verify

The [[research/g0_cycles/shared_integer_values/paired_anchors/evidence/_index|exact evidence contract]] supplies the retained witnesses, full command and finite scope. Computation does not prove an unstated uniform bound.

## Roadmap

The [[research/g0_cycles/shared_integer_values/paired_anchors/_index|whole-target sketch]] identifies the missing complete-divisor estimate. Prove this statement or find a counterexample inside all its literal, normalization, primitivity and height hypotheses.
