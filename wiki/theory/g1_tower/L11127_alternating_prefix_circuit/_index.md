---
name: theory/g1_tower/L11127_alternating_prefix_circuit
desc: An actual alternating-prefix quadratic character circuit forces its full even return length and an exact ordinary-source equation.
tags: []
sources: []
id: L11127
statement: |
  Consider one positive shortcut 3x+1 source whose first word is
  (10)^k 1^d 0^e, for integers k,d,e>=1, with the final state odd.
  Let h=2k, h'=2k+d+e, y_t=x_t+1, w=s chi(3/2) and
  eta_t=s^t chi(y_t/y_0). If eta_(h')=w^(d+e-2k) eta_h^2,
  then either (k,d,e,n)=(1,1,1,1), or n=1+4^k r for an integer r>=1,
  e=k, and, with D=4^k-3^k,
  y_0=4D^2 3^d/[3^k(2^d 4^k(2^k-1)-2D3^d)] and
  d=k+v3(y_0)+v3(2^k-1). The denominator is positive. In particular
  at a fixed original n>1 this family has k<=floor(v2(n-1)/2).
  No classification for all remaining k, or claim about arbitrary old
  prefix words or higher-degree circuits, is made.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T05:00:00Z
updated: 2026-10-29T06:39:14Z
---

# theory/g1_tower/L11127_alternating_prefix_circuit

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L11127_alternating_prefix_circuit/_proof|_proof]]: An actual alternating-prefix quadratic character circuit forces its full even return length and an exact ordinary-source equation.

***

The [proof](_proof.md) is author-recorded, tier zero. No independent review,
formal verification, or solution of L527 is claimed.

[[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/residual_corrections/_index|The complete residual construction]] explains the use and
limits of this result. [[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/residual_corrections/evidence/_index|Its executable evidence]]
rebuilds the relevant finite witnesses and retains every endpoint. The infinite
statements rest on the written proof, not on a finite search.

## Roadmap

The stated result is proved. [[theory/g1_tower/L11128_adjacent_ratio_windows/_index|The adjacent-window classification]]
also excludes arbitrary later-head replay at head lag two on a divergent
native orbit. Disconnected windows and growing lag remain outside that
classification. The cofinal upper estimate for the cumulative signed price
under all-level H1 at one original integer remains open.
