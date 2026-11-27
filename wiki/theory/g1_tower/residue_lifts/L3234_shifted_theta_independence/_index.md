---
name: theory/g1_tower/residue_lifts/L3234_shifted_theta_independence
title: "Rational-linear independence of shifted theta states"
desc: "The natural binary recursion for theta and Thue-Morse theta states creates unbounded rational-linear rank, even after shifts modulo two are identified."
tags: []
sources: []
id: L3234
statement: |
  Define Theta(X,Y)=sum_(n>=0)X^(n^2)Y^n and
  Psi(X,Y)=sum_(n>=0)(-1)^tau(n)X^(n^2)Y^n, where tau is binary digit parity.
  For every finite set R of rational numbers distinct modulo 2Z, and any
  positive integer D clearing their denominators, the functions
  1, Theta(X,X^r Y), Psi(X,X^r Y) for r in R are linearly independent over
  the algebraic-number field Qbar(X^(1/D),Y). The natural binary split of
  a shifted state r requires the shifts r/2 and r/2+1; after h splits it
  has 2^h distinct classes modulo 2Z and cannot be compressed to bounded
  rational-linear rank within these shifted states.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T11:02:09Z
updated: 2026-10-26T11:02:09Z
---

# Rational-linear independence of shifted theta states

[[theory/g1_tower/residue_lifts/_index|..]]

[[theory/g1_tower/residue_lifts/L3234_shifted_theta_independence/_proof|_proof]]: Complete author-recorded argument for L3234, with its scope limitations.

***

**Standing.** Author-recorded, tier 0. The [complete proof](_proof.md)
has no independent review or Lean warrant. The universal conclusions rest on
the proof, not on extrapolation from finite examples.

The natural binary recursion for theta and Thue-Morse theta states creates unbounded rational-linear rank, even after shifts modulo two are identified.

**How to verify.** Read the proof and run the
[[research/spine_potential/g1_tower_kill_l527/residue_lifts/evidence/_index|shared exact checks]], whose page states their
finite scope, inputs, and command. These checks confer no independent tier.

## Roadmap

The stated proposition is closed at author standing. The
[[research/spine_potential/g1_tower_kill_l527/residue_lifts/_index|whole-target sketch]] keeps the cofinal obstruction for
one positive integer open; this proposition does not prove L527.
