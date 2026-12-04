---
name: theory/models_computation/L9616_whole_arc_joint_divisibility
title: "L9616: whole-arc transmission and coupled cofactor payment"
desc: "whole-arc transmission and coupled cofactor payment."
tags: []
sources: []
id: L9616
statement: "Write F_w(x)=(A_w*x+d*S_w)/Q_w for a binary shortcut 3x+d word in reading order, with positive odd d. If w=BR and v=CR, then Q_B*S_v-Q_C*S_w=A_R*(Q_B*S_C-Q_C*S_B). For positive G coprime to6 dividing both complete cycle divisors Q_w-A_w and Q_v-A_v, G|S_w implies G|S_v exactly when Q_B*S_C=Q_C*S_B modulo G; this retains all valuations in G and says nothing about an unpaid cofactor. For v=C1 R1 C2 R2 of fixed piece signatures with at least one odd step and positive divisor Q_v-A_v, its complete numerator is linear in S_C1,S_C2 with coefficients A_R2*A_C2*A_R1 and A_R2*Q_C1*Q_R1. If N=(Q_v-A_v)/gcd(Q_v-A_v,d), G|N and local classes give S_v/G=B+lambda1*e1+lambda2*e2, native integrality is exactly N/G dividing that entire quotient, without an assumption that G and N/G are coprime. The explicit offset 45641 source BR with B=1101111 and R=1100010010010111 matches C=001010 modulo 79 and contracts every rational phase below its old maximum, but its target cofactor 52345 remains unpaid."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T08:05:08Z
updated: 2026-10-29T08:09:13Z
---

# L9616: whole-arc transmission and coupled cofactor payment

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9616_whole_arc_joint_divisibility/_proof|_proof]]: whole-arc transmission and coupled cofactor payment.

***

**Standing.** Author-recorded, tier 0. The stated scope is not an
independent verification or a proof of L526.

The [argument](_proof.md) supplies the derivation or counterexample.

**Dependency roles.** The affine identities and the native counterexample are derived directly below.

[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_rounding/joint_selection/_index|Joint whole-source selection]] explains the precise consequence
for the open ordinary unit-source supplier.

## Verification

Read the argument and run the [[research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_rounding/joint_selection/evidence/_index|local exact evidence]]:

    uv run --no-sync python wiki/research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_rounding/joint_selection/evidence/main.py

## Roadmap

The stated result is closed at author standing. The complete ordinary
unit-source existence implication remains open.
