---
name: theory/g1_tower/L12556_transcendental_captured_source_control
title: A transcendental source with all cheap normal forms captured
desc: |
  A bounded nonliteral digit series refutes the general implication from capture of all cheap normal forms to algebraicity.
tags: []
sources: []
id: L12556
statement: |
  Set y_0=-3, c_k=1 when y_k is odd and c_k=2 when y_k is even,
  and y_(k+1)=3(y_k-c_k)/2. The integer series F(z)=sum c_k z^k is
  transcendental over Q(z), has F(2/3)=-3 in Q_2 and a positive real
  value at 2/3. Put beta=log2(3)-1 and gamma=2-log2(3).
  For every eta with beta/2<eta<gamma and every sufficiently large m,
  there is a nonzero integral normal quadratic A of weighted coefficient
  norm at most 2^(eta m), while every integral normal quadratic of that
  price satisfies A(2/3,-3)=0. Normal means deg P0<=m-1,
  deg P1,P2<=m-2 and A(z,F)=O(z^(2m-2)); the weight is (2/3)^a.
  This F is not a complete literal source of a positive shortcut orbit,
  and no literal H1 counterexample is asserted.
status: proved
tier: 0
depends_on: ["L12555"]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T15:00:44Z
---

# A transcendental source with all cheap normal forms captured

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12556_transcendental_captured_source_control/_proof|_proof]]: A bounded digit construction has fixed dyadic value minus three and a positive real value; an integral algebraic-series argument proves transcendence and exact cheap capture.

***

The [proof](_proof.md) states the complete conventions and limitations.
This result supplies the corresponding held link in
[[research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/_index|the selected-quadratic L527 sketch]].

**Standing.** Author-recorded proof, tier 0. No independent examination or
formal verification is claimed. L527 and its cofinal selected-price
supplier remain open.

**How to verify.** Read the exact statement and [proof](_proof.md).

## Roadmap

The counterexample at the nonliteral scope is closed at author standing. It leaves rigidity statements using complete literal H1 structure open.
