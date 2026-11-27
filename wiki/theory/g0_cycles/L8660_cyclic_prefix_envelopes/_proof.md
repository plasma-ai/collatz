---
name: theory/g0_cycles/L8660_cyclic_prefix_envelopes/_proof
desc: >-
  Cyclic substitution, coordinatewise maxima and overlapping congruence
  domains prove the greatest-envelope and loss-divisibility assertions.
tags: []
sources: []
created: 2026-10-28T00:02:33Z
updated: 2026-10-28T00:02:33Z
---

# theory/g0_cycles/L8660_cyclic_prefix_envelopes/_proof

The complete proof is in the sections "Max closure and the greatest
subsolution" and "Overlapping prefixes quantize every loss" of
[[research/g0_cycles/shared_integer_values/closed_subsolutions/_index|closed subsolutions]].
Cyclic substitution proves z<=y, so the allowed integer set above L
is finite. Coordinatewise maximum preserves both the inequalities and
each coordinate domain. Projected propagation preserves every feasible
lower bound and terminates at the greatest member or proves emptiness.
Overlapping exact prefixes give the divisibility by 2Q_(i,b).
Positivity and the displayed strict height bound then force every
loss to vanish, giving the unique solution y.

Those arguments prove all clauses of the
[[theory/g0_cycles/L8660_cyclic_prefix_envelopes/_index|claim card]].
They do not choose between emptiness and an integral source.
