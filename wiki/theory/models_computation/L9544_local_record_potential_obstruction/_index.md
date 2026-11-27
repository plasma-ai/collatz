---
name: theory/models_computation/L9544_local_record_potential_obstruction
desc: "No logarithmic first-record potential with one binary valuation term and a bounded correction pays every native record excursion."
tags: []
sources: []
id: L9544
statement: |
  For any C>=0, any real a and any bounded H on the positive integers,
  F(n)=C*log2(n+1)-a*v2(n)+H(n) fails the inequality
  ell(r)<=F(R(r))-F(r) on some primitive first-record excursion of the
  positive shortcut 3x+1 map. Here R(r)>r is the first later value above
  r and ell(r) is its actual shortcut time.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T05:32:03Z
updated: 2026-10-28T05:32:03Z
---

# theory/models_computation/L9544_local_record_potential_obstruction

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9544_local_record_potential_obstruction/_proof|_proof]]: Binary valuation resets and long down-then-up excursions refute local logarithmic payment for either valuation sign.

***

Author-recorded obstruction, tier 0. The [proof](_proof.md) supplies
unbounded native counterfamilies for both signs of $a$.
Their finite instances are checked by the
[[theory/models_computation/L9542_record_power_cut/evidence/_index|record evidence]].

## Roadmap

The stated obstruction is complete at author standing.
This refutes the stated edgewise potential, not a global logarithmic
depth bound. The exact depth recursion in
[[theory/models_computation/L9542_record_power_cut/_index|L9542]]
allows unused slack at earlier records. Bounding that inherited slack
remains an open route to the arbitrary-path charge in the
[[research/record_depth_duality/characteristic_hard_factors/_index|complete sketch]].
