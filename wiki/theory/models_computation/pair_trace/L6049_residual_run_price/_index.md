---
name: theory/models_computation/pair_trace/L6049_residual_run_price
desc: "Positive integer source height bounds the price payable by a fixed number of odd runs; one endpoint requires at least fourteen."
tags: []
sources: []
id: L6049
statement: |
  Let an actual incoming cut have relative clock 0<gamma<=G, and let
  an actual residual head from a positive integer a have clock W and
  r maximal consecutive odd blocks. If gamma W>G and
  gamma W(a+1)<=R, then r>=1 and, with B=R/G and lambda=log_2(3),
  G/gamma<B^(lambda^r-1). Thus a same-count price D=1/gamma paid
  above threshold G=1 requires lambda^r>1+log(D)/log(R).
  At source 1567, time 11, every gaining incoming head has at least
  fourteen odd blocks before its canonical equal-count suffix.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T22:00:00Z
updated: 2026-10-27T22:09:29Z
---

# theory/models_computation/pair_trace/L6049_residual_run_price

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L6049_residual_run_price/_proof|_proof]]: Integer divisibility limits each odd run, while a complete source pool certifies the finite fourteen-run obstruction.

[[theory/models_computation/pair_trace/L6049_residual_run_price/evidence/_index|evidence/]]: integer run-height bounds and complete finite residual-head tests.

***

All maps here are the positive shortcut $3x+1$ map. The capacity
inequality is a hypothesis about the completed actual head, whose
source is $a$; it is not an archimedean estimate on a formal cofactor.
The [proof](_proof.md) gives a necessary price versus complexity bound
and an exact integer version with no floating logarithms.

This does not bound the price at which a gain must exist. The
[complete finite evidence](evidence/_index.md) resolves all possible
gaining sources at the stated endpoint, and separately tests the
one-run repair on 27 through time 58. Both lower-count gains and
adaptation to later endpoints remain available. The endpoint used by
[[theory/models_computation/pair_trace/L6041_terminal_digit_cutoff/_index|the excess-count obstruction]]
also illustrates this separate run-complexity obstruction.

## Roadmap

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/guarded_head_repair/center_bridge_supply/source_entry/dense_diagonal|The source-selection analysis]]
states the missing construction through unrestricted residual heads.
All standing is author-recorded, tier 0.
