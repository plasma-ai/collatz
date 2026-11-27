---
name: theory/g1_tower/residue_lifts/L3233_finite_alphabet_qshift_periodicity
title: "Finite-alphabet quadratic series and q-shift equations"
desc: "A quadratic-exponent series with finite-alphabet weights has a finite rational-linear q-shift equation exactly when its weights are eventually periodic."
tags: []
sources: []
id: L3233
statement: |
  Fix real q with 0<q<1 and a sequence c_n taking values in a finite subset
  of C. Let f(z)=sum_(n>=0)c_n q^(n^2)z^n. There are J>=0 and rational
  functions P_0,...,P_J,Q in C(z), with some P_j nonzero, satisfying
  sum_(j=0)^J P_j(z)f(q^(2j)z)=Q(z) identically, if and only if c_n is
  eventually periodic. Consequently the signed Thue-Morse quadratic series
  has no such finite linear equation, including when q=(2/3)^12.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T11:02:09Z
updated: 2026-10-26T11:02:09Z
---

# Finite-alphabet quadratic series and q-shift equations

[[theory/g1_tower/residue_lifts/_index|..]]

[[theory/g1_tower/residue_lifts/L3233_finite_alphabet_qshift_periodicity/_proof|_proof]]: Complete author-recorded argument for L3233, with its scope limitations.

***

**Standing.** Author-recorded, tier 0. The [complete proof](_proof.md)
has no independent review or Lean warrant. The universal conclusions rest on
the proof, not on extrapolation from finite examples.

A quadratic-exponent series with finite-alphabet weights has a finite rational-linear q-shift equation exactly when its weights are eventually periodic.

**How to verify.** Read the proof and run the
[[research/spine_potential/g1_tower_kill_l527/residue_lifts/evidence/_index|shared exact checks]], whose page states their
finite scope, inputs, and command. These checks confer no independent tier.

## Roadmap

The stated proposition is closed at author standing. The
[[research/spine_potential/g1_tower_kill_l527/residue_lifts/_index|whole-target sketch]] keeps the cofinal obstruction for
one positive integer open; this proposition does not prove L527.
