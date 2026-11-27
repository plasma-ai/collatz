---
name: theory/spine_potential/paid_excursion/L12940_actual_quadratic_transport
title: "L12940: Actual-orbit quadratic transport with complete source cost"
desc: "Actual-orbit quadratic transport with complete source cost."
tags: []
sources: []
id: L12940
statement: |
  For one positive integer shortcut source m, define X,O,p,b as in the proof.
  For 0<=j<=k<=K let Q_i=sum c_jk 3^(O_j+O_k-O_(i+j)-O_(i+k)) X_(i+j)X_(i+k).
  Let B(h,K) be the h-row integer matrix obtained by clearing the exact
  differences 256Q_(i+1)-Q_i by 3^(2O_(i+K+1)) and removing each full row gcd.
  If c is integral and Bc=0, then 16^(2h) divides the original integer Q_0.
  For M=max|c_jk|>0, |Q_0|<((K+1)(K+2)/2)M(m+1)^2(81/16)^(2K).
  The full endpoint is X_(h+K).
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T23:49:59Z
---

# L12940: Actual-orbit quadratic transport with complete source cost

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L12940_actual_quadratic_transport/_proof|_proof]]: Actual-orbit quadratic transport with complete source cost.

***

The [complete author argument](_proof.md) is recorded at tier 0. It has no independent review or formal verification.



## Verification

The [[research/spine_potential/paid_excursion/overlapping_relations/evidence/_index|complete finite checks and retained witnesses]] reconstruct the arithmetic examples. They neither prove an asymptotic supplier nor confer an independent tier.

## Roadmap

The stated result is closed at author scope. The source-dependent asymptotic supplier remains open in the linked research argument. The [[research/spine_potential/paid_excursion/overlapping_relations/_index|full proof sketch, controls and exact remaining gap]] explain the role of this claim.
