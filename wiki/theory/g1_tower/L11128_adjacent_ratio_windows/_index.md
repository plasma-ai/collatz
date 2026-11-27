---
name: theory/g1_tower/L11128_adjacent_ratio_windows
title: Adjacent equal-ratio windows at one native source
desc: Positive tolls bound adjacent equal windows at every fixed head lag; the complete lag-two classification contains only bounded native sources.
tags: []
sources: []
id: L11128
statement: |
  For the positive shortcut 3x+1 map, let e_i be successive even-input times
  and z_i=x_(e_i)+1. For ell>=1 set r_i=product_(i<=k<i+ell)(1+1/z_k).
  If r_i=r_(i+ell), both windows have equal elapsed even-input time L,
  L<5ell, and z_i<2125764^ell. Thus on a divergent positive integer orbit,
  adjacent equal-ratio windows at each fixed lag occur only finitely often.
  At ell=2 the only possible first even marks are3 and147, with mark sequences
  (3,3,3,3,3) and (147,111,189,95,243) through the two windows.
  Every positive integer realizing either window pair has a bounded future.
  Consequently no divergent positive integer orbit contains an adjacent equal
  lag-two ratio pair. Disconnected windows and growing lag are not excluded.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T06:39:14Z
updated: 2026-10-29T06:39:14Z
---

# Adjacent equal-ratio windows at one native source

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L11128_adjacent_ratio_windows/_proof|_proof]]: Positive tolls bound adjacent equal windows at every fixed head lag; the complete lag-two classification contains only bounded native sources.

***

The [proof](_proof.md) is author-recorded, tier zero. No independent review or formal verification is claimed.

[[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/delayed_circuits/evidence/_index|Exact finite evidence]] replays the stated finite inputs. The infinite conclusions depend on the written reductions, not on a numerical census.

[[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/delayed_circuits/_index|The complete-source construction]] explains how the result restricts one proposed payment mechanism while leaving the cumulative H1 bound open.

## Roadmap

The stated result is complete. Joint payment by disconnected or growing circuits remains outside its scope.
