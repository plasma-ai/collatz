---
name: theory/models_computation/annular_gluing/L12841_centered_native_hankel
title: "Centered native Hankel determinant bound"
desc: "Centering halves the native error while charging only one factor two in determinant integrality; the resulting bound has a finite order ceiling."
tags: []
sources: []
id: "L12841"
statement: "Let y_0=Y be a positive integer, 8y_{i+1}=9y_i+e_i with e_i in {0,1}, and assume the positive integral path is supplied through y_{s+2r-2}, where s>=0 and r>=2. Put z_i=y_i+1/2 and H=det(z_{s+i+j}) for 0<=i,j<r. Then 2H is an integer and 2|H|<=2*r^(r/2)*(Y+1)*(9/8)^(s+r-1)/16^(r-1). In particular H=0 if the displayed upper bound is below one. For r>=203 that displayed bound is greater than one for every positive Y and s>=0."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-30T00:05:46Z
---

# Centered native Hankel determinant bound

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L12841_centered_native_hankel/_proof|_proof]]: Exact author argument with the finite evidence and application limits kept separate.

***

Let y_0=Y be a positive integer, 8y_{i+1}=9y_i+e_i with e_i in {0,1}, and assume the positive integral path is supplied through y_{s+2r-2}, where s>=0 and r>=2. Put z_i=y_i+1/2 and H=det(z_{s+i+j}) for 0<=i,j<r. Then 2H is an integer and 2|H|<=2*r^(r/2)*(Y+1)*(9/8)^(s+r-1)/16^(r-1). In particular H=0 if the displayed upper bound is below one. For r>=203 that displayed bound is greater than one for every positive Y and s>=0.

## Standing and evidence

The [proof](_proof.md) is author-recorded, tier 0. No independent review or
Lean warrant is claimed. [[research/models_computation/annular_gluing/coupled_payment/original_bank/native_inputs/evidence/_index|The exact executable evidence]]
checks the finite examples and constants; the universal conclusion rests on
the written proof. No native integer exclusion or whole original bank follows
without its additional hypotheses.

## Roadmap

The stated proposition is closed at author scope.
[[research/models_computation/annular_gluing/coupled_payment/original_bank/native_inputs/_index|The native-input construction]] retains the positive-source
exclusion and arbitrary original-bank assembly as separate open obligations.
