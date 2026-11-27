---
name: theory/g1_tower/L11129_independent_prefix_dilution
title: Dilution of a fixed circuit by independent prefix phases
desc: In the complete independent-prefix model, the free insertion costs5/K while the source97 circuit credit is asymptotic to minus27/K squared.
tags: []
sources: []
id: L11129
statement: |
  For each integer K>=0, let w,a,z,e,U_1,...,U_(K+1) be independent Haar circle variables.
  Put gamma=1-w, A=1-w^2, B=1-w^4, D=w(1-w^5),
  R_K=gamma sum_(i=1)^(K+1) U_i+A(1+a)+Bz,
  B_K=E log(1+|R_K+De|^2)-E log(1+|R_K|^2), and
  S_K=E log(1+|R_K+Dz^2|^2)-E log(1+|R_K+De|^2).
  Then K B_K tends to5 and K^2 S_K tends to-27.
  Thus the complete insertion has increment5/K+o(1/K).
  This is an independent-phase model theorem. For a native source97*2^K
  it applies only when the explicitly stated relative-character rank condition
  holds; no infinitely recurring integer family or H1 upper estimate is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T06:39:14Z
updated: 2026-10-29T06:39:14Z
---

# Dilution of a fixed circuit by independent prefix phases

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L11129_independent_prefix_dilution/_proof|_proof]]: In the complete independent-prefix model, the free insertion costs5/K while the source97 circuit credit is asymptotic to minus27/K squared.

***

The [proof](_proof.md) is author-recorded, tier zero. No independent review or formal verification is claimed.

[[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/delayed_circuits/evidence/_index|Exact finite evidence]] replays the stated finite inputs. The infinite conclusions depend on the written reductions, not on a numerical census.

[[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/delayed_circuits/_index|The complete-source construction]] explains how the result restricts one proposed payment mechanism while leaving the cumulative H1 bound open.

## Roadmap

The stated result is complete. Joint payment by disconnected or growing circuits remains outside its scope.
