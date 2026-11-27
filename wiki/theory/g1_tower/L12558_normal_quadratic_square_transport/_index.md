---
name: theory/g1_tower/L12558_normal_quadratic_square_transport
title: Bare quadratic squares preserve normal contact and source cost
desc: |
  Squaring at n=2m-1 retains full normal contact, native degree caps, the square of the original source integer and both norm inequalities.
tags: []
sources: []
id: L12558
statement: |
  For m>=2, let F be an integer formal series and A=P0+P1 X+P2 X^2 in Z[z,X]
  have deg P0<=m-1, deg P1,P2<=m-2 and A(z,F)=O(z^(2m-2)).
  Then Q=A^2 at n=2m-1 has X-degree at most four, deg Q0<=n-1,
  deg Qj<=n-2 for j>0, and Q(z,F)=O(z^(2n-2)). For rho=2/3 and
  each fixed integer C, its complete cleared source integer obeys
  3^(n-1)Q(rho,-C)=(3^(m-1)A(rho,-C))^2. Both the full rho-weighted
  coefficient l1 norm and, separately, the full unweighted coefficient
  l1 norm of Q are at most the squares of the corresponding norms of A.
  No initial-gap condition, prescribed odd anchor or unweighted-price
  consequence of a weighted bound is assumed or asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T15:00:44Z
---

# Bare quadratic squares preserve normal contact and source cost

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12558_normal_quadratic_square_transport/_proof|_proof]]: Degree caps, contact, complete source evaluation and each coefficient norm are transported directly by squaring.

***

The [proof](_proof.md) states the complete conventions and limitations.
This result supplies the corresponding held link in
[[research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/_index|the selected-quadratic L527 sketch]].

**Standing.** Author-recorded proof, tier 0. No independent examination or
formal verification is claimed. L527 and its cofinal selected-price
supplier remain open.

**How to verify.** Read the exact statement and [proof](_proof.md).

## Roadmap

The exact transport is closed at author standing. Constructing a cofinally affordable escaping input A remains open.
