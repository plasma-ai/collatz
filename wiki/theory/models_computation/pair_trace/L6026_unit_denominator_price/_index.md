---
name: theory/models_computation/pair_trace/L6026_unit_denominator_price
desc: "Clearing to a positive unit source gives an exact extra odd-step price and the unit inverse-clock envelope."
tags: []
sources: []
id: L6026
statement: |
  For the shortcut 3x+1 map, fix a positive integer x not divisible
  by three and A>0. For a chronological binary word v, let gamma be
  its clock divided by A and let e be the reduced ternary denominator
  exponent of its formal source. At the first integral cut let delta=1
  if its state is divisible by three, and delta=0 otherwise. The first
  unit cut k has e+delta odd letters, and its actual suffix has relative
  clock E_U(v)*2^(k-e-delta)>=E_U(v), where
  E_U(v)=gamma*(2/3)^(e+delta). At every finite length cap and without
  a cap, the priced supremum is exactly the unit-source legal envelope.
  If e+delta>0, prepending any length-r, count-Q word a gives
  d_U(av)=e+delta+Q and E_U(av)=E_U(v)*2^(Q-r).
  The extra price 3/2 needed to clear an integral nonunit source is sharp.
status: proved
tier: 0
depends_on: [L6023]
created: 2026-10-27T02:50:00Z
updated: 2026-10-27T03:09:13Z
---

# theory/models_computation/pair_trace/L6026_unit_denominator_price

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L6026_unit_denominator_price/_proof|_proof]]: The first integral state needs one further odd step exactly when it is a nonunit; this yields the sharp unit price.

[[theory/models_computation/pair_trace/L6026_unit_denominator_price/evidence/_index|evidence/]]: Exact unit clearing, finite envelope equality, failed-unit prepends and both control maps.

***

The [proof](_proof.md) identifies every legal unit suffix and keeps
the entire remaining conductor. It permits a rational provisional
source of either sign; the cleared integer tail is positive.

**Dependency role.** [[theory/models_computation/pair_trace/L6023_denominator_price/_index|L6023 supplies the first integral cut and its denominator calculation]].
The additional cut removes an integral source divisible by three.

The [unit-code construction](../../../../research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/guarded_head_repair/unit_codes.md)
uses this envelope with a minimum-completion representative chosen
among unit sources. An unrestricted priced gain need not be a unit gain.

## Roadmap

The price identity is proved. It is an exact optimization interface,
not a lower bound forcing the first strict gain.

## Verification

Author-recorded, tier 0. No independent review or Lean proof is asserted.
The [executable evidence](evidence/_index.md) states its finite scope;
universal conclusions use the written argument.
