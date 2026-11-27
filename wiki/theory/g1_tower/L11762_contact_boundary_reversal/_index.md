---
name: theory/g1_tower/L11762_contact_boundary_reversal
desc: "Boundary divisibility certifies separation, while integral source reversal transports the rational root."
tags: []
sources: []
id: L11762
statement: |
  For integer contact pairs QG-R divisible by X^T and nonzero reduced w=A/B,
  a nonzero cross residual with root w has leading coefficient divisible by B
  and lowest nonzero coefficient divisible by A. The own-grade top and bottom
  minor tests in the proof are sufficient, not necessary, for separation.
  For (T+1)/2<=h<T and |G_i|<=1, reversal sends K_h(G) integrally and
  involutively to K_h(X^(T-1)G(1/X)), with complete coefficient norm distortion
  at most h+2, and sends Delta to -X^(2h-1-T)Delta(1/X). Thus it exchanges
  padded boundaries and transports w to 1/w without excluding an actual root.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T15:45:00Z
updated: 2026-10-29T16:01:14Z
---

# theory/g1_tower/L11762_contact_boundary_reversal

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L11762_contact_boundary_reversal/_proof|_proof]]: Boundary divisibility certifies separation, while integral source reversal transports the rational root.

***

**Standing.** Author-recorded, tier 0. No independent examination is claimed.

**Dependency roles.** The elementary integer-polynomial and reversal arguments are proved directly. The finite trace specialization is an application, not an additional premise.

**How to verify.** Read the [complete argument](_proof.md) and the [[research/spine_potential/g1_tower_kill_l527/trace_contact_balance/boundary_fibers/evidence/_index|exact finite evidence and its limitations]].
The evidence command is `uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/trace_contact_balance/boundary_fibers/evidence/main.py`,
run from the repository root. A finite check establishes no cofinal estimate.

## Roadmap

The [[research/spine_potential/g1_tower_kill_l527/trace_contact_balance/boundary_fibers/argument|boundary-fiber argument]] states the consequence for
[[theory/g1_tower/L11749_cofinal_trace_root_separation/_index|the calibrated separation target]] and keeps ordinary-positive-integer
H1 acquisition separate. The proposition itself has no remaining proof obligation at its recorded scope.
